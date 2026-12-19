"""
Synology Core User API wrapper.

This module provides a Python interface for managing users on Synology NAS devices,
including user creation, modification, deletion, group membership, password policies,
and password expiry.
"""

import json
from typing import Any
from . import base_api


class User(base_api.BaseApi):
    """
    Core User API implementation.

    Supported methods:
        - Getters:
            - Retrieve groups information.
            - Retrieve user information.
            - Get the status of a join task.
            - Get the password policy.
            - Get the password expiry.
            - Get the username policy.
        - Setters:
            - Create a new user.
            - Modify a user.
            - Delete a user.
            - Affect or disaffect groups to a user.
            - Set the password policy.
            - Set the password expiry.
        - Actions:
            - Confirm password/session.

    Examples
    --------
    See individual method docstrings for usage examples.
    """

    def user_list(
        self, offset: int = 0, limit: int = -1, sort_by: str = "name", sort_direction: str = "ASC", additional: list[str] = []
    ) -> dict[str, object]:
        """
        Retrieve groups information.

        Parameters
        ----------
        offset : int, optional
            The offset of the groups to retrieve. Defaults to `0`.
        limit : int, optional
            The maximum number of groups to retrieve. Defaults to `-1`.
        sort_by : str, optional
            Sort by a specific field. Defaults to `"name"`.
        sort_direction : str, optional
            The sort direction. Defaults to `"ASC"` else `"DESC"`.
        additional : list[str], optional
            Additional fields to retrieve. Defaults to `[]`.
            All fields known are: `["description","email","expired","cannot_chg_passwd","passwd_never_expire","password_last_change", "groups", "2fa_status"]`.

        Returns
        -------
        dict[str, object]
            A dictionary containing the groups information.

        Examples
        --------
        ```json
        {
            "data": {
                "offset": 0,
                "total": 5,
                "users": [
                {
                    "description": "System default user",
                    "email": "",
                    "expired": "now",
                    "name": "admin",
                    "passwd_never_expire": true
                },
                {
                    "description": "Guest",
                    "email": "",
                    "expired": "now",
                    "name": "guest",
                    "passwd_never_expire": true
                },
                {
                    "description": "",
                    "email": "",
                    "expired": "normal",
                    "name": "test_api",
                    "passwd_never_expire": true
                },
                {
                    "description": "test description",
                    "email": "testemail@test.com",
                    "expired": "normal",
                    "name": "test_user",
                    "passwd_never_expire": true
                }
                ]
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.User"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": info['minVersion'],
            "type": "local",  # TODO: Test with ldap and parameter "all"
            "offset": offset,
            "limit": limit,
            "sort_by": sort_by,
            "sort_direction": sort_direction,
            "additional": json.dumps(additional)
        }

        return self.request_data(api_name, api_path, req_param)

    def user_get(self, name: str, additional: list[str] = []) -> dict[str, object]:
        """
        Retrieve user information.

        Parameters
        ----------
        name : str
            The name of the user.
        additional : list[str], optional
            Additional fields to retrieve. Defaults to `[]`.
            All fields known are: `["description","email","expired","cannot_chg_passwd","passwd_never_expire","password_last_change","is_password_pending"]`.

        Returns
        -------
        dict[str, object]
            A dictionary containing the user information.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User",
            "data": {
                "users": [
                    {
                        "cannot_chg_passwd": false,
                        "description": "",
                        "email": "",
                        "expired": "normal",
                        "is_password_pending": false,
                        "name": "test_api",
                        "passwd_never_expire": true,
                        "password_last_change": 19789,
                        "uid": 1027
                    }
                ]
            },
            "method": "get",
            "success": true,
            "version": 1
        }
        ```
        """
        api_name = "SYNO.Core.User"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "type": "local",
            "version": info['minVersion'],
            "name": name,
            "additional": json.dumps(additional)
        }

        return self.request_data(api_name, api_path, req_param)

    def user_create(
        self, name: str, password: str, description: str = "", email: str = "", expire: str = "never", cannot_chg_passwd: bool = False,
        passwd_never_expire: bool = True, notify_by_email: bool = False, send_password: bool = False
    ) -> dict[str, object]:
        """
        Create a new user.

        Parameters
        ----------
        name : str
            The name of the user.
        password : str
            The password of the user.
        description : str, optional
            The description of the user. Defaults to `""`.
        email : str, optional
            The email of the user. Defaults to `""`.
        expire : str, optional
            The expiration date of the user. Defaults to `"never"`.
        cannot_chg_passwd : bool, optional
            Whether the password can be changed. Defaults to `False`.
        passwd_never_expire : bool, optional
            Whether the password should never expire. Defaults to `True`.
        notify_by_email : bool, optional
            Whether to notify by email. Defaults to `False`.
        send_password : bool, optional
            Whether to send the password. Defaults to `False`.

        Returns
        -------
        dict[str, object]
            A dictionary containing the user information.

        Examples
        --------
        ```json
        {
            "data":
            {
                "name":"toto",
                "uid": 1030
            },
            "success": true
        }
        ```
        """

        api_name = "SYNO.Core.User"
        info = self.core_list[api_name]
        api_path = info["path"]

        req_param = {
            "method": "create",
            "version": info['minVersion'],
            "name": name,
            "description": description,
            "email": email,
            "expired": expire,
            "cannot_chg_passwd": cannot_chg_passwd,
            "passwd_never_expire": passwd_never_expire,
            "notify_by_email": notify_by_email,
            "send_password": send_password,
        }
        param_enc = {
            "password": password
        }
        # Using https
        if self.session._secure:
            req_param.update(param_enc)
        # Using http and self encrypted
        else:
            encrypted_param = self.session.encrypt_params(param_enc)
            req_param.update(encrypted_param)

        return self.request_data(api_name, api_path, req_param, method="post")

    def user_set(
        self, name: str, new_name: str, password: str = "", description: str = "", email: str = "", expire: str = "never", cannot_chg_passwd: bool = False,
        passwd_never_expire: bool = True, notify_by_email: bool = False, send_password: bool = False
    ) -> dict[str, object]:
        """
        Modify a user.

        Parameters
        ----------
        name : str
            The name of the actual user.
        new_name : str
            The new name of the user.
        password : str, optional
            The password of the user. Defaults to `""`.
        description : str, optional
            The description of the user. Defaults to `""`.
        email : str, optional
            The email of the user. Defaults to `""`.
        expire : str, optional
            The expiration date of the user. Defaults to `"never"`.
        cannot_chg_passwd : bool, optional
            Whether the password can be changed. Defaults to `False`.
        passwd_never_expire : bool, optional
            Whether the password should never expire. Defaults to `True`.
        notify_by_email : bool, optional
            Whether to notify by email. Defaults to `False`.
        send_password : bool, optional
            Whether to send the password. Defaults to `False`.

        Returns
        -------
        dict[str, object]
            A dictionary containing the user information.

        Examples
        --------
        ```json
        {
            "data":{
                "name": "test_user2",
                "password_last_change": 20106,
                "uid": 1028
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.User"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": info['minVersion'],
            "name": name,
            "new_name": new_name,
            "description": description,
            "email": email,
            "expired": expire,
            "cannot_chg_passwd": cannot_chg_passwd,
            "passwd_never_expire": passwd_never_expire,
            "notify_by_email": notify_by_email,
            "send_password": send_password
        }
        # Using https
        if self.session._secure:
            req_param.update({"password": password})
        # Using http and self encrypted
        else:
            req_param.update(self.session.encrypt_params(
                {"password": password}))

        return self.request_data(api_name, api_path, req_param, method="post")

    def user_delete(self, name: str) -> dict[str, object]:
        """
        Delete a user.

        Parameters
        ----------
        name : str
            The name of the user to delete.

        Returns
        -------
        dict[str, object]
            A dictionary containing the user information.

        Examples
        --------
        ```json
        {
            "data": {
                "name": "toto",
                "uid": 1030
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.User"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": info['minVersion'],
            "name": name
        }

        return self.request_data(api_name, api_path, req_param)

    def user_group_join(self, name: str, join_groups: list[str] = [], leave_groups: list[str] = []) -> dict[str, object]:
        """
        Affect or disaffect groups to a user.

        Tip: This request is asynchronous and will return a task id to check the status of the join task. Use `affect_groups_status` func to check the status of the task.

        Parameters
        ----------
        name : str
            The name of the user.
        join_groups : list[str]
            The names of the groups to join.
        leave_groups : list[str]
            The names of the groups to leave.

        Returns
        -------
        dict[str, object]
            A dictionary containing the task id to check the status of the join task. Use `affect_groups_status` func to check the status of the task.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User.Group",
            "data": {
                "task_id": "@administrators/groupbatch1737238746C6723E33"
            },
            "method": "join",
            "success": true,
            "version": 1
        }
        ```
        """

        api_name = "SYNO.Core.User.Group"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "join",
            "version": info['minVersion'],
            "join_group": json.dumps(join_groups),
            "leave_group": json.dumps(leave_groups),
            "name": name
        }
        return self.request_data(api_name, api_path, req_param)

    def user_group_join_status(self, task_id: str):
        """
        Get the status of a join task.

        Parameters
        ----------
        task_id : str
            The task id of the join task.

        Returns
        -------
        dict[str, object]
            A dictionary containing the status of the join task.

        Examples
        --------
        ```json
        {
            "data": {
                "auto_remove": false,
                "data": {
                    "name": "test_user2",
                    "pid": 18126,
                    "progress": 1,
                    "total": 1,
                    "uid": 1028
                },
                "finish": false,
                "info": {
                    "api": "SYNO.Core.User.Group",
                    "group": "admin",
                    "method": "join",
                    "prefix": "groupbatch",
                    "version": 1
                },
                "success": true
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.User.Group"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "join_status",
            "version": info['minVersion'],
            "task_id": task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def user_password_policy_get(self) -> dict[str, object]:
        """
        Get the password policy.

        Returns
        -------
        dict[str, object]
            A dictionary containing the password policy information.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User.PasswordPolicy",
            "data": {
                "enable_reset_passwd_by_email": false,
                "password_must_change": false,
                "strong_password": {
                    "exclude_username": true,
                    "history_num": 0,
                    "included_numeric_char": true,
                    "included_special_char": false,
                    "min_length": 8,
                    "min_length_enable": true,
                    "mixed_case": true
                }
            },
            "method": "get",
            "success": true,
            "version": 1
        }
        ```
        """
        api_name = "SYNO.Core.User.PasswordPolicy"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": info['minVersion']
        }
        return self.request_data(api_name, api_path, req_param)

    def user_password_policy_set(
        self, enable_reset_passwd_by_email: bool = False, password_must_change: bool = False,
        exclude_username: bool = True, included_numeric_char: bool = True, included_special_char: bool = False,
        min_length: int = 8, min_length_enable: bool = True, mixed_case: bool = True,
        exclude_common_password: bool = False, exclude_history: bool = False
    ) -> dict[str, object]:
        """
        Set the password policy.

        Parameters
        ----------
        enable_reset_passwd_by_email : bool, optional
            Defaults to `False`.
        password_must_change : bool, optional
            Defaults to `False`.
        exclude_username : bool, optional
            Defaults to `True`.
        included_numeric_char : bool, optional
            Defaults to `True`.
        included_special_char : bool, optional
            Defaults to `False`.
        min_length : int, optional
            Defaults to `8`.
        min_length_enable : bool, optional
            Defaults to `True`.
        mixed_case : bool, optional
            Defaults to `True`.
        exclude_common_password : bool, optional
            Defaults to `False`.
        exclude_history : bool, optional
            Defaults to `False`.

        Returns
        -------
        dict[str, object]
            A dictionary indicating the success of the operation.

        Examples
        --------
        ```json
            {
                "api": "SYNO.Core.User.PasswordPolicy",
                "data": {},
                "method": "set",
                "success": true,
                "version": 1
            }
        ```
        """

        api_name = "SYNO.Core.User.PasswordPolicy"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": info['minVersion'],
            "enable_reset_passwd_by_email": enable_reset_passwd_by_email,
            "password_must_change": password_must_change,
            "strong_password": {
                "exclude_username": exclude_username,
                "included_numeric_char": included_numeric_char,
                "included_special_char": included_special_char,
                "min_length_enable": min_length_enable,
                "min_length": min_length,
                "mixed_case": mixed_case,
                "exclude_common_password": exclude_common_password,
                "exclude_history": exclude_history
            }
        }
        return self.request_data(api_name, api_path, req_param)

    def user_password_expiry_get(self) -> dict[str, object]:
        """
        Get the password expiry.

        Returns
        -------
        dict[str, object]
            A dictionary containing the password expiry information.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User.PasswordExpiry",
            "data": {
                "allow_reset_after_expired": true,
                "enable_login_prompt": false,
                "enable_mail_notification": false,
                "mail_notification_days": "",
                "min_age_enable": false,
                "password_expire_enable": false
            },
            "method": "get",
            "success": true,
            "version": 1
        }
        ```
        """
        api_name = "SYNO.Core.User.PasswordExpiry"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": info['minVersion']
        }
        return self.request_data(api_name, api_path, req_param)

    def user_password_expiry_set(
        self, password_expire_enable: bool = False, max_age: int = 30, min_age_enable: bool = False, min_age: int = 1,
        enable_login_prompt: bool = False, login_prompt_days: int = 1, allow_reset_after_expired: bool = True,
        enable_mail_notification: bool = False, never_expired_list: list[str] = []
    ) -> dict[str, object]:
        """
        Set the password expiry.

        Parameters
        ----------
        password_expire_enable : bool, optional
            Enable password expiry. Defaults to `False`.
        max_age : int, optional
            Maximum time before password expiry. Defaults to `30`.
        min_age_enable : bool, optional
            Enable minimum time before password expiry. Defaults to `False`.
        min_age : int, optional
            Minimum time before password expiry. Defaults to `1`.
        enable_login_prompt : bool, optional
            Enable login prompt. Defaults to `False`.
        login_prompt_days : int, optional
            Days before login prompt. Defaults to `1`.
        allow_reset_after_expired : bool, optional
            Allow reset after password expiry. Defaults to `True`.
        enable_mail_notification : bool, optional
            Enable mail notification. Defaults to `False`.
        never_expired_list : list[str], optional
            List of users that should never expire.

        Returns
        -------
        dict[str, object]
            A dictionary indicating the success of the operation.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User.PasswordExpiry",
            "method": "set",
            "success": true,
            "version": 1
        }
        ```
        """

        api_name = "SYNO.Core.User.PasswordExpiry"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": info["minVersion"],
            "password_expire_enable": password_expire_enable,
            "max_age": max_age,
            "min_age_enable": min_age_enable,
            "min_age": min_age,
            "enable_login_prompt": enable_login_prompt,
            "login_prompt_days": login_prompt_days,
            "allow_reset_after_expired": allow_reset_after_expired,
            "enable_mail_notification": enable_mail_notification,
            "never_expired_list": json.dumps(never_expired_list)
        }
        return self.request_data(api_name, api_path, req_param)

    def password_confirm(self, password: str) -> dict[str, object]:
        """
        Confirm password/session to ensure the given password matches the auth of the current session.

        Note: This is needed by some APIs as a confirmation method, for example, when creating/modifying a scheduled task with root permissions, seldom needed by end users.

        Parameters
        ----------
        password : str
            The password with which the session was initiated.

        Returns
        -------
        dict[str, object]
            The confirmation result for the password of the current session.

        Examples
        --------
        ```json
        {
            "data": {
                "SynoConfirmPWToken": "xxxxx"
            },
            "success": true
        }
        ```
        """
        api_name = 'SYNO.Core.User.PasswordConfirm'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'auth'}
        # Using https
        if self.session._secure:
            req_param.update({"password": password})
        # Using http and self encrypted
        else:
            req_param.update(self.session.encrypt_params(
                {"password": password}))

        return self.request_data(api_name, api_path, req_param, method="post")

    def user_username_policy_get(self) -> dict[str, object]:
        """
        Get the username policy (list of usernames that are not usable).

        Returns
        -------
        dict[str, object]
            A dictionary containing the username policy information.

        Examples
        --------
        ```json
        {
            "api": "SYNO.Core.User.UsernamePolicy",
            "data": ["root", "rootuser", "rootusr", "admin", "administrator", "adm", "adminuser", "adminusr", "user",…],
            "method": "get",
            "success": true,
            "version": 1
        }
        ```
        """
        api_name = "SYNO.Core.User.UsernamePolicy"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": info['minVersion']
        }
        return self.request_data(api_name, api_path, req_param)


class PersonMailAccount(base_api.BaseApi):
    """Synology Personal Mail Account API wrapper."""

    def mail_contacts_list(self) -> dict:
        """
        List snapshot usage entries.

        Returns
        -------
        dict
            The contacts of the person mail account.
        """
        api_name = "SYNO.PersonMailAccount.Contacts"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_clean(self) -> dict:
        """
        Clean/reset the remote credential verifier.

        Returns
        -------
        dict
            The clean result for the remote credential verifier.
        """
        api_name = "SYNO.PersonMailAccount.Mail"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clean",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_send(self) -> dict:
        """
        Send an email from the person mail account.

        Returns
        -------
        dict
            The send result for the email from the person mail account.
        """
        api_name = "SYNO.PersonMailAccount.Mail"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "send",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_status(self) -> dict:
        """
        Get snapshot usage tracking status.

        Returns
        -------
        dict
            The status of the person mail queue.
        """
        api_name = "SYNO.PersonMailAccount.Mail"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "status",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_stop(self) -> dict:
        """
        Stop snapshot usage tracking.

        Returns
        -------
        dict
            The stop result for the person mail queue.
        """
        api_name = "SYNO.PersonMailAccount.Mail"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "stop",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_oauth_gmail(self) -> dict:
        """
        Configure Gmail as the person mail account.

        Returns
        -------
        dict
            The configure result for Gmail as the person mail account.
        """
        api_name = "SYNO.PersonMailAccount.Mail.Oauth"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "gmail",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def mail_oauth_outlook(self) -> dict:
        """
        Configure Outlook as the person mail account.

        Returns
        -------
        dict
            The configure result for Outlook as the person mail account.
        """
        api_name = "SYNO.PersonMailAccount.Mail.Oauth"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "outlook",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)


class PersonalProfile(base_api.BaseApi):
    """
    Personal profile: profile data and photos.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args : object
        Positional arguments forwarded to ``BaseApi``.
    **kwargs : object
        Keyword arguments forwarded to ``BaseApi``. ``application`` is forced
        to ``Personal.Profile`` unless the caller sets it.
    """

    def __init__(self,
                 *args,
                 **kwargs,
                 ) -> None:
        """
        Initialize the client with the right API list context.

        Parameters
        ----------
        *args : object
            Positional arguments forwarded to ``BaseApi``.
        **kwargs : object
            Keyword arguments forwarded to ``BaseApi``. ``application`` is
            forced to ``Personal.Profile`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'Personal.Profile')
        super().__init__(*args, **kwargs)

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Personal.Profile.Photo``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
        """
        info = self.core_list[api_name]
        last_error: Exception | None = None
        for version in range(int(info['maxVersion']), 0, -1):
            req_param = {'version': version, 'method': method}
            req_param.update(params)
            try:
                return self.request_data(
                    api_name, info['path'], req_param,
                    method='post' if post else None)
            except Exception as exc:  # noqa: BLE001 - 103 means try older
                if getattr(exc, 'error_code', None) != 103:
                    raise
                last_error = exc
        raise last_error if last_error else {'success': False,
                                             'error': {'code': 103}}

    def profile_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the personal profiles.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The personal profiles.
        """
        api_name = 'SYNO.Personal.Profile'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def profile_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the personal profile.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The personal profile under ``data`` (``email``, ``emails``, ``id``,
            ``isGuest``, ``nickName``, ``photo``, ``photoHash``,
            ``preferredColor``, ``preferredLanguage``, ``timezone``).
        """
        api_name = 'SYNO.Personal.Profile'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def profile_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set the personal profile.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the personal profile.
        """
        api_name = 'SYNO.Personal.Profile'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def profile_search(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Search the personal profiles.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for personal profiles under ``data``
            (``Resources``, ``schemas``, ``totalResults``).
        """
        api_name = 'SYNO.Personal.Profile'
        return self._pkg_call(api_name, 'search',
                              post=False, **params)

    def photo_get(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Get the profile photo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The profile photo.
        """
        api_name = 'SYNO.Personal.Profile.Photo'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def photo_get_encoded(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the profile photo encoded.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The profile photo encoded.
        """
        api_name = 'SYNO.Personal.Profile.Photo'
        return self._pkg_call(api_name, 'get_encoded',
                              post=False, **params)

    def photo_upload(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Upload the profile photo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the profile photo.
        """
        api_name = 'SYNO.Personal.Profile.Photo'
        return self._pkg_call(api_name, 'upload',
                              post=True, **params)

    def photo_delete(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Delete the profile photo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the profile photo is deleted.
        """
        api_name = 'SYNO.Personal.Profile.Photo'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)


class PersonalMailAccount(base_api.BaseApi):
    """
    Personal mail account of the user: configuration, sending and contacts.

    Uses the full API list (``gen_list``): the namespaces in this area do not
    contain ``Core`` and would not be visible with the default filter.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Personal.MailAccount.Mail``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
        """
        info = self.gen_list[api_name]
        last_error: Exception | None = None
        for version in range(int(info['maxVersion']), 0, -1):
            req_param = {'version': version, 'method': method}
            req_param.update(params)
            try:
                return self.request_data(
                    api_name, info['path'], req_param,
                    method='post' if post else None)
            except Exception as exc:  # noqa: BLE001 - 103 means try older
                if getattr(exc, 'error_code', None) != 103:
                    raise
                last_error = exc
        raise last_error if last_error else {'success': False,
                                             'error': {'code': 103}}

    def personal_mail_account_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the personal mail account settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The personal mail account settings under ``data`` (``data``).
        """
        api_name = 'SYNO.Personal.MailAccount'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def personal_mail_account_set(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Set the personal mail account settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the personal mail account settings.
        """
        api_name = 'SYNO.Personal.MailAccount'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def personal_mail_account_update(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Update the personal mail account settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the personal mail account settings.
        """
        api_name = 'SYNO.Personal.MailAccount'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def personal_mail_account_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Delete the personal mail account.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the personal mail account.
        """
        api_name = 'SYNO.Personal.MailAccount'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def personal_mail_account_test(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Test the personal mail account connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the personal mail account connection.
        """
        api_name = 'SYNO.Personal.MailAccount'
        return self._pkg_call(api_name, 'test',
                              post=True, **params)

    def personal_mail_contacts_list(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the contacts of the personal mail account.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The contacts of the personal mail account.
        """
        api_name = 'SYNO.Personal.MailAccount.Contacts'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def personal_mail_send(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Send a mail from the personal mail account.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result for the mail from the personal mail account.
        """
        api_name = 'SYNO.Personal.MailAccount.Mail'
        return self._pkg_call(api_name, 'send',
                              post=True, **params)

    def personal_mail_status(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the status of the personal mail queue.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the personal mail queue.
        """
        api_name = 'SYNO.Personal.MailAccount.Mail'
        return self._pkg_call(api_name, 'status',
                              post=False, **params)

    def personal_mail_stop(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Stop the personal mail queue.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the personal mail queue.
        """
        api_name = 'SYNO.Personal.MailAccount.Mail'
        return self._pkg_call(api_name, 'stop',
                              post=True, **params)

    def personal_mail_clean(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Clean the personal mail queue.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the personal mail queue is cleaned.
        """
        api_name = 'SYNO.Personal.MailAccount.Mail'
        return self._pkg_call(api_name, 'clean',
                              post=True, **params)


class PersonalApplication(base_api.BaseApi):
    """
    Personal applications of the user: list, order and log.

    Uses the full API list (``gen_list``): the namespaces in this area do not
    contain ``Core`` and would not be visible with the default filter.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Personal.Application.Info``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
        """
        info = self.gen_list[api_name]
        last_error: Exception | None = None
        for version in range(int(info['maxVersion']), 0, -1):
            req_param = {'version': version, 'method': method}
            req_param.update(params)
            try:
                return self.request_data(
                    api_name, info['path'], req_param,
                    method='post' if post else None)
            except Exception as exc:  # noqa: BLE001 - 103 means try older
                if getattr(exc, 'error_code', None) != 103:
                    raise
                last_error = exc
        raise last_error if last_error else {'success': False,
                                             'error': {'code': 103}}

    def personal_application_info_get(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the personal application information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The personal application information under ``data``
            (``applications``, ``total``).
        """
        api_name = 'SYNO.Personal.Application.Info'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def personal_application_info_setorder(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Set the order of the personal applications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the order of the personal applications.
        """
        api_name = 'SYNO.Personal.Application.Info'
        return self._pkg_call(api_name, 'setorder',
                              post=True, **params)

    def personal_application_info_get_autotest_log(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Get the self-test log of the personal applications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The self-test log of the personal applications under ``data``
            (``log``).
        """
        api_name = 'SYNO.Personal.Application.Info'
        return self._pkg_call(api_name, 'get_autotest_log',
                              post=False, **params)

    def personal_application_info_local_get(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Get the local personal application information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The local personal application information under ``data``
            (``applications``, ``total``).
        """
        api_name = 'SYNO.Personal.Application.Info.Local'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)


class CoreUserExtras(base_api.BaseApi):
    """
    Users: bulk import and export, state and file preparation.

    Uses the full API list (``gen_list``): the namespaces in this area do not
    contain ``Core`` and would not be visible with the default filter.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Core.User``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
        """
        info = self.gen_list[api_name]
        last_error: Exception | None = None
        for version in range(int(info['maxVersion']), 0, -1):
            req_param = {'version': version, 'method': method}
            req_param.update(params)
            try:
                return self.request_data(
                    api_name, info['path'], req_param,
                    method='post' if post else None)
            except Exception as exc:  # noqa: BLE001 - 103 means try older
                if getattr(exc, 'error_code', None) != 103:
                    raise
                last_error = exc
        raise last_error if last_error else {'success': False,
                                             'error': {'code': 103}}

    def core_user_parse_user_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Parse a user list for import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The parse result for the user list for import.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'parse_user_list',
                              post=False, **params)

    def core_user_import(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Import the users.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result for the users.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'import',
                              post=True, **params)

    def core_user_import_status(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the status of the user import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the user import.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'import_status',
                              post=True, **params)

    def core_user_import_stop(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Stop the user import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the user import.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'import_stop',
                              post=True, **params)

    def core_user_export_prepare(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Prepare the user export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the user export.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'export_prepare',
                              post=True, **params)

    def core_user_export_prepare_status(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the status of the export preparation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the export preparation.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'export_prepare_status',
                              post=True, **params)

    def core_user_export_prepare_stop(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Stop the export preparation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the export preparation is stopped.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'export_prepare_stop',
                              post=True, **params)

    def core_user_export(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Export the users.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the users.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'export',
                              post=True, **params)

    def core_user_invite(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Invite the users.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The invite result for the users.
        """
        api_name = 'SYNO.Core.User'
        return self._pkg_call(api_name, 'invite',
                              post=False, **params)
