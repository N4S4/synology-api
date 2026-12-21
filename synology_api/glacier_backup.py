"""
Glacier Backup: backup tasks, configuration, scheduling, archive exploration and restore.

The methods of this module were confirmed with a probe on the NAS: for
each of them the version that answers is reported. The package namespaces do not
contain ``Core`` and would not be visible with the default filter, so
the class uses the full API list.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class GlacierBackup(base_api.BaseApi):
    """
    Glacier Backup: tasks, schedules, exploration and restore.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  api_version: int,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace on a specific version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.GlacierBackup.Overview``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the called method on that version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(
            api_name, info['path'], req_param,
            method='post' if post else None)

    def glacier_backup_task_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the Glacier Backup tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task summary, including ``total`` and ``items``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Backup.Task', 'get', 1,
                              **params)

    def glacier_backup_task_conf_get(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the backup task configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task configuration.
        """
        return self._pkg_call('SYNO.GlacierBackup.Backup.Task.Conf', 'get', 1,
                              **params)

    def glacier_backup_task_defaultadvanceschedule_get(self,
                                                       **params: object,
                                                       ) -> dict[str, object] | str:
        """
        Get the default advanced backup schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The default schedule under ``task.schedule``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Backup.Task.DefaultAdvanceSchedule', 'get', 1,
                              **params)

    def glacier_backup_task_detail_get(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Get the backup task details.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task details.
        """
        return self._pkg_call('SYNO.GlacierBackup.Backup.Task.Detail', 'get', 1,
                              **params)

    def glacier_backup_task_schedule_get(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the backup task schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task schedule.
        """
        return self._pkg_call('SYNO.GlacierBackup.Backup.Task.Schedule', 'get', 1,
                              **params)

    def glacier_explore_job_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the archive exploration jobs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exploration jobs, with ``jobList`` and ``jobRunning``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Job', 'get', 1,
                              **params)

    def glacier_explore_job_peakrate_check(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Check the exploration peak rate.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The peak rate check result.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Job.PeakRate', 'check', 1,
                              **params)

    def glacier_explore_job_setting_get(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the exploration job settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exploration settings, including ``overwriteFile`` and
            ``restoreToSource``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Job.Setting', 'get', 1,
                              **params)

    def glacier_explore_task_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the exploration tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exploration tasks, with ``bkpTasks`` and ``taskCount``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Task', 'get', 1,
                              **params)

    def glacier_explore_task_file_get(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the files of an exploration task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exploration task files.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Task.File', 'get', 1,
                              **params)

    def glacier_explore_task_file_detail_get(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Get the details of an exploration task file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exploration task file details.
        """
        return self._pkg_call('SYNO.GlacierBackup.Explore.Task.File.Detail', 'get', 1,
                              **params)

    def glacier_log_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the Glacier Backup logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Glacier Backup logs.
        """
        return self._pkg_call('SYNO.GlacierBackup.Log', 'get', 1,
                              **params)

    def glacier_overview_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the Glacier Backup overview.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The overview, with ``task_list``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Overview', 'get', 1,
                              **params)

    def glacier_restore_peakrate_check(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check the restore peak rate.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The peak rate check result.
        """
        return self._pkg_call('SYNO.GlacierBackup.Restore.PeakRate', 'check', 1,
                              **params)

    def glacier_restore_share_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the restore shares.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore shares.
        """
        return self._pkg_call('SYNO.GlacierBackup.Restore.Share', 'get', 1,
                              **params)

    def glacier_restore_task_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the restore tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore tasks, with ``restoreinfo``.
        """
        return self._pkg_call('SYNO.GlacierBackup.Restore.Task', 'get', 1,
                              **params)

    def glacier_source_folder_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the source folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The source folders.
        """
        return self._pkg_call('SYNO.GlacierBackup.Source.Folder', 'get', 1,
                              **params)


class GlacierBackupExtras(base_api.BaseApi):
    """
    Glacier Backup: connection test and local database maintenance.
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
            Namespace, for example ``SYNO.GlacierBackup.Db``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the called method on that version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def gbx_connection_test(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Test the Glacier Backup connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection test result.
        """
        return self._rest_call('SYNO.GlacierBackup.Connection', 'test', 1,
                               **params)

    def gbx_db_check_dirty_and_upgrade(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check the local database and upgrade it if dirty.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The database status, with ``isAppRestore`` and
            ``isDatabaseDirty``.
        """
        return self._rest_call('SYNO.GlacierBackup.Db', 'check_dirty_and_upgrade', 1,
                               **params)
