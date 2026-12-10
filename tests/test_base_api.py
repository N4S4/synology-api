from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event
from unittest.mock import MagicMock, patch

import pytest

from synology_api.base_api import BaseApi


@pytest.fixture
def authentication():
    with (
        patch.object(BaseApi, "_sessions", {}),
        patch.object(BaseApi, "_session_holders", {}),
        patch.object(BaseApi, "_session_locks", {}),
        patch.object(BaseApi, "shared_session", None, create=True),
        patch("synology_api.base_api.syn.Authentication") as authentication,
    ):
        def create_session(*args):
            session = MagicMock(sid="test-sid")

            def logout():
                session.sid = None

            session.logout.side_effect = logout
            return session

        authentication.side_effect = create_session
        yield authentication


def connect(host="192.0.2.10", port="5001", user="test-user", **kwargs):
    return BaseApi(host, port, user, "test-password", **kwargs)


def test_modules_reuse_one_login_for_the_same_identity(authentication):
    first = connect(application="Core", otp_code="123456")
    second = connect(port=5001, application="Docker", otp_code="654321")

    assert first.session is second.session
    authentication.assert_called_once()
    first.session.login.assert_called_once()


@pytest.mark.parametrize("other", [
    {"host": "192.0.2.20"},
    {"port": "5002"},
    {"user": "other-user"},
    {"secure": True},
    {"cert_verify": True},
    {"dsm_version": 6},
])
def test_connection_identities_have_distinct_sessions(authentication, other):
    first = connect()
    second = connect(**other)

    assert first.session is not second.session
    assert authentication.call_count == 2


def test_device_token_does_not_split_the_session(authentication):
    first = connect()
    second = connect(device_id="other-device", device_name="other-name")

    assert first.session is second.session
    authentication.assert_called_once()


def test_username_is_case_insensitive_in_the_key(authentication):
    first = connect(user="test-user")
    second = connect(user="Test-User")

    assert first.session is second.session
    authentication.assert_called_once()


def test_quickconnect_does_not_share_a_direct_session(authentication):
    direct = connect(host="example-nas", secure=True)
    relay = BaseApi(username="test-user", password="test-password",
                    quickconnect_id="example-nas")

    assert relay.session is not direct.session
    assert relay.session is BaseApi(username="test-user",
                                    quickconnect_id="example-nas").session
    assert authentication.call_count == 2


def test_direct_host_is_normalized_before_login_and_reuse(authentication):
    first = connect("  NAS.local ")
    second = connect("nas.LOCAL")

    assert second.session is first.session
    authentication.assert_called_once()
    assert authentication.call_args.args[0] == "nas.local"


def test_legacy_shared_session_reports_last_use(authentication):
    first = connect()
    second = connect("192.0.2.20")
    assert BaseApi.shared_session is second.session

    reused = connect()
    session = first.session
    assert reused.session is session
    assert BaseApi.shared_session is session
    second.logout()
    assert BaseApi.shared_session is session
    first.logout()
    assert first.session is None
    assert BaseApi.shared_session is session
    reused.logout()
    assert BaseApi.shared_session is None


def test_independent_sessions_do_not_replace_shared_session_registry(authentication):
    shared = connect()
    first = connect(reuse_session=False)
    session = first.session
    second = connect(reuse_session=False)

    assert session is not second.session
    assert session is not shared.session
    assert BaseApi.shared_session is second.session
    first.logout()
    session.logout.assert_called_once()
    second.session.logout.assert_not_called()
    assert connect().session is shared.session
    assert authentication.call_count == 3


def test_independent_session_requires_credentials_even_when_shared_session_exists(authentication):
    connect()
    with pytest.raises(ValueError, match="Missing required credentials"):
        BaseApi("192.0.2.10", "5001", "test-user", reuse_session=False)


def test_logout_closes_evicted_session_without_removing_replacement(authentication):
    first = connect()
    session = first.session
    BaseApi._sessions.clear()
    replacement = connect()

    first.logout()
    first.logout()
    session.logout.assert_called_once()
    replacement.session.logout.assert_not_called()
    assert BaseApi.shared_session is replacement.session
    assert connect().session is replacement.session


def test_logout_evicts_only_its_own_session(authentication):
    first = connect()
    session = first.session
    other = connect("192.0.2.20")
    first.logout()
    replacement = connect()
    first.logout()

    assert other.session is connect("192.0.2.20").session
    assert session is not replacement.session
    assert replacement.session is connect().session
    session.logout.assert_called_once()
    other.session.logout.assert_not_called()


def test_logout_keeps_the_session_while_another_client_uses_it(authentication):
    first = connect()
    second = connect()
    session = second.session

    first.logout()
    assert first.session is None
    assert second.session is session
    assert session.sid == "test-sid"
    session.logout.assert_not_called()
    assert len(BaseApi._sessions) == 1

    second.logout()
    session.logout.assert_called_once()
    assert BaseApi._sessions == {}


def test_logged_out_client_cannot_call(authentication):
    client = connect()
    client.logout()

    with pytest.raises(ValueError, match="logged out"):
        client.request_data("SYNO.API.Info", "query.cgi", {})
    with pytest.raises(ValueError, match="logged out"):
        client.batch_request([])


def test_constructor_failure_is_not_cached(authentication):
    failed = MagicMock()
    failed.login.side_effect = RuntimeError("Login failed")
    authentication.side_effect = [failed, MagicMock()]

    with pytest.raises(RuntimeError, match="Login failed"):
        connect()

    client = connect()
    assert client.session is connect().session
    assert authentication.call_count == 2


def test_concurrent_modules_share_one_login(authentication):
    barrier = Barrier(4)

    def create_client(_):
        barrier.wait(timeout=5)
        return connect()

    with ThreadPoolExecutor(max_workers=4) as executor:
        clients = list(executor.map(create_client, range(4)))

    assert all(client.session is clients[0].session for client in clients)
    authentication.assert_called_once()


def test_distinct_nas_logins_can_overlap(authentication):
    logins = Barrier(2)

    def create_session(*args):
        session = MagicMock()
        session.login.side_effect = lambda: logins.wait(timeout=3)
        return session

    authentication.side_effect = create_session
    with ThreadPoolExecutor(max_workers=2) as executor:
        first = executor.submit(connect)
        second = executor.submit(connect, "192.0.2.20")

    assert first.result().session is not second.result().session
    assert authentication.call_count == 2


def test_logout_does_not_block_another_connection(authentication):
    first = connect()
    logout_started = Event()
    finish_logout = Event()

    def blocked_logout():
        logout_started.set()
        assert finish_logout.wait(timeout=5)

    first.session.logout.side_effect = blocked_logout
    with ThreadPoolExecutor(max_workers=2) as executor:
        logout = executor.submit(first.logout)
        try:
            assert logout_started.wait(timeout=3)
            other = executor.submit(connect, "192.0.2.20").result(timeout=3)
        finally:
            finish_logout.set()
        logout.result()

    assert other.session is connect("192.0.2.20").session
