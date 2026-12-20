"""
Synology Core Share API wrapper.

This module provides a Python interface for managing shared folders, permissions, and encryption
on Synology NAS devices.
"""

import json
from typing import List, Any
from . import base_api


class Share(base_api.BaseApi):
    """Core Share API implementation."""

    @staticmethod
    def _uses_json_request_format(info: dict) -> bool:
        """
        Check whether the DSM API declares JSON-formatted request values.

        Parameters
        ----------
        info : dict
            API metadata from `SYNO.API.Info`.

        Returns
        -------
        bool
            True when the API request format is `JSON`.
        """
        return info.get("requestFormat") == "JSON"

    def validate_set(self, name: str, vol_path: str, desc: str = "", enable_share_compress: bool = False, enable_share_cow: bool = False, enc_passwd: str = "", encryption: bool = False) -> dict:
        """
        Validate set of parameter for a new / modified shared folder.

        Parameters
        ----------
        name : str
            Share name.
        vol_path : str
            Volume path.
        desc : str, optional
            Share description. Defaults to `""`.
        enable_share_compress : bool, optional
            Enable share compress. Defaults to `False`.
        enable_share_cow : bool, optional
            Enable share cow. Defaults to `False`.
        enc_passwd : str, optional
            Encrypted password. Defaults to `""`.
        encryption : bool, optional
            Enable encryption. Defaults to `False`.

        Returns
        -------
        dict
            Success.

        Examples
        --------
        ```json
        {
            "success": true,
        }
        ```
        """
        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "validate_set",
            "version": info['maxVersion'],
            "name": name,
        }

        req_param_encrypted = {
            "shareinfo": json.dumps({
                "name": name,
                "vol_path": vol_path,
                "desc": desc,
                "enable_share_compress": enable_share_compress,
                "enable_share_cow": enable_share_cow,
                "enc_passwd": enc_passwd,
                "encryption": encryption,
            })
        }

        # If using https don't use encryption
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def list_folders(self, share_type: str = "all", additional: list = []) -> dict:
        """
        List all folders informations.

        Parameters
        ----------
        share_type : str, optional
            Share type. Defaults to `all`.
        additional : list[str], optional
            Additional fields to retrieve. Defaults to `[]`.
            All fields known are: `[
                "hidden","encryption","is_aclmode","unite_permission","is_support_acl","is_sync_share","is_force_readonly","force_readonly_reason",
                "recyclebin","is_share_moving","is_cluster_share","is_exfat_share","is_c2_share","is_cold_storage_share","is_missing_share",
                "is_offline_share","support_snapshot","share_quota","enable_share_compress","enable_share_cow","enable_share_tiering",
                "load_worm_attr","include_cold_storage_share","is_cold_storage_share","include_missing_share","is_missing_share",
                "include_offline_share","is_offline_share","include_worm_share"
            ]`.

        Returns
        -------
        dict
            A dictionary containing the shared folders information.

        Examples
        --------
        ```json
        {
            "data": {
                "shares": [
                {
                    "desc": "",
                    "is_usb_share": false,
                    "name": "test_shared_folder",
                    "uuid": "18585c8d-4d74-41a1-b561-21906a7f6f14",
                    "vol_path": "/volume1"
                }
                ],
                "total": 1
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": info['minVersion'],
            "shareType": share_type,
            "additional": json.dumps(additional)
        }

        return self.request_data(api_name, api_path, req_param)

    def get_folder(self, name: str, additional: list = []) -> dict:
        """
        Get a folder by name.

        Parameters
        ----------
        name : str
            Share name.
        additional : list, optional
            Additional fields to retrieve. Defaults to `[]`.
            All fields known are: `["disable_list","disable_modify","disable_download","unite_permission","is_aclmode"]`.

        Returns
        -------
        dict
            A dictionary containing the shared folder information.

        Examples
        --------
        ```json
        {
            "data": {
                "desc": "",
                "disable_download": false,
                "disable_list": false,
                "disable_modify": false,
                "is_aclmode": true,
                "is_usb_share": false,
                "name": "test_shared_folder",
                "unite_permission": false,
                "uuid": "18585c8d-4d74-41a1-b561-21906a7f6f14",
                "vol_path": "/volume1"
            },
            "success": true,
        ```
        """
        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": info['minVersion'],
            "name": name,
            "additional": json.dumps(additional)
        }

        return self.request_data(api_name, api_path, req_param)

    def create_folder(self,
                      name: str, vol_path: str, desc: str = "", hidden: bool = False,
                      enable_recycle_bin: bool = True, recycle_bin_admin_only: bool = True,
                      hide_unreadable: bool = False, enable_share_cow: bool = False,
                      enable_share_compress: bool = False, share_quota: int = 0, name_org: str = "",
                      encryption: bool = False, enc_passwd: str = ""
                      ) -> dict:
        """
        Create a new shared folder.

        Parameters
        ----------
        name : str
            Share name.
        vol_path : str
            Volume path.
        desc : str, optional
            Share description. Defaults to `""`.
        hidden : bool, optional
            Hide share. Defaults to `False`.
        enable_recycle_bin : bool, optional
            Enable recycle bin. Defaults to `True`.
        recycle_bin_admin_only : bool, optional
            Recycle bin admin only. Defaults to `True`.
        hide_unreadable : bool, optional
            Hide unreadable. Defaults to `False`.
        enable_share_cow : bool, optional
            Enable share cow. Defaults to `False`.
        enable_share_compress : bool, optional
            Enable share compress. Defaults to `False`.
        share_quota : int, optional
            Share quota. Defaults to `0`.
        name_org : str, optional
            Defaults to `""`.
        encryption : bool, optional
            Enable encryption. Defaults to `False`.
        enc_passwd : str, optional
            Encrypted password. Defaults to `""`.

        Returns
        -------
        dict
            Name of the created shared folder.

        Examples
        --------
        ```json
        {
            "data": {
                "name": "test_shared_folder"
            },
            "success": true,
        ```
        """

        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        shareinfo = {
            "name": name,
            "vol_path": vol_path,
            "desc": desc,
            "name_org": name_org,
            "enable_recycle_bin": enable_recycle_bin,
            "recycle_bin_admin_only": recycle_bin_admin_only,
        }
        if hidden:
            shareinfo["hidden"] = hidden
        if hide_unreadable:
            shareinfo["hide_unreadable"] = hide_unreadable
        if enable_share_cow:
            shareinfo["enable_share_cow"] = enable_share_cow
        if enable_share_compress:
            shareinfo["enable_share_compress"] = enable_share_compress
        if share_quota:
            shareinfo["share_quota"] = share_quota
        if encryption:
            shareinfo["encryption"] = encryption
            shareinfo["enc_passwd"] = enc_passwd

        req_param = {
            "method": "create",
            "version": info['maxVersion'],
            "name": name,
        }

        if self._uses_json_request_format(info):
            if self.session._secure:
                req_param["shareinfo"] = shareinfo
            else:
                encrypted_params = self.session.encrypt_params({
                    "shareinfo": json.dumps(shareinfo, separators=(",", ":"))
                })
                req_param.update({
                    key: json.loads(value) if isinstance(value, str) else value
                    for key, value in encrypted_params.items()
                })
            return self.session.request_webapi_data(
                api_name, api_path, req_param, method="post")

        req_param_encrypted = {
            "shareinfo": json.dumps(shareinfo, separators=(",", ":"))
        }
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def delete_folders(self, name: List[str]) -> dict:
        """
        Delete folder(s) by name(s).

        Parameters
        ----------
        name : List[str]
            Share names.

        Returns
        -------
        dict
            Success.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": info['minVersion'],
            "name": name
        }

        return self.request_data(api_name, api_path, req_param)

    def clone(self,
              name: str, name_org: str, vol_path: str, desc: str = "", hidden: bool = False,
              enable_recycle_bin: bool = True, recycle_bin_admin_only: bool = True,
              hide_unreadable: bool = False, enable_share_cow: bool = False,
              enable_share_compress: bool = False, share_quota: int = 0
              ) -> dict:
        """
        Clone existing shared folder.

        Parameters
        ----------
        name : str
            New shared folder name.
        name_org : str
            Original shared folder name.
        vol_path : str
            Volume path.
        desc : str, optional
            Shared folder description. Defaults to `""`.
        hidden : bool, optional
            Hide shared folder. Defaults to `False`.
        enable_recycle_bin : bool, optional
            Enable recycle bin. Defaults to `True`.
        recycle_bin_admin_only : bool, optional
            Recycle bin admin only. Defaults to `True`.
        hide_unreadable : bool, optional
            Hide unreadable. Defaults to `False`.
        enable_share_cow : bool, optional
            Enable share cow. Defaults to `False`.
        enable_share_compress : bool, optional
            Enable share compress. Defaults to `False`.
        share_quota : int, optional
            Share quota. Defaults to `0`.

        Returns
        -------
        dict
            Name of the created shared folder.

        Examples
        --------
        ```json
        {
            "data": {
                "name": "test_shared_folder"
            },
            "success": true,
        ```
        """
        api_name = "SYNO.Core.Share"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clone",
            "version": info['maxVersion'],
            "name": name,
        }

        req_param_encrypted = {
            "shareinfo": json.dumps({
                "desc": desc,
                "enable_recycle_bin": enable_recycle_bin,
                "enable_share_compress": enable_share_compress,
                "enable_share_cow": enable_share_cow,
                "name": name,
                "name_org": name_org,
                "vol_path": vol_path,
                "recycle_bin_admin_only": recycle_bin_admin_only,
                "hidden": hidden,
                "hide_unreadable": hide_unreadable,
                "share_quota": share_quota,
            })
        }

        # If using https don't use encryption
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def decrypt_folder(self, name: str, password: str) -> dict:
        """
        Decrypt a given share.

            Parameters
            ----------
            name : str
                The share name to decrypt.
            password : str
                The password to use for decrypting the share.

            Returns
            -------
            dict
                Success.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = "SYNO.Core.Share.Crypto"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "decrypt",
            "version": info['maxVersion'],
            "name": name,
        }

        req_param_encrypted = {
            "password": password,
        }
        # If using https don't use encryption
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def encrypt_folder(self, name: str) -> dict:
        """
        Encrypt a given share.

            Parameters
            ----------
            name : str
                The share name to encrypt.

            Returns
            -------
            dict
                Success.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = "SYNO.Core.Share.Crypto"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "encrypt",
            "version": info['maxVersion'],
            "name": name,
        }
        return self.request_data(api_name, api_path, req_param, method="post")


class SharePermission(base_api.BaseApi):
    """Core Share Permission API implementation."""

    def get_folder_permission_by_name(self,
                                      name: str, permission_substr: str, offset: int = 0, limit: int = 50, is_unite_permission: bool = False, with_inherit: bool = False,
                                      user_group_type: str = "local_user"
                                      ) -> dict:
        """
        Retrieve share permissions for a given folder filtered by permission name (sub string).

        Parameters
        ----------
        name : str
            The folder name to list permissions for.
        permission_substr : str
            The substring to search for in the permissions.
        offset : int, optional
            The offset to start at. Defaults to `0`.
        limit : int, optional
            The maximum number of results to return. Defaults to `50`.
        is_unite_permission : bool, optional
            Whether to return unified permissions. Defaults to `False`.
        with_inherit : bool, optional
            Whether to include inherited permissions. Defaults to `False`.
        user_group_type : str, optional
            The type of user group to list permissions for. Defaults to `"local_user"`.
            All known values are: `["system", "local_user", "local_group", "ldap_user", "ldap_group"]`.

        Returns
        -------
        dict
            List of permission(s) on the folder.

        Examples
        --------
        ```json
        {
            "data": {
                "items": [
                    {
                        "inherit": "-",
                        "is_admin": false,
                        "is_custom": false,
                        "is_deny": false,
                        "is_readonly": false,
                        "is_writable": false,
                        "name": "guest"
                    }
                ],
                "total": 1
            },
            "success": true
        }
        ```
        """

        api_name = "SYNO.Core.Share.Permission"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["minVersion"],
            "method": "list",
            "name": name,
            "offset": offset,
            "limit": limit,
            "action": "find",
            "substr": permission_substr,
            "is_unite_permission": is_unite_permission,
            "with_inherit": with_inherit,
            "user_group_type": user_group_type,
        }
        return self.request_data(api_name, api_path, req_param, method="get")

    def get_folder_permissions(self,
                               name: str, offset: int = 0, limit: int = 50, is_unite_permission: bool = False, with_inherit: bool = False,
                               user_group_type: str = "local_user"
                               ) -> dict:
        """
        Retrieve share permissions for a given folder.

        Parameters
        ----------
        name : str
            The folder name to list permissions for.
        offset : int, optional
            The offset to start at. Defaults to `0`.
        limit : int, optional
            The maximum number of results to return. Defaults to `50`.
        is_unite_permission : bool, optional
            Whether to return unified permissions. Defaults to `False`.
        with_inherit : bool, optional
            Whether to include inherited permissions. Defaults to `False`.
        user_group_type : str, optional
            The type of user group to list permissions for. Defaults to `"local_user"`.
            All known values are: `["system", "local_user", "local_group", "ldap_user", "ldap_group"]`.

        Returns
        -------
        dict
            All permissions on the folder.

        Examples
        --------
        ```json
        {
            "data": {
                "items": [
                    {
                        "inherit": "rw",
                        "is_admin": true,
                        "is_custom": false,
                        "is_deny": true,
                        "is_readonly": false,
                        "is_writable": false,
                        "name": "admin"
                    },
                    {
                        "inherit": "-",
                        "is_admin": false,
                        "is_custom": false,
                        "is_deny": false,
                        "is_readonly": false,
                        "is_writable": false,
                        "name": "guest"
                    },
                    {
                        "inherit": "rw",
                        "is_admin": true,
                        "is_custom": false,
                        "is_deny": false,
                        "is_readonly": false,
                        "is_writable": true,
                        "name": "test_api"
                    },
                    {
                        "inherit": "-",
                        "is_admin": false,
                        "is_custom": false,
                        "is_deny": false,
                        "is_readonly": false,
                        "is_writable": false,
                        "name": "test_test"
                    }
                ],
                "total": 5
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.Permission"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["minVersion"],
            "method": "list",
            "name": name,
            "offset": offset,
            "limit": limit,
            "action": "enum",
            "is_unite_permission": is_unite_permission,
            "with_inherit": with_inherit,
            "user_group_type": user_group_type,
        }
        return self.request_data(api_name, api_path, req_param, method="get")

    def set_folder_permissions(self, name: str, user_group_type: str, permissions: List[dict[str, object]]) -> dict:
        """
        Set folder permissions for a given folder.

        Parameters
        ----------
        name : str
            The folder name to set permissions for.
        user_group_type : str
            The type of user group to set permissions for.
            All known values are: `["system", "local_user", "local_group", "ldap_user", "ldap_group"]`.
        permissions : dict
            The permissions to set for the folder.

        Returns
        -------
        dict
            Success.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.Permission"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["minVersion"],
            "method": "set",
            "name": name,
            "user_group_type": user_group_type,
            "permissions": json.dumps(permissions),
        }
        return self.request_data(api_name, api_path, req_param, method="get")

    def get_local_group_permissions(self, group: str) -> dict:
        """
        Retrieve share permissions for a given group.

        Parameters
        ----------
        group : str
            The group to list permissions for.

        Returns
        -------
        dict
            Permissions of a group on Shared folders.

        Examples
        --------
        ```json
        {
            "data": {
                "shares": [
                    {
                        "is_aclmode": true,
                        "is_custom": false,
                        "is_deny": true,
                        "is_mask": false,
                        "is_readonly": false,
                        "is_sync_share": false,
                        "is_unite_permission": false,
                        "is_writable": false,
                        "name": "ActiveBackupforBusiness",
                        "share_path": "/volume3/ActiveBackupforBusiness"
                    }
                ],
                "total": 1
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.Permission"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": 1,
            "method": "list_by_group",
            "name": group,
            "user_group_type": "local_group",
            "share_type": json.dumps(
                ["dec", "local", "usb", "sata", "cluster",
                    "c2", "cold_storage", "worm"]
            ),
            "additional": json.dumps(["hidden", "encryption", "is_aclmode"]),
        }
        return self.request_data(api_name, api_path, req_param)

    def set_local_group_permissions(
        self, group: str, permissions: list[dict[str, Any]]
    ) -> dict:
        """
        Set group permissions for a given share.

        Parameters
        ----------
        group : str
            The group to set the permissions for.
        permissions : list[dict[str, Any]]
            The permissions to set for the group.

        Returns
        -------
        dict
            Success.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.Permission"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["minVersion"],
            "method": "set_by_user_group",
            "name": group,
            "user_group_type": "local_group",
            "permissions": json.dumps(permissions),
        }

        return self.request_data(api_name, api_path, req_param)


class KeyManagerStore(base_api.BaseApi):
    """Core Share KeyManager Store API implementation."""

    def init(self) -> dict:
        """
        Initialize KeyManagerStore API.

        Returns
        -------
        dict
            Not implemented yet.
        """

        raise NotImplementedError(
            "This method is not completly implemented yet. API return error 403")

        api_name = "SYNO.Core.Share.KeyManager.Store"
        version = self.core_list[api_name]["maxVersion"]
        api_path = self.core_list[api_name]["path"]
        req_param = {
            "version": version,
            "method": "init",
            "share_path": "/usr/syno/etc/.encrypt"
        }

        req_param_encrypted = {
            "passphrase": "",
        }

        # If using https don't use encryption
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def verify(self) -> dict:
        """
        Not implemented yet.

        Returns
        -------
        dict
            Not implemented yet.
        """

        raise NotImplementedError("This method is not implemented yet.")

        api_name = "SYNO.Core.Share.KeyManager.Store"
        version = self.core_list[api_name]["maxVersion"]
        api_path = self.core_list[api_name]["path"]
        req_param = {
            "version": version,
            "method": "verify",
        }

        req_param_encrypted = {
            "passphrase": "",
        }

        # If using https don't use encryption
        if self.session._secure:
            req_param.update(req_param_encrypted)
        else:
            encrypted_params = self.session.encrypt_params(req_param_encrypted)
            req_param.update(encrypted_params)

        return self.request_data(api_name, api_path, req_param, method="post")

    def explore(self) -> dict:
        """
        Explore KeyManagerStore API.

        Get list of existing stores.

        Returns
        -------
        dict
            List of stores existing on the NAS.

        Examples
        --------
        ```json
        {
            "data": {
                "stores": []
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.KeyManager.Store"
        version = self.core_list[api_name]["minVersion"]
        api_path = self.core_list[api_name]["path"]
        req_param = {
            "version": version,
            "method": "explore",
        }

        return self.request_data(api_name, api_path, req_param)


class KeyManagerAutoKey(base_api.BaseApi):
    """Core Share KeyManager AutoKey API implementation."""

    def list(self) -> dict:
        """
        List KeyManagerStore API.

        Returns
        -------
        dict
            List of keys in the manager.

        Examples
        --------
        ```json
        {
            "data": {
                "keys": []
            },
            "success": true
        }
        ```
        """
        api_name = "SYNO.Core.Share.KeyManager.AutoKey"
        version = self.core_list[api_name]["minVersion"]
        api_path = self.core_list[api_name]["path"]
        req_param = {
            "version": version,
            "method": "list",
        }

        return self.request_data(api_name, api_path, req_param)


class ShareLink(base_api.BaseApi):
    """
    Sharing links: creation, copy, removal and upload.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args : Any
        Positional arguments forwarded to ``BaseApi``.
    **kwargs : dict[str, object]
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``ShareLink`` unless the caller sets it.
    """

    def __init__(self,
                 *args,
                 **kwargs,
                 ) -> None:
        """
        Initialize the client with the right API list context.

        Parameters
        ----------
        *args : Any
            Positional arguments forwarded to ``BaseApi``.
        **kwargs : dict[str, object]
            Keyword arguments forwarded to ``BaseApi``. ``application`` is
            forced to ``ShareLink`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'ShareLink')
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
            Namespace, for example ``SYNO.ShareLink.Action``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the first namespace version that accepts the call.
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

    def action_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the share link actions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The list of share link actions.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def action_convert(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Convert an item into a share link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the share link conversion.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'convert',
                              post=True, **params)

    def action_copy(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Copy a share link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the share link copy.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'copy',
                              post=True, **params)

    def action_remove(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Remove a share link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the share link removal.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def action_upload(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Upload content to a share link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the share link upload.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'upload',
                              post=True, **params)

    def action_link_by_appid(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the share link for an application.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share link for the application.
        """
        api_name = 'SYNO.ShareLink.Action'
        return self._pkg_call(api_name, 'link_by_appid',
                              post=False, **params)


class ShareLinkManage(base_api.BaseApi):
    """
    Sharing links: configuration and quota.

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
            Namespace, for example ``SYNO.ShareLink.Manage``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the first namespace version that accepts the call.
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

    def share_link_manage_get_config(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the share link configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share link configuration.
        """
        api_name = 'SYNO.ShareLink.Manage'
        return self._pkg_call(api_name, 'get_config',
                              post=False, **params)

    def share_link_manage_set_config(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Set the share link configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the share link configuration update.
        """
        api_name = 'SYNO.ShareLink.Manage'
        return self._pkg_call(api_name, 'set_config',
                              post=True, **params)

    def share_link_manage_get_quota(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the share link quota.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share link quota.
        """
        api_name = 'SYNO.ShareLink.Manage'
        return self._pkg_call(api_name, 'get_quota',
                              post=False, **params)


class ShareLinkDownload(base_api.BaseApi):
    """
    Sharing links: download of the shared content.
    """

    def _rest_call(self,
                   api_name: str,
                   method: str,
                   api_version: int,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Call a namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.ShareLink.Download``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the requested namespace version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def sl_link_download(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Download the content of a shared link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the shared link.
        """
        return self._rest_call('SYNO.ShareLink.Download', 'download', 1,
                               **params)
