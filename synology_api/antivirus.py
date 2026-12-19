"""
Synology Antivirus Essential API wrapper.

Wraps the SYNO.AntiVirus.* APIs for managing
Antivirus Essential on DSM 7.x+.

Requires Antivirus Essential package installed
on the target NAS.

API endpoints
~~~~~~~~~~~~~
- SYNO.AntiVirus.Config      -- Antivirus configuration
- SYNO.AntiVirus.Schedule    -- Scan schedules
- SYNO.AntiVirus.Quarantine  -- Quarantined items
- SYNO.AntiVirus.General     -- System info & definitions
- SYNO.AntiVirus.Log         -- Scan logs (needs prior scans)
"""

from __future__ import annotations

from typing import Any

from synology_api.base_api import BaseApi


class Antivirus(BaseApi):
    """
    Synology Antivirus Essential API client.

    Manages antivirus configuration, scan schedules,
    quarantine, and system information via the
    SYNO.AntiVirus.* WebAPI endpoints.

    Requires Antivirus Essential installed on the target NAS.
    """

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.AntiVirus.Config - Configuration
    # ═══════════════════════════════════════════════════════════════════════

    def config_get(self) -> dict[str, object] | str:
        """
        Get antivirus configuration.

        Retrieves current antivirus settings including whitelist,
        scan behaviour, and virus action policy.

        Returns
        -------
        dict[str, object] or str
            Configuration dictionary with keys like ``enableWhitelist``,
            ``scanExtensionOnly``, ``smartScan``, ``updateBeforeScan``,
            and ``virusAction`` (e.g. ``"do_nothing"``, ``"clean"``,
            ``"quarantine"``, ``"delete"``).

        Examples
        --------
            >>> av.config_get()
        """
        api_name = "SYNO.AntiVirus.Config"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.AntiVirus.Schedule - Scan Schedules
    # ═══════════════════════════════════════════════════════════════════════

    def schedule_load(self) -> dict[str, object] | str:
        """
        Get all scheduled scan jobs.

        Returns the list of configured scan schedules
        with their activation status, trigger times,
        and scan types.

        Returns
        -------
        dict[str, object] or str
            Dictionary with ``jobCount`` (int) and
            ``scheduleScanJobs`` (list of schedule objects),
            each with keys ``activated``, ``triggerTime``,
            ``scanType``, and ``scanTarget``.

        Examples
        --------
            >>> av.schedule_load()
        """
        api_name = "SYNO.AntiVirus.Schedule"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "load"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.AntiVirus.Quarantine - Quarantined Items
    # ═══════════════════════════════════════════════════════════════════════

    def quarantine_load(
        self, start: int = 0, limit: int = 200
    ) -> dict[str, object] | str:
        """
        Get quarantined files with pagination.

        Lists files currently held in quarantine.

        Parameters
        ----------
        start : int, optional
            Starting offset for pagination (default 0).
        limit : int, optional
            Maximum items to return (default 200).

        Returns
        -------
        dict[str, object] or str
            Dictionary with ``quarantineCount`` (int) and
            ``quarantineArray`` (list of quarantined file objects).

        Examples
        --------
            >>> av.quarantine_load()
            >>> av.quarantine_load(start=200, limit=200)
        """
        api_name = "SYNO.AntiVirus.Quarantine"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {
                "version": info["maxVersion"],
                "method": "load",
                "start": start,
                "limit": limit,
            },
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.AntiVirus.General - System Info & Definitions
    # ═══════════════════════════════════════════════════════════════════════

    def general_sys_info(self) -> dict[str, object] | str:
        """
        Get antivirus system and definition information.

        Returns virus definition status, download progress,
        licence expiration, and overall protection status.

        Returns
        -------
        dict[str, object] or str
            Dictionary with keys like ``downloadSizeNow``,
            ``downloadSizeTotal``, ``licenceExpire``,
            ``button`` (UI status flags), and ``errormsg``.

        Examples
        --------
            >>> av.general_sys_info()
        """
        api_name = "SYNO.AntiVirus.General"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get_sys_info"},
        )


class AntiVirusExtras(BaseApi):
    """
    Antivirus: extensions, licenses, scans and allow list.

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
            Namespace, for example ``SYNO.AntiVirus.WhiteList``.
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

    def av_file_ext_load(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the scan file extensions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file extension entries.
        """
        api_name = 'SYNO.AntiVirus.FileExt'
        return self._pkg_call(api_name, 'load',
                              post=False, **params)

    def av_file_ext_add(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Add a file extension to the antivirus list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the file extension.
        """
        api_name = 'SYNO.AntiVirus.FileExt'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def av_file_ext_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Remove a file extension from the antivirus list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the file extension.
        """
        api_name = 'SYNO.AntiVirus.FileExt'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def av_purchase_get_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the antivirus license purchases.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The purchase entries under ``data['itemlist']``.
        """
        api_name = 'SYNO.AntiVirus.Purchase'
        return self._pkg_call(api_name, 'get_list',
                              post=False, **params)

    def av_purchase_sync(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Sync the antivirus license purchases.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the purchase sync is accepted.
        """
        api_name = 'SYNO.AntiVirus.Purchase'
        return self._pkg_call(api_name, 'sync',
                              post=True, **params)

    def av_scan_start_full(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Start a full antivirus scan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the full scan starts.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'start_full',
                              post=True, **params)

    def av_scan_start_system(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Start an antivirus scan of the system area.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the system scan starts.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'start_system',
                              post=True, **params)

    def av_scan_start_custom(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Start a custom antivirus scan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the custom scan.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'start_custom',
                              post=True, **params)

    def av_scan_pause(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Pause the running antivirus scan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the scan is paused.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'pause',
                              post=True, **params)

    def av_scan_resume(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Resume a paused antivirus scan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the scan is resumed.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'resume',
                              post=True, **params)

    def av_scan_stop(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Stop the running antivirus scan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the scan is stopped.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'stop',
                              post=True, **params)

    def av_scan_ack_result(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Acknowledge the latest antivirus scan result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the scan result is acknowledged.
        """
        api_name = 'SYNO.AntiVirus.Scan'
        return self._pkg_call(api_name, 'ack_result',
                              post=True, **params)

    def av_white_list_load(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the antivirus allow list entries.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The allow list entries.
        """
        api_name = 'SYNO.AntiVirus.WhiteList'
        return self._pkg_call(api_name, 'load',
                              post=False, **params)

    def av_white_list_add(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Add an entry to the antivirus allow list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the allow list entry.
        """
        api_name = 'SYNO.AntiVirus.WhiteList'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def av_white_list_add_quarantined(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Add a quarantined file to the antivirus allow list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the quarantined file.
        """
        api_name = 'SYNO.AntiVirus.WhiteList'
        return self._pkg_call(api_name, 'add_quarantined',
                              post=True, **params)

    def av_white_list_delete(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Remove an entry from the antivirus allow list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the allow list entry.
        """
        api_name = 'SYNO.AntiVirus.WhiteList'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)


class AntiVirusQuarantine(BaseApi):
    """
    Antivirus: quarantine, restore, deletion and retry.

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
            Namespace, for example ``SYNO.AntiVirus.Quarantine``.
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

    def av_quarantine_load(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the files held in antivirus quarantine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The quarantined file entries.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'load',
                              post=True, **params)

    def av_quarantine_task_status(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the status of a quarantine task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the quarantine task.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_status',
                              post=False, **params)

    def av_quarantine_task_delete_all(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Start a task that deletes all quarantined files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete task identifier under ``data['task_id']``.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_delete_all',
                              post=False, **params)

    def av_quarantine_task_restore_all(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Start a task that restores all quarantined files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore task identifier under ``data['task_id']``.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_restore_all',
                              post=False, **params)

    def av_quarantine_task_stop(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Stop a running quarantine task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the quarantine task.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_stop',
                              post=False, **params)

    def av_quarantine_task_delete_list(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Start a task that deletes the selected quarantined files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task identifier under ``data['task_id']`` for the delete job.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_delete_list',
                              post=False, **params)

    def av_quarantine_task_restore_list(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Start a task that restores the selected quarantined files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task identifier under ``data['task_id']`` for the restore job.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'task_restore_list',
                              post=False, **params)

    def av_quarantine_retry(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Retry the failed quarantine actions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the retry is accepted.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'retry',
                              post=False, **params)

    def av_quarantine_clear_failed_list(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Clear the list of failed quarantine actions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the failed list is cleared.
        """
        api_name = 'SYNO.AntiVirus.Quarantine'
        return self._pkg_call(api_name, 'clear_failed_list',
                              post=True, **params)
