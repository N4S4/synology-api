"""
Synology Core DirectoryServiceCheck API wrapper.

Provides a Python interface for directory service health checks
on Synology NAS devices, including domain join, LDAP, and
domain validation checks.
"""

from __future__ import annotations
from typing import Optional
from . import base_api
import json


class CoreDirectoryServiceCheck(base_api.BaseApi):
    """
    Core DirectoryServiceCheck API implementation for Synology NAS.

    Covers SYNO.Core.DirectoryServiceCheck.* endpoints.
    """

    # ================================================================== #
    #  SYNO.Core.DirectoryServiceCheck.*
    # ================================================================== #

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.Common
    # ------------------------------------------------------------------ #

    def directory_service_check_common_get(self) -> dict[str, object] | str:
        """
        Get common directory service check results.

        Returns
        -------
        dict[str, object] or str
            Common directory service check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_common_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger a common directory service check.

        Parameters
        ----------
        action : str, optional
            Check action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the common directory service check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.Debug
    # ------------------------------------------------------------------ #

    def directory_service_check_debug_get(self) -> dict[str, object] | str:
        """
        Get directory service debug check results.

        Returns
        -------
        dict[str, object] or str
            Debug check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Debug'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_debug_set(
        self,
        enable: Optional[bool] = None
    ) -> dict[str, object] | str:
        """
        Set directory service debug check mode.

        Parameters
        ----------
        enable : bool, optional
            Enable or disable debug mode.

        Returns
        -------
        dict[str, object] or str
            The save result for the directory service debug check mode.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Debug'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if enable is not None:
            req_param['enable'] = str(enable).lower()

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.Domain
    # ------------------------------------------------------------------ #

    def directory_service_check_domain_get(self) -> dict[str, object] | str:
        """
        Get domain directory service check results.

        Returns
        -------
        dict[str, object] or str
            Domain service check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Domain'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_domain_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger a domain directory service check.

        Parameters
        ----------
        action : str, optional
            Check action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the domain directory service check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Domain'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.DomainJoin
    # ------------------------------------------------------------------ #

    def directory_service_check_domain_join_get(self) -> dict[str, object] | str:
        """
        Get domain join service check results.

        Returns
        -------
        dict[str, object] or str
            Domain join check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_domain_join_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger a domain join service check.

        Parameters
        ----------
        action : str, optional
            Check action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the domain join service check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.DomainService
    # ------------------------------------------------------------------ #

    def directory_service_check_domain_service_get(self) -> dict[str, object] | str:
        """
        Get domain service directory check results.

        Returns
        -------
        dict[str, object] or str
            Domain service check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_domain_service_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger a domain service directory check.

        Parameters
        ----------
        action : str, optional
            Check action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the domain service directory check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.DomainValidation
    # ------------------------------------------------------------------ #

    def directory_service_check_domain_validation_get(self) -> dict[str, object] | str:
        """
        Get domain validation check results.

        Returns
        -------
        dict[str, object] or str
            Domain validation check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_domain_validation_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger a domain validation check.

        Parameters
        ----------
        action : str, optional
            Validation action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the domain validation check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.LDAP
    # ------------------------------------------------------------------ #

    def directory_service_check_ldap_get(self) -> dict[str, object] | str:
        """
        Get LDAP directory service check results.

        Returns
        -------
        dict[str, object] or str
            LDAP service check results.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_ldap_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Trigger an LDAP directory service check.

        Parameters
        ----------
        action : str, optional
            Check action to perform.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the LDAP directory service check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------ #
    #  SYNO.Core.DirectoryServiceCheck.Progress
    # ------------------------------------------------------------------ #

    def directory_service_check_progress_get(self) -> dict[str, object] | str:
        """
        Get directory service check progress.

        Returns
        -------
        dict[str, object] or str
            Directory service check progress.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Progress'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def directory_service_check_progress_set(
        self,
        action: Optional[str] = None
    ) -> dict[str, object] | str:
        """
        Set directory service check progress action.

        Parameters
        ----------
        action : str, optional
            Progress action (e.g., 'start', 'stop').

        Returns
        -------
        dict[str, object] or str
            The save result for the directory service check progress action.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Progress'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        if action is not None:
            req_param['action'] = action

        return self.request_data(api_name, api_path, req_param)


class DirectoryServiceChecks(base_api.BaseApi):
    """
    Domain and LDAP checks: SPN, GPO, clock synchronization, SMB and LDAP authentication, join and pre-join.

    Uses the full API list (``gen_list``): the namespaces in this area do not
    contain ``Core`` and would not be visible with the default filter.
    """

    def _ds_call(self,
                 api_name: str,
                 method: str,
                 post: bool = False,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Call a namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Core.DirectoryServiceCheck.DomainValidation``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The call result for the namespace, walking the versions down on
            error 103.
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

    def dsc_ldap_check_member_attr(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check the member attribute.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the member attribute.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_member_attr',
                             post=False, **params)

    def dsc_ldap_check_server_address(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check the LDAP server address.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the LDAP server address.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_server_address',
                             post=False, **params)

    def dsc_ldap_check_auth_info(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Check the LDAP authentication information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the LDAP authentication information.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_auth_info',
                             post=False, **params)

    def dsc_ldap_check_profile(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Check the LDAP profile.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the LDAP profile.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_profile',
                             post=False, **params)

    def dsc_ldap_check_user_name_empty(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check that the user name is not empty.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the that the user name is not empty.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_user_name_empty',
                             post=False, **params)

    def dsc_ldap_check_user_name_dup(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check the user names for duplicates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the user names for duplicates.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_user_name_dup',
                             post=False, **params)

    def dsc_ldap_check_user_id_empty(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check that the user ID is not empty.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the that the user ID is not empty.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_user_id_empty',
                             post=False, **params)

    def dsc_ldap_check_user_id_type(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check the type of the user ID.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the type of the user ID.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_user_id_type',
                             post=False, **params)

    def dsc_ldap_check_user_id_dup(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check the user IDs for duplicates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the user IDs for duplicates.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_user_id_dup',
                             post=False, **params)

    def dsc_ldap_check_group_name_empty(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Check that the group name is not empty.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the that the group name is not empty.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_group_name_empty',
                             post=False, **params)

    def dsc_ldap_check_group_name_dup(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check the group names for duplicates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the group names for duplicates.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_group_name_dup',
                             post=False, **params)

    def dsc_ldap_check_group_id_empty(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check that the group ID is not empty.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the that the group ID is not empty.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_group_id_empty',
                             post=False, **params)

    def dsc_ldap_check_group_id_type(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check the type of the group ID.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the type of the group ID.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_group_id_type',
                             post=False, **params)

    def dsc_ldap_check_group_id_dup(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check the group IDs for duplicates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the group IDs for duplicates.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_group_id_dup',
                             post=False, **params)

    def dsc_ldap_check_samba_schema(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check the Samba schema.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the Samba schema.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_samba_schema',
                             post=False, **params)

    def dsc_ldap_check_samba_ntpwd(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check the Samba NT password.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the Samba NT password.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.LDAP'
        return self._ds_call(api_name, 'check_samba_ntpwd',
                             post=False, **params)

    def dsc_domain_check_essential_spn(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check the essential SPNs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the essential SPNs.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_essential_spn',
                             post=False, **params)

    def dsc_domain_check_duplicate_spn(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check for duplicate SPNs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the for duplicate SPNs.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_duplicate_spn',
                             post=False, **params)

    def dsc_domain_check_gpo(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Check the group policy objects.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the group policy objects.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_gpo',
                             post=False, **params)

    def dsc_domain_check_machine_conflict(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check for a machine name conflict.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the for a machine name conflict is checked.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_machine_conflict',
                             post=False, **params)

    def dsc_domain_check_machine_password(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check the machine account password.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the machine account password.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_machine_password',
                             post=False, **params)

    def dsc_domain_check_time_sync(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check the clock synchronization.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the clock synchronization.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_time_sync',
                             post=False, **params)

    def dsc_domain_check_winbind_alive(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check whether winbind is running.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether winbind is running.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_winbind_alive',
                             post=False, **params)

    def dsc_domain_check_smb_conf(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check the SMB configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the SMB configuration.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_smb_conf',
                             post=False, **params)

    def dsc_domain_check_domain_files(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check the domain files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the domain files are checked.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_domain_files',
                             post=False, **params)

    def dsc_domain_check_dc_connection(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check the connection to the domain controller.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the connection to the domain controller.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_dc_connection',
                             post=False, **params)

    def dsc_domain_check_winbind_get(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the winbind check result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The winbind check result.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_winbind_get',
                             post=False, **params)

    def dsc_domain_check_userget(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the user lookup check result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The user lookup check result.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_userget',
                             post=False, **params)

    def dsc_domain_check_trust_direction(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Check the trust direction.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the trust direction.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_trust_direction',
                             post=False, **params)

    def dsc_domain_check_trustrpc(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check the trust RPC connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the trust RPC connection.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainValidation'
        return self._ds_call(api_name, 'check_trustrpc',
                             post=False, **params)

    def dsc_common_get_stages(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the stages of the directory check.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stages of the directory check.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'get_stages',
                             post=False, **params)

    def dsc_common_get_last_test(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the result of the last test.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the last test under ``data`` (``last_test_time``).
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'get_last_test',
                             post=False, **params)

    def dsc_common_set_last_test(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Set the result of the last test.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the result of the last test is saved.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'set_last_test',
                             post=True, **params)

    def dsc_common_test_dns_valid(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether the DNS resolution works.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the DNS resolution works.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_dns_valid',
                             post=True, **params)

    def dsc_common_test_dns_record(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check a DNS record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the DNS record.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_dns_record',
                             post=True, **params)

    def dsc_common_test_srv_target(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Check the SRV targets.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the SRV targets.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_srv_target',
                             post=True, **params)

    def dsc_common_test_srv_target_post(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Check the SRV targets with a POST request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the SRV targets with a POST request.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_srv_target_post',
                             post=True, **params)

    def dsc_common_set_dns(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Set the DNS servers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the DNS servers.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'set_dns',
                             post=True, **params)

    def dsc_common_test_mtu(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Check the MTU to the domain controller.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the MTU to the domain controller.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_mtu',
                             post=True, **params)

    def dsc_common_test_port(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Check the port to the domain controller.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the port to the domain controller.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_port',
                             post=True, **params)

    def dsc_common_test_port_by_domain(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check the ports of the domain controllers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the ports of the domain controllers.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_port_by_domain',
                             post=True, **params)

    def dsc_common_test_nas_ip_conflict(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Check the NAS IP address for conflicts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the NAS IP address for conflicts are checked.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_nas_ip_conflict',
                             post=True, **params)

    def dsc_common_test_ip_conflict(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check the IP address for conflicts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the IP address for conflicts.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_ip_conflict',
                             post=True, **params)

    def dsc_common_test_hostname_conflict(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check the hostname for conflicts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the hostname for conflicts.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.Common'
        return self._ds_call(api_name, 'test_hostname_conflict',
                             post=True, **params)

    def dsc_service_init_pre_service(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Initialize the pre-service check.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the pre-service check is initialized.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'init_pre_service',
                             post=True, **params)

    def dsc_service_sync_dc_time(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Sync the clock with the domain controller.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the clock with the domain controller is
            synchronized.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'sync_dc_time',
                             post=True, **params)

    def dsc_service_test_kinit(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Test the Kerberos ticket request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the Kerberos ticket request.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'test_kinit',
                             post=True, **params)

    def dsc_service_check_rodc(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Check the RODC status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the RODC status.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'check_rodc',
                             post=False, **params)

    def dsc_service_test_smb_auth(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Test the SMB authentication.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the SMB authentication.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'test_smb_auth',
                             post=True, **params)

    def dsc_service_test_smb_auth_local(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Test the SMB authentication with the local account.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the SMB authentication with the local account.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'test_smb_auth_local',
                             post=True, **params)

    def dsc_service_test_ldap_auth(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Test the LDAP authentication.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the LDAP authentication.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'test_ldap_auth',
                             post=True, **params)

    def dsc_service_check_computer_account(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Check the computer account.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the computer account is checked.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainService'
        return self._ds_call(api_name, 'check_computer_account',
                             post=False, **params)

    def dsc_join_join_domain(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Join the domain.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The join result for the domain.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'join_domain',
                             post=True, **params)

    def dsc_join_set_join_env(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the join environment.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the join environment.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'set_join_env',
                             post=True, **params)

    def dsc_join_set_ntp(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Set the NTP server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the NTP server is saved.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'set_ntp',
                             post=True, **params)

    def dsc_join_init_pre_join(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Initialize the pre-join.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the pre-join is initialized.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'init_pre_join',
                             post=True, **params)

    def dsc_join_gen_join_conf(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Generate the join configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The generate result for the join configuration.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'gen_join_conf',
                             post=True, **params)

    def dsc_join_record_smb_gpo(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Record the SMB GPO settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the SMB GPO settings are recorded.
        """
        api_name = 'SYNO.Core.DirectoryServiceCheck.DomainJoin'
        return self._ds_call(api_name, 'record_smb_gpo',
                             post=True, **params)
