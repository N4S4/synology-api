"""
Base API module for Synology DSM.

Provides a base class for all API implementations, handling authentication,
session management, and connection setup to a Synology NAS device.
"""
from __future__ import annotations

from threading import Lock, RLock
from typing import Optional, Any
from weakref import WeakSet

from . import auth as syn


_SessionKey = tuple[bool, str, Optional[str], str, bool, bool, int]


class BaseApi(object):
    """
    Base class to be used for all API implementations.

    Takes auth and connection information to create a session to the NAS.
    API modules with the same connection identity reuse one login session.

    Parameters
    ----------
    ip_address : str
        The IP/DNS address of the NAS.
    port : str
        The port of the NAS. Defaults to `5000`.
    username : str
        The username to use for authentication.
    password : str
        The password to use for authentication.
    secure : bool, optional
        Whether to use HTTPS or not. Defaults to `False`.
    cert_verify : bool, optional
        Whether to verify the SSL certificate or not. Defaults to `False`.
    dsm_version : int, optional
        The DSM version. Defaults to `7`.
    debug : bool, optional
        Whether to print debug messages or not. Defaults to `True`.
    otp_code : str, optional
        The OTP code to use for authentication. Defaults to `None`.
    device_id : str, optional
        Device ID for device binding. Defaults to `None`.
    device_name : str, optional
        Device name for device binding. Defaults to `None`.
    application : str, optional
        The application context for API list retrieval. Defaults to `'Core'`.
    quickconnect_id : str, optional
        QuickConnect ID for relay-based access. Defaults to `None`.
    reuse_session : bool, optional
        Reuse a session for this connection. Defaults to `True`.
    """

    # Compatibility for callers inspecting the latest session. The registry
    # is the only source used to select a session for a connection.
    shared_session: Optional[syn.Authentication] = None
    _sessions: dict[_SessionKey, syn.Authentication] = {}
    _session_holders: dict[_SessionKey, WeakSet[BaseApi]] = {}
    _session_locks: dict[_SessionKey, RLock] = {}
    _session_locks_guard = Lock()

    @staticmethod
    def _lock_for(key: _SessionKey) -> RLock:
        """
        Return the lock for a shared connection identity.

        Parameters
        ----------
        key : _SessionKey
            The identity of the connection whose session is shared.

        Returns
        -------
        threading.RLock
            The lock that serializes session operations for this identity.
        """
        with BaseApi._session_locks_guard:
            lock = BaseApi._session_locks.get(key)
            if lock is None:
                lock = RLock()
                BaseApi._session_locks[key] = lock
            return lock

    def __init__(self,
                 ip_address: Optional[str] = None,
                 port: Optional[str] = None,
                 username: Optional[str] = None,
                 password: Optional[str] = None,
                 secure: bool = False,
                 cert_verify: bool = False,
                 dsm_version: int = 7,
                 debug: bool = True,
                 otp_code: Optional[str] = None,
                 device_id: Optional[str] = None,
                 device_name: Optional[str] = None,
                 application: str = 'Core',
                 quickconnect_id: Optional[str] = None,
                 reuse_session: bool = True,
                 ) -> None:
        """
        Initialize the BaseApi object and create or reuse a session.

        Parameters
        ----------
        ip_address : str
            The IP/DNS address of the NAS.
        port : str
            The port of the NAS.
        username : str
            The username to use for authentication.
        password : str
            The password to use for authentication.
        secure : bool, optional
            Whether to use HTTPS or not. Defaults to `False`.
        cert_verify : bool, optional
            Whether to verify the SSL certificate or not. Defaults to `False`.
        dsm_version : int, optional
            The DSM version. Defaults to `7`.
        debug : bool, optional
            Whether to print debug messages or not. Defaults to `True`.
        otp_code : str, optional
            The OTP code to use for authentication. Defaults to `None`.
        device_id : str, optional
            Device ID for device binding. Defaults to `None`.
        device_name : str, optional
            Device name for device binding. Defaults to `None`.
        application : str, optional
            The application context for API list retrieval. Defaults to `'Core'`.
        quickconnect_id : str, optional
            QuickConnect ID for relay-based access. When provided, `ip_address`
            and `port` are not required.
        reuse_session : bool, optional
            When false, create an independent session and do not cache it.

        Returns
        -------
        None
            Just actions, no return values.
        """
        self.application = application

        if not quickconnect_id and ip_address is not None:
            ip_address = ip_address.strip().lower()
        host = quickconnect_id or ip_address
        if not host or not username or (not quickconnect_id and not port):
            raise ValueError("A NAS address and port or a QuickConnect ID, "
                             "and a username, are required.")

        # The key is the connection identity: endpoint, user, transport and DSM
        # version. Credentials (password, one-time code, device token) open the
        # session and are deliberately not part of it, so that every module of
        # the same NAS shares one login.
        key: _SessionKey = (
            bool(quickconnect_id), host, None if quickconnect_id else str(port),
            username.casefold(), bool(quickconnect_id) or secure, cert_verify,
            dsm_version,
        )

        self._session_key = key if reuse_session else None
        self._session_lock = BaseApi._lock_for(
            key) if reuse_session else RLock()
        with self._session_lock:
            session = BaseApi._sessions.get(key) if reuse_session else None
            if session is not None:
                BaseApi._session_holders.setdefault(key, WeakSet()).add(self)
            if session is None:
                # The password and one-time code are used only for a new login.
                if not password:
                    raise ValueError(
                        "Missing required credentials for initial authentication.")
                session = syn.Authentication(
                    ip_address, port, username, password, secure, cert_verify,
                    dsm_version, debug, otp_code, device_id, device_name,
                    quickconnect_id,
                )
                session.login()
                session.get_api_list(self.application)
                session.get_api_list()
                if reuse_session:
                    BaseApi._sessions[key] = session
                    BaseApi._session_holders[key] = WeakSet([self])
            self.session = session
            with BaseApi._session_locks_guard:
                BaseApi.shared_session = session

        # Initialize other attributes from the session
        self.request_data: Any = self.session.request_data
        self.batch_request = self.session.request_multi_datas
        self.core_list: Any = self.session.app_api_list
        self.gen_list: Any = self.session.full_api_list
        self._sid: str = self.session.sid
        self.base_url: str = self.session.base_url

    def logout(self) -> None:
        """
        Release this client's hold on the session.

        The client is unusable afterwards and every call raises ValueError. The
        session itself is closed when the last client that holds it logs out, so
        one module can log out without breaking the others on the same NAS.

        Returns
        -------
        None
            Action, no return values.
        """
        with self._session_lock:
            key = self._session_key
            session = self.session
            if session is None:
                return
            shared = BaseApi._sessions.get(key) is session
            if shared:
                holders = BaseApi._session_holders.get(key)
                if holders is not None:
                    holders.discard(self)
                    if holders:
                        self._detach_session()
                        return
            try:
                if session.sid is not None:
                    session.logout()
            finally:
                if shared:
                    BaseApi._session_holders.pop(key, None)
                    BaseApi._sessions.pop(key, None)
                with BaseApi._session_locks_guard:
                    if BaseApi.shared_session is session:
                        BaseApi.shared_session = None
                self._detach_session()

    def _detach_session(self) -> None:
        """
        Drop every reference this client holds to the session.

        Returns
        -------
        None
            Action, no return values.
        """
        self.session = None
        self.request_data = self._closed
        self.batch_request = self._closed
        self.core_list = None
        self.gen_list = None
        self._sid = None
        self.base_url = None
        self._session_key = None

    @staticmethod
    def _closed(*args: Any, **kwargs: Any) -> None:
        """
        Reject a call made on a client that already logged out.

        Parameters
        ----------
        *args : Any
            Ignored positional arguments.
        **kwargs : Any
            Ignored keyword arguments.

        Raises
        ------
        ValueError
            Always, because the client has no session anymore.
        """
        raise ValueError(
            "This client is logged out, create a new instance to log in again")
