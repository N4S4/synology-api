"""
Base API module for Synology DSM.

Provides a base class for all API implementations, handling authentication,
session management, and connection setup to a Synology NAS device.
"""
from _thread import RLock
from threading import Lock
from typing import Optional, Any
from weakref import WeakValueDictionary

from . import auth as syn


_SessionKey = tuple[bool, str, Optional[str], str, bool, bool, int,
                    Optional[str], Optional[str]]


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
    """

    _sessions: dict[_SessionKey, syn.Authentication] = {}
    _session_locks: WeakValueDictionary[_SessionKey, RLock] = WeakValueDictionary()
    _session_locks_guard = Lock()

    @staticmethod
    def _lock_for(key: _SessionKey) -> RLock:
        # A caller or waiter keeps the lock alive. Idle identities need no lock.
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

        Returns
        -------
        None
            Just actions, no return values.
        """
        self.application = application

        host = quickconnect_id or ip_address
        if not host or not username or (not quickconnect_id and not port):
            raise ValueError("A NAS address and port or a QuickConnect ID, "
                             "and a username, are required.")

        self._session_key: _SessionKey = (
            bool(quickconnect_id), host, None if quickconnect_id else str(port),
            username, bool(quickconnect_id) or secure, cert_verify,
            dsm_version, device_id, device_name,
        )

        with BaseApi._lock_for(self._session_key):
            session = BaseApi._sessions.get(self._session_key)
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
                BaseApi._sessions[self._session_key] = session
            self.session = session

        # Initialize other attributes from the session
        self.request_data: Any = self.session.request_data
        self.batch_request = self.session.request_multi_datas
        self.core_list: Any = self.session.app_api_list
        self.gen_list: Any = self.session.full_api_list
        self._sid: str = self.session.sid
        self.base_url: str = self.session.base_url

    def logout(self) -> None:
        """
        Close current session.

        Returns
        -------
        None
            Action, no return values.
        """
        with BaseApi._lock_for(self._session_key):
            if BaseApi._sessions.get(self._session_key) is self.session:
                try:
                    self.session.logout()
                finally:
                    BaseApi._sessions.pop(self._session_key, None)
