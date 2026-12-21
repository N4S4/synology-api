"""Central Management System (CMS) API wrapper."""
from __future__ import annotations

from . import base_api


class CMS(base_api.BaseApi):
    """
    Central Management System: managed NAS, policies, tasks and storage.

    The namespace does not contain ``Core``: without ``application`` the API
    list would stay empty and every method would raise KeyError. The
    constructor sets the correct filter.

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``CMS`` unless the caller sets it.
    """

    def __init__(self,
                 *args,
                 **kwargs,
                 ) -> None:
        """
        Initialize the client with the right API list context.

        Parameters
        ----------
        *args
            Positional arguments forwarded to ``BaseApi``.
        **kwargs
            Keyword arguments forwarded to ``BaseApi``. ``application`` is
            forced to ``CMS`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'CMS')
        super().__init__(*args, **kwargs)

    def _cms_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a CMS namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.CMS.DS``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            API response.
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

    def ds_list(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        List the managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The managed NAS, with ``ds_info_list``, ``count`` and ``total``.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def ds_get(self,
               **params: object,
               ) -> dict[str, object] | str:
        """
        Get a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The managed NAS details.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def ds_get_by_sn(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get a managed NAS by serial number.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The managed NAS details.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'get_by_sn',
                              post=False, **params)

    def ds_shutdown(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Shut down a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shutdown result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'shutdown',
                              post=True, **params)

    def ds_wakeup(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Wake up a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The wakeup result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'wakeup',
                              post=True, **params)

    def ds_reboot(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Reboot a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reboot result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'reboot',
                              post=True, **params)

    def ds_delete(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Delete a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def ds_update(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Update the managed NAS information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'update',
                              post=True, **params)

    def ds_set(self,
               **params: object,
               ) -> dict[str, object] | str:
        """
        Set the managed NAS configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def ds_connect_by_iframe(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Open a managed NAS session in an iframe.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The iframe connection result.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'connect_by_iframe',
                              post=True, **params)

    def ds_relay(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Forward a request to a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The relay response.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'relay',
                              post=True, **params)

    def ds_get_quickconnect(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the QuickConnect details of a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The QuickConnect details.
        """
        api_name = 'SYNO.CMS.DS'
        return self._cms_call(api_name, 'get_quickconnect',
                              post=False, **params)

    def ds_app_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the applications on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The applications.
        """
        api_name = 'SYNO.CMS.DS.App'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def ds_app_icon_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the icon of an application on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The application icon.
        """
        api_name = 'SYNO.CMS.DS.App.Icon'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def ds_package_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the packages on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The packages.
        """
        api_name = 'SYNO.CMS.DS.Package'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def ds_package_install(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Install a package on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The install result.
        """
        api_name = 'SYNO.CMS.DS.Package'
        return self._cms_call(api_name, 'install',
                              post=True, **params)

    def ds_package_detail(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the details of a package on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The package details.
        """
        api_name = 'SYNO.CMS.DS.Package'
        return self._cms_call(api_name, 'detail',
                              post=False, **params)

    def ds_package_monitor_list_get(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the package monitoring list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The monitored packages, with ``packages``.
        """
        api_name = 'SYNO.CMS.DS.Package.MonitorList'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def ds_package_monitor_list_set(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Set the package monitoring list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.DS.Package.MonitorList'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def ds_upgrade_start(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Start the DSM upgrade on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade start result.
        """
        api_name = 'SYNO.CMS.DS.Upgrade'
        return self._cms_call(api_name, 'start',
                              post=True, **params)

    def ds_upgrade_progress(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the DSM upgrade progress on a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade progress.
        """
        api_name = 'SYNO.CMS.DS.Upgrade'
        return self._cms_call(api_name, 'progress',
                              post=False, **params)

    def ds_upgrade_patch_download(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Download an upgrade patch for a managed NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result.
        """
        api_name = 'SYNO.CMS.DS.Upgrade.Patch'
        return self._cms_call(api_name, 'download',
                              post=True, **params)

    def ds_group_create(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Create a managed NAS group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.CMS.DSGroup'
        return self._cms_call(api_name, 'create',
                              post=True, **params)

    def ds_group_set(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Update a managed NAS group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.DSGroup'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def ds_group_delete(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Delete a managed NAS group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.DSGroup'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def ds_group_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        List the managed NAS groups.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The groups, with ``group_info``.
        """
        api_name = 'SYNO.CMS.DSGroup'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def export_export(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Export the CMS configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result.
        """
        api_name = 'SYNO.CMS.Export'
        return self._cms_call(api_name, 'export',
                              post=True, **params)

    def export_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the CMS exports.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exports, with ``logs`` and ``total``.
        """
        api_name = 'SYNO.CMS.Export'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def free_ds_search(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Search for unmanaged NAS on the network.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search task, with ``task_id``.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'search',
                              post=False, **params)

    def free_ds_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the unmanaged NAS found on the network.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unmanaged NAS.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def free_ds_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unmanaged NAS details.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def free_ds_trigger_join(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Trigger the join of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The trigger result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'trigger_join',
                              post=True, **params)

    def free_ds_check(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Check an unmanaged NAS before joining.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'check',
                              post=True, **params)

    def free_ds_accept(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Accept an unmanaged NAS into CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The accept result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'accept',
                              post=True, **params)

    def free_ds_reject(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Reject an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reject result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'reject',
                              post=True, **params)

    def free_ds_create_record(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Create a record for an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'create_record',
                              post=False, **params)

    def free_ds_upload_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the uploads of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The uploads.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'upload_list',
                              post=False, **params)

    def free_ds_group_check(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Check the group of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The group check result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'group_check',
                              post=True, **params)

    def free_ds_group_check_cancel(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Cancel the group check of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'group_check_cancel',
                              post=True, **params)

    def free_ds_check_polling(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Poll the check of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The polling result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'check_polling',
                              post=False, **params)

    def free_ds_group_join(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Join the group of an unmanaged NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The join result.
        """
        api_name = 'SYNO.CMS.FreeDS'
        return self._cms_call(api_name, 'group_join',
                              post=True, **params)

    def info_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the CMS information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The CMS information, with ``is_manager``, ``version`` and ``version_string``.
        """
        api_name = 'SYNO.CMS.Info'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def log_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the CMS logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The logs, with ``objects`` and the counters.
        """
        api_name = 'SYNO.CMS.Log'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def log_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete the CMS logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.Log'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def log_export(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Export the CMS logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data.
        """
        api_name = 'SYNO.CMS.Log'
        return self._cms_call(api_name, 'export',
                              post=True, **params)

    def overview_get(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the CMS overview.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The overview, with the ``Ds``, ``Volume``, ``Disk`` and ``Upgrade`` summaries.
        """
        api_name = 'SYNO.CMS.Overview'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def patch_path_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the patch path.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The patch path, with ``patch_fullpath``.
        """
        api_name = 'SYNO.CMS.Patch.Path'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def patch_path_set(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Set the patch path.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.Patch.Path'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def policy_create(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Create a policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.CMS.Policy'
        return self._cms_call(api_name, 'create',
                              post=True, **params)

    def policy_set(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Update a policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.Policy'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def policy_delete(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Delete a policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.Policy'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def policy_apply(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Apply a policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The apply result.
        """
        api_name = 'SYNO.CMS.Policy'
        return self._cms_call(api_name, 'apply',
                              post=True, **params)

    def policy_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the policies.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The policies, with ``gpo_list`` and the counts.
        """
        api_name = 'SYNO.CMS.Policy'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def policy_chain_preview(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Preview a policy chain.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The chain preview.
        """
        api_name = 'SYNO.CMS.Policy.Chain'
        return self._cms_call(api_name, 'preview',
                              post=False, **params)

    def policy_chain_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the policy chains.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The policy chains.
        """
        api_name = 'SYNO.CMS.Policy.Chain'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def policy_chain_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Set a policy chain.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.CMS.Policy.Chain'
        return self._cms_call(api_name, 'set',
                              post=True, **params)

    def policy_editor_ca_check(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Check a certificate authority in the policy editor.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result.
        """
        api_name = 'SYNO.CMS.PolicyEditor.CA'
        return self._cms_call(api_name, 'check',
                              post=True, **params)

    def policy_editor_file_check(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Check a file in the policy editor.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result.
        """
        api_name = 'SYNO.CMS.PolicyEditor.File'
        return self._cms_call(api_name, 'check',
                              post=True, **params)

    def policy_editor_package_info(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the package information in the policy editor.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The package information.
        """
        api_name = 'SYNO.CMS.PolicyEditor.Package'
        return self._cms_call(api_name, 'info',
                              post=False, **params)

    def policy_editor_package_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the packages in the policy editor.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The packages, with their IDs and names.
        """
        api_name = 'SYNO.CMS.PolicyEditor.Package'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def policy_editor_patch_info(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the patch information in the policy editor.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The patch information.
        """
        api_name = 'SYNO.CMS.PolicyEditor.Patch'
        return self._cms_call(api_name, 'info',
                              post=False, **params)

    def rpc_join(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Join the CMS RPC.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The join result.
        """
        api_name = 'SYNO.CMS.RPC'
        return self._cms_call(api_name, 'join',
                              post=True, **params)

    def rpc_disjoin(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Disjoin the CMS RPC.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disjoin result.
        """
        api_name = 'SYNO.CMS.RPC'
        return self._cms_call(api_name, 'disjoin',
                              post=True, **params)

    def rpc_echo(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Echo a CMS RPC request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The echo result.
        """
        api_name = 'SYNO.CMS.RPC'
        return self._cms_call(api_name, 'echo',
                              post=False, **params)

    def rpc_client_info_push(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Push client information to CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The push result.
        """
        api_name = 'SYNO.CMS.RPC.ClientInfo'
        return self._cms_call(api_name, 'push',
                              post=True, **params)

    def rpc_log_push(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Push logs to CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The push result.
        """
        api_name = 'SYNO.CMS.RPC.Log'
        return self._cms_call(api_name, 'push',
                              post=True, **params)

    def rpc_policy_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get a policy through CMS RPC.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The policy.
        """
        api_name = 'SYNO.CMS.RPC.Policy'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def rpc_policy_file_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get a policy file through CMS RPC.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The policy file.
        """
        api_name = 'SYNO.CMS.RPC.Policy.File'
        return self._cms_call(api_name, 'get',
                              post=False, **params)

    def service_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the CMS services.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The services, with their statistics.
        """
        api_name = 'SYNO.CMS.Service'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def service_detail_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the CMS service details.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The service details.
        """
        api_name = 'SYNO.CMS.Service.Detail'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def share_list(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        List the managed shares.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shares, with ``share_info`` and ``total``.
        """
        api_name = 'SYNO.CMS.Share'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def storage_disk_group_list(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        List the disk groups seen by CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk groups.
        """
        api_name = 'SYNO.CMS.Storage.DiskGroup'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def storage_hdd_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the hard drives seen by CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The hard drives.
        """
        api_name = 'SYNO.CMS.Storage.HDD'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def storage_hdd_status_list(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the hard drive statuses seen by CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The hard drive statuses.
        """
        api_name = 'SYNO.CMS.Storage.HDD.Status'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def storage_volume_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the volumes seen by CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The volumes.
        """
        api_name = 'SYNO.CMS.Storage.Volume'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def storage_volume_status_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the volume statuses seen by CMS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The volume statuses.
        """
        api_name = 'SYNO.CMS.Storage.Volume.Status'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def task_list(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        List the CMS tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The tasks, with ``tasks`` and ``total``.
        """
        api_name = 'SYNO.CMS.Task'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def task_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a CMS task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.Task'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def task_create(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a CMS task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.CMS.Task'
        return self._cms_call(api_name, 'create',
                              post=True, **params)

    def task_cancel(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Cancel a CMS task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result.
        """
        api_name = 'SYNO.CMS.Task'
        return self._cms_call(api_name, 'cancel',
                              post=True, **params)

    def task_script_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the CMS task scripts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task scripts, with ``scripts`` and ``total``.
        """
        api_name = 'SYNO.CMS.Task.Script'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def task_script_import(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Import a CMS task script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result.
        """
        api_name = 'SYNO.CMS.Task.Script'
        return self._cms_call(api_name, 'import',
                              post=True, **params)

    def task_script_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Delete a CMS task script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.CMS.Task.Script'
        return self._cms_call(api_name, 'delete',
                              post=True, **params)

    def task_target_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the targets of a CMS task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task targets.
        """
        api_name = 'SYNO.CMS.Task.Target'
        return self._cms_call(api_name, 'list',
                              post=False, **params)

    def tree_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the CMS tree.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The tree nodes.
        """
        api_name = 'SYNO.CMS.Tree'
        return self._cms_call(api_name, 'get',
                              post=False, **params)
