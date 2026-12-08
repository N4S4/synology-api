from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event
from unittest.mock import MagicMock, patch

import pytest

from synology_api.base_api import BaseApi


@pytest.fixture
def authentication():
    with (
        patch.object(BaseApi, "_sessions", {}),
        patch("synology_api.base_api.syn.Authentication") as authentication,
    ):
        authentication.side_effect = lambda *args: MagicMock()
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
    {"device_id": "other-device"},
])
def test_connection_identities_have_distinct_sessions(authentication, other):
    first = connect()
    second = connect(**other)

    assert first.session is not second.session
    assert authentication.call_count == 2


def test_quickconnect_does_not_share_a_direct_session(authentication):
    direct = connect(host="example-nas", secure=True)
    relay = BaseApi(username="test-user", password="test-password",
                    quickconnect_id="example-nas")

    assert relay.session is not direct.session
    assert relay.session is BaseApi(username="test-user",
                                   quickconnect_id="example-nas").session
    assert authentication.call_count == 2


def test_logout_evicts_only_its_own_session(authentication):
    first = connect()
    other = connect("192.0.2.20")
    first.logout()
    replacement = connect()
    first.logout()

    assert other.session is connect("192.0.2.20").session
    assert first.session is not replacement.session
    assert replacement.session is connect().session
    first.session.logout.assert_called_once()
    other.session.logout.assert_not_called()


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
