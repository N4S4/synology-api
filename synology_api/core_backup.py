"""Synology Hyper Backup API."""
from __future__ import annotations
from . import base_api


class Backup(base_api.BaseApi):
    """Synology Hyper Backup API."""

    def backup_repository_get(self, task_id: str) -> dict[str, object] | str:
        """
        Get repository information for a given task.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            Repository information.
        """
        api_name = 'SYNO.Backup.Repository'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'],
                     'method': 'get', 'task_id': task_id}

        return self.request_data(api_name, api_path, req_param)

    def backup_repository_list(self) -> dict[str, object] | str:
        """
        Get a list of all present repositories in Hyper Backup.

        Returns
        -------
        dict[str, object] or str
            The backup repositories under ``data`` (``repo_list``, ``total``,
            ``offset``).
        """
        api_name = 'SYNO.Backup.Repository'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def backup_task_list(self) -> dict[str, object] | str:
        """
        Get current restoring information and a list of present tasks in Hyper Backup.

        Returns
        -------
        dict[str, object] or str
            The backup tasks and restore flags under ``data`` (``task_list``,
            ``total``, ``is_restoring``, ``is_snapshot_restoring``,
            ``is_lun_restoring``, ``is_data_restoring``, ``is_downloading``).
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def backup_task_status(self, task_id: str) -> dict[str, object] | str:
        """
        Get status and state of a task.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            Status and state information.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'],
                     'method': 'status', 'task_id': task_id}

        return self.request_data(api_name, api_path, req_param)

    def backup_task_get(self, task_id: str) -> dict[str, object] | str:
        """
        Get detailed task information.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            Task information.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'],
                     'method': 'get', 'task_id': task_id}

        return self.request_data(api_name, api_path, req_param)

    def backup_task_result(self, task_id: str) -> dict[str, object] | str:
        """
        Get last result summary information of a task.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            Last result summary.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'], 'method': 'status', 'blOnline': 'false',
                     'additional': '["last_bkp_time","next_bkp_time","last_bkp_result","is_modified","last_bkp_progress"]',
                     'task_id': task_id}

        return self.request_data(api_name, api_path, req_param)

    def backup_task_run(self, task_id: str) -> dict[str, object] | str:
        """
        Run backup task for corresponding task_id.

        If the task is not in backupable state, the API will return an error, usually 44xx.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The start result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'backup',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_task_cancel(self, task_id: str) -> dict[str, object] | str:
        """
        Cancel currently running backup task.

        If the task is not running, the API will return an error, usually 44xx.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the running backup task.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'cancel',
            'task_state': 'backupable',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_task_suspend(self, task_id: str) -> dict[str, object] | str:
        """
        Suspend currently running backup task.

        If the task is not running or not yet suspendable, the API will return an error, usually 44xx.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The suspend result for the running backup task.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'suspend',
            'task_state': 'backupable',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_task_discard(self, task_id: str) -> dict[str, object] | str:
        """
        Discard currently suspended backup task.

        If the task is not suspended, the request will not fail, and will fail to discard the task, leaving the task state as "Failed".

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The discard result for the suspended backup task.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'discard',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_task_resume(self, task_id: str) -> dict[str, object] | str:
        """
        Resume currently suspended backup task.

        If the task is not suspended, the request will not fail, and will fail to resume the task, leaving the task state as "Failed".

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The resume result for the suspended backup task.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'resume',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_task_remove(self, task_id_list: str) -> dict[str, object] | str:
        """
        Remove one or more backup tasks.

        Data in destination will not be removed. It is still possible to relink the task using the original .hbk file.
        The API requires an array of tasks to remove, it should be passed as a string with the following format:
        `task_id_list = '[29]'` or `task_id_list = '[29,15]'`

        Parameters
        ----------
        task_id_list : str
            List of task IDs as a string.

        Returns
        -------
        dict[str, object] or str
            The delete result for the selected backup tasks.
        """
        api_name = 'SYNO.Backup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'delete',
            'is_remove_data': False,
            'task_id_list': task_id_list
        }
        return self.request_data(api_name, api_path, req_param)

    def integrity_check_run(self, task_id: str) -> dict[str, object] | str:
        """
        Run integrity check for backup task.

        If the task is running, the request will not fail, and will fail to perform the integrity check due to target being busy.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The start result for the integrity check.
        """
        api_name = 'SYNO.Backup.Target'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'error_detect',
            'detect_data': True,
            'sessId': 'null',
            'sessKey': 'null',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def integrity_check_cancel(self, task_id: str) -> dict[str, object] | str:
        """
        Cancel currently running integrity check for backup task.

        If integrity check is not running, the API will return an error, usually 44xx.

        Parameters
        ----------
        task_id : str
            Task ID.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the running integrity check.
        """
        api_name = 'SYNO.Backup.Target'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'error_detect_cancel',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def hb_logs_get(
        self,
        limit: int = 1000,
        offset: int = 0,
        filter_keyword: str = '',
        # filter_level: str = '', For some reason when passing filter_level, the API returns error 120.
        filter_date_from: int = 0,
        filter_date_to: int = 0
    ) -> dict[str, object] | str:
        """
        Get Hyper Backup UI logs.

        `filter_date_from` and `filter_date_to` need to be passed in epoch format.

        Parameters
        ----------
        limit : int, optional
            Maximum number of logs to return (default is 1000).
        offset : int, optional
            Offset for pagination (default is 0).
        filter_keyword : str, optional
            Keyword to filter logs (default is '').
        filter_date_from : int, optional
            Start date in epoch format (default is 0).
        filter_date_to : int, optional
            End date in epoch format (default is 0).

        Returns
        -------
        dict[str, object] or str
            The log entries under ``data`` (``log_list``, ``total``,
            ``offset``, ``info_count``, ``warn_count``, ``error_count``).
        """
        api_name = 'SYNO.SDS.Backup.Client.Common.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'list',
            'limit': limit,
            'offset': offset,
            'filter_keyword': filter_keyword,
            # 'filter_level': filter_level,
            'filter_date_from': filter_date_from,
            'filter_date_to': filter_date_to
        }
        return self.request_data(api_name, api_path, req_param)

    def vault_target_list(self) -> dict[str, object]:
        """
        List all available targets in Vault.

        Returns
        -------
        dict[str, object]
            The vault targets under ``data['target_list']``.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Target'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def vault_concurrency_get(self) -> dict[str, object]:
        """
        Get number of concurrent tasks allowed to run in HB Vault.

        Returns
        -------
        dict[str, object]
            The concurrent task limit under ``data['parallel_backup_limit']``.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Config'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'get'
        }
        return self.request_data(api_name, api_path, req_param)

    def vault_concurrency_set(self, parallel_backup_limit: int = 2) -> dict[str, object]:
        """
        Set number of concurrent tasks allowed to run in HB Vault.

        Parameters
        ----------
        parallel_backup_limit : int, optional
            Number of concurrent tasks (default is 2).

        Returns
        -------
        dict[str, object]
            ``success`` true when the concurrent task limit is saved.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Config'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'set',
            'parallel_backup_limit': parallel_backup_limit
        }
        return self.request_data(api_name, api_path, req_param)

    def vault_target_settings_get(self, target_id: int) -> dict[str, object]:
        """
        Get settings of a target.

        Parameters
        ----------
        target_id : int
            Target ID.

        Returns
        -------
        dict[str, object]
            Target settings.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Target'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'detail',
            'target_id': target_id
        }
        return self.request_data(api_name, api_path, req_param)

    def vault_task_statistics_get(self, task_id: int) -> dict[str, object]:
        """
        Get statistics for a given task.

        Parameters
        ----------
        task_id : int
            Task ID.

        Returns
        -------
        dict[str, object]
            Task statistics.
        """
        api_name = 'SYNO.SDS.Backup.Server.Common.Statistic'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'get',
            'additional': '["volume_size"]',
            'task_id': task_id
        }
        return self.request_data(api_name, api_path, req_param)

    def vault_target_logs_get(
        self,
        target_id: int,
        limit: int = 1000,
        offset: int = 0
    ) -> dict[str, object]:
        """
        Get logs for a given target.

        Parameters
        ----------
        target_id : int
            Target ID.
        limit : int, optional
            Maximum number of logs to return (default is 1000).
        offset : int, optional
            Offset for pagination (default is 0).

        Returns
        -------
        dict[str, object]
            Logs information.
        """
        api_name = 'SYNO.SDS.Backup.Server.Common.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['minVersion'],
            'method': 'list',
            'limit': limit,
            'offset': offset,
            'filter_target_id': target_id
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_app_get_icon(self) -> dict:
        """
        Get the Hyper Backup application icon.

        Returns
        -------
        dict
            The icon of the backup application.
        """
        api_name = "SYNO.Backup.App"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_icon",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_app_list(self) -> dict:
        """
        List all backup tasks currently configured in Hyper Backup.

        Returns
        -------
        dict
            The backup applications configured in Hyper Backup.
        """
        api_name = "SYNO.Backup.App.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_app_mysql_check(self) -> dict:
        """
        Check whether MySQL/MariaDB backup support is available on the NAS.

        Returns
        -------
        dict
            Whether MySQL/MariaDB backup support is available.
        """
        api_name = "SYNO.Backup.App.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "mysql_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_app_surveillance_check(self) -> dict:
        """
        Check whether Surveillance Station backup support is available on the NAS.

        Returns
        -------
        dict
            Whether Surveillance Station backup support is available.
        """
        api_name = "SYNO.Backup.App.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "surveillance_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_app_list(self) -> dict:
        """
        List available restore points/tasks in Hyper Backup.

        Returns
        -------
        dict
            The applications available for restore.
        """
        api_name = "SYNO.Backup.App.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_app_mysql_check(self) -> dict:
        """
        Check whether MySQL/MariaDB restore capability is available.

        Returns
        -------
        dict
            Whether MySQL/MariaDB restore is available.
        """
        api_name = "SYNO.Backup.App.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "mysql_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_app_surveillance_check(self) -> dict:
        """
        Check whether Surveillance Station restore capability is available.

        Returns
        -------
        dict
            Whether Surveillance Station restore is available.
        """
        api_name = "SYNO.Backup.App.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "surveillance_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_backup(self) -> dict:
        """
        Trigger an automatic backup based on the configured schedule.

        Returns
        -------
        dict
            The start result for the automatic configuration backup.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "backup",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_download_private_key(self) -> dict:
        """
        Download the private key used for encrypted backup archives.

        Returns
        -------
        dict
            The private key used for the encrypted backup archives.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "download_private_key",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_get(self) -> dict:
        """
        Get the current auto-backup configuration (schedule, targets, encryption).

        Returns
        -------
        dict
            The current auto-backup configuration (schedule, targets and
            encryption).
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_get_meta(self) -> dict:
        """
        Get metadata about the auto-backup configuration.

        Returns
        -------
        dict
            The metadata of the auto-backup configuration.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_meta",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_list(self) -> dict:
        """
        List all auto-backup configuration entries.

        Returns
        -------
        dict
            The auto-backup configuration entries.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_restore(self) -> dict:
        """
        Restore system configuration from an auto-backup archive.

        Returns
        -------
        dict
            The restore result for the auto-backup configuration.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "restore",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_set(self) -> dict:
        """
        Set or update the auto-backup configuration.

        Returns
        -------
        dict
            The save result for the auto-backup configuration.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_status(self) -> dict:
        """
        Get the current status of auto-backup operations.

        Returns
        -------
        dict
            The current status of automatic backup operations.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "status",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def autobackup_config_upload_private_key(self) -> dict:
        """
        Upload a private key for encrypting future auto-backup archives.

        Returns
        -------
        dict
            The upload result for the private key.
        """
        api_name = "SYNO.Backup.Config.AutoBackup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "upload_private_key",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_config_download(self) -> dict:
        """
        Download a system configuration backup archive.

        Returns
        -------
        dict
            The system configuration backup archive.
        """
        api_name = "SYNO.Backup.Config.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "download",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_config_list(self) -> dict:
        """
        List available system configuration backup archives.

        Returns
        -------
        dict
            The available system configuration backup archives.
        """
        api_name = "SYNO.Backup.Config.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_config_start(self) -> dict:
        """
        Start a system configuration backup immediately.

        Returns
        -------
        dict
            The start result for the configuration backup.
        """
        api_name = "SYNO.Backup.Config.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "start",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def backup_config_status(self) -> dict:
        """
        Get the status of a system configuration backup operation.

        Returns
        -------
        dict
            The status of the configuration backup.
        """
        api_name = "SYNO.Backup.Config.Backup"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "status",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_check(self) -> dict:
        """
        Verify the integrity and compatibility of a restore archive.

        Returns
        -------
        dict
            The check result for the restore archive.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_delete(self) -> dict:
        """
        Delete a saved system configuration restore archive.

        Returns
        -------
        dict
            The delete result for the restore archive.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_list(self) -> dict:
        """
        List available system configuration restore archives.

        Returns
        -------
        dict
            The available configuration restore archives.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_list_conflict(self) -> dict:
        """
        List any conflicts detected in a restore archive.

        Returns
        -------
        dict
            The conflicts found in the restore archive.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list_conflict",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_start(self) -> dict:
        """
        Start a system configuration restore operation.

        Returns
        -------
        dict
            The start result for the configuration restore.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "start",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_status(self) -> dict:
        """
        Get the status of a restore operation.

        Returns
        -------
        dict
            The status of the restore operation.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "status",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def restore_config_upload(self) -> dict:
        """
        Upload a system configuration archive for restore.

        Returns
        -------
        dict
            The upload result for the restore archive.
        """
        api_name = "SYNO.Backup.Config.Restore"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "upload",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------
    # SYNO.Backup.Storage: Hyper Backup destinations, the cloud provider
    # containers, the S3 buckets and the local, network and rsync folders.
    # ------------------------------------------------------------------

    def _storage_call(self,
                      api_name: str,
                      method: str,
                      post: bool = False,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Call a backup storage namespace, walking versions down on 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Backup.Storage.S3.Bucket``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the storage namespace call.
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

    def storage_amazon_cloud_drive_list(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        List the Amazon Cloud Drive destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Amazon Cloud Drive destination containers configured in Hyper
            Backup.
        """
        api_name = 'SYNO.Backup.Storage.AmazonCloudDrive.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_amazon_cloud_drive_create(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Create an Amazon Cloud Drive destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Amazon Cloud Drive container.
        """
        api_name = 'SYNO.Backup.Storage.AmazonCloudDrive.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_azure_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the Azure destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Azure destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.Azure.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_azure_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create an Azure destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Azure container.
        """
        api_name = 'SYNO.Backup.Storage.Azure.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_connect_network_list(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the network destinations of the Connect storage type.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The network destinations available to Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.Connect.Network'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_dropbox_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the Dropbox destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Dropbox destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.Dropbox.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_dropbox_create(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Create a Dropbox destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Dropbox container.
        """
        api_name = 'SYNO.Backup.Storage.Dropbox.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_google_drive_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the Google Drive destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Google Drive destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.GoogleDrive.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_google_drive_create(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Create a Google Drive destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Google Drive container.
        """
        api_name = 'SYNO.Backup.Storage.GoogleDrive.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_hidrive_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the HiDrive destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The HiDrive destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.HiDrive.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_hidrive_create(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Create a HiDrive destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the HiDrive container.
        """
        api_name = 'SYNO.Backup.Storage.HiDrive.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_openstack_container_list(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List the OpenStack destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The OpenStack destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.OpenStack.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_openstack_container_create(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Create an OpenStack destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the OpenStack container.
        """
        api_name = 'SYNO.Backup.Storage.OpenStack.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_openstack_region_list(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        List the OpenStack regions available as a destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The OpenStack regions available as a backup destination.
        """
        api_name = 'SYNO.Backup.Storage.OpenStack.Region'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_s3_bucket_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the S3 buckets available as a destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The S3 buckets available as a backup destination.
        """
        api_name = 'SYNO.Backup.Storage.S3.Bucket'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_s3_bucket_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create an S3 bucket for a destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the S3 bucket.
        """
        api_name = 'SYNO.Backup.Storage.S3.Bucket'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_share_local_list(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the local shared folders usable as a backup destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The local shared folders under ``data['share_list']``; each row
            holds the share name, a numeric type, a description, the mount
            point and a boolean flag.
        """
        api_name = 'SYNO.Backup.Storage.Share.Local'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_share_network_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the remote shared folders usable as a destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remote shared folders available as a backup destination.
        """
        api_name = 'SYNO.Backup.Storage.Share.Network'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_share_rsync_list(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the rsync destinations of the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rsync destinations available to Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.Share.Rsync'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_webdav_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the WebDAV destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The WebDAV destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.WebDAV.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_webdav_create(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Create a WebDAV destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the WebDAV container.
        """
        api_name = 'SYNO.Backup.Storage.WebDAV.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)

    def storage_hibic_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the hubiC destination containers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The hubiC destination containers configured in Hyper Backup.
        """
        api_name = 'SYNO.Backup.Storage.hubiC.Container'
        return self._storage_call(api_name, 'list',
                                  post=False, **params)

    def storage_hibic_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create a hubiC destination container.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the hubiC container.
        """
        api_name = 'SYNO.Backup.Storage.hubiC.Container'
        return self._storage_call(api_name, 'create',
                                  post=True, **params)


class S2SServer(base_api.BaseApi):
    """Synology S2S (Server-to-Server) backup API wrapper."""

    def s2s_server_get(self) -> dict:
        """
        Get the current Server-to-Server backup server configuration (task list, schedule, targets).

        Returns
        -------
        dict
            The Server to Server configuration (task list, schedule and
            targets).
        """
        api_name = "SYNO.S2S.Server"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def s2s_server_set(self) -> dict:
        """
        Set or update the Server-to-Server backup server configuration.

        Returns
        -------
        dict
            The save result for the Server to Server configuration.
        """
        api_name = "SYNO.S2S.Server"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)


# ------------------------------------------------------------------
# Disaster Recovery / Snapshot Replication
# ------------------------------------------------------------------


class DRNode(base_api.BaseApi):
    """Synology Disaster Recovery / Snapshot Replication API wrapper."""

    def dr_node_check_and_reset(self) -> dict:
        """
        Check the DR node status and reset if needed (used during setup/recovery).

        Returns
        -------
        dict
            The check and reset result for the DR node.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_and_reset",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_get_net_info(self) -> dict:
        """
        Get network information for the local DR node.

        Returns
        -------
        dict
            The network information of the local DR node.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_net_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_get_remote_net_info(self) -> dict:
        """
        Get network information for the remote DR partner node.

        Returns
        -------
        dict
            The network information of the remote DR partner.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_remote_net_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_info(self) -> dict:
        """
        Get general information and status of the DR node.

        Returns
        -------
        dict
            The general information and status of the DR node.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_reset(self) -> dict:
        """
        Reset the DR node configuration to factory defaults.

        Returns
        -------
        dict
            The reset result for the DR node configuration.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "reset",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_test_connection(self) -> dict:
        """
        Test the network connection to the remote DR partner node.

        Returns
        -------
        dict
            The connection test result for the remote DR partner.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_connection",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_test_download_speed(self) -> dict:
        """
        Run a download speed test to the remote DR partner.

        Returns
        -------
        dict
            The download speed test result from the remote DR partner.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_download_speed",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_test_privilege(self) -> dict:
        """
        Verify that the DR node has sufficient privileges for replication.

        Returns
        -------
        dict
            Whether the DR node has the privileges needed for replication.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_privilege",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_node_test_sync_speed(self) -> dict:
        """
        Run a sync speed benchmark between local and remote DR nodes.

        Returns
        -------
        dict
            The sync speed benchmark between the local and remote DR nodes.
        """
        api_name = "SYNO.DR.Node"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_sync_speed",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_create(self) -> dict:
        """
        Create credentials for authenticating with a remote DR partner node.

        Returns
        -------
        dict
            The create result for the DR partner credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_delete(self) -> dict:
        """
        Delete stored DR partner credentials.

        Returns
        -------
        dict
            The delete result for the stored DR partner credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_get(self) -> dict:
        """
        Get the current DR partner credential details.

        Returns
        -------
        dict
            The DR partner credential details.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_list(self) -> dict:
        """
        List all stored DR partner credentials.

        Returns
        -------
        dict
            The stored DR partner credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_relay(self) -> dict:
        """
        Relay/forward credentials through an intermediate DR node.

        Returns
        -------
        dict
            The relay result for the DR credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "relay",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_reverse_create(self) -> dict:
        """
        Create reverse credentials so the partner node can authenticate back.

        Returns
        -------
        dict
            The create result for the reverse DR partner credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "reverse_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_set(self) -> dict:
        """
        Set or update DR partner credentials.

        Returns
        -------
        dict
            The save result for the DR partner credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_temp_create(self) -> dict:
        """
        Create temporary credentials for one-time DR operations.

        Returns
        -------
        dict
            The create result for the temporary DR credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "temp_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_temp_reverse_create(self) -> dict:
        """
        Create temporary reverse credentials for partner node.

        Returns
        -------
        dict
            The create result for the temporary reverse DR credentials.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "temp_reverse_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_test_create(self) -> dict:
        """
        Test-validate credential creation parameters before committing.

        Returns
        -------
        dict
            The validation result for the credential creation parameters.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_test_reverse_create(self) -> dict:
        """
        Test-validate reverse credential parameters before committing.

        Returns
        -------
        dict
            The validation result for the reverse credential parameters.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_reverse_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_credential_test_set(self) -> dict:
        """
        Test-validate credential update parameters before committing.

        Returns
        -------
        dict
            The validation result for the credential update parameters.
        """
        api_name = "SYNO.DR.Node.Credential"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_session_create(self) -> dict:
        """
        Create a new DR replication session with the partner node.

        Returns
        -------
        dict
            The create result for the DR replication session.
        """
        api_name = "SYNO.DR.Node.Session"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_session_delete(self) -> dict:
        """
        Delete/terminate an existing DR replication session.

        Returns
        -------
        dict
            The delete result for the DR replication session.
        """
        api_name = "SYNO.DR.Node.Session"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_session_find(self) -> dict:
        """
        Find and enumerate active DR replication sessions.

        Returns
        -------
        dict
            The active DR replication sessions.
        """
        api_name = "SYNO.DR.Node.Session"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "find",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_session_get(self) -> dict:
        """
        Get details and status of a specific DR replication session.

        Returns
        -------
        dict
            The details and status of the DR replication session.
        """
        api_name = "SYNO.DR.Node.Session"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_session_temp_create(self) -> dict:
        """
        Create a temporary DR session for testing or one-off sync.

        Returns
        -------
        dict
            The create result for the temporary DR session.
        """
        api_name = "SYNO.DR.Node.Session"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "temp_create",
            "version": 2,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_log_clear(self) -> dict:
        """
        Clear all entries from the Disaster Recovery log.

        Returns
        -------
        dict
            The clear result for the Disaster Recovery log.
        """
        api_name = "SYNO.DisasterRecovery.Log"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clear",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_log_export(self) -> dict:
        """
        Export the Disaster Recovery log to a downloadable file.

        Returns
        -------
        dict
            The exported Disaster Recovery log.
        """
        api_name = "SYNO.DisasterRecovery.Log"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "export",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_log_list(self) -> dict:
        """
        List all entries in the Disaster Recovery log.

        Returns
        -------
        dict
            The entries of the Disaster Recovery log.
        """
        api_name = "SYNO.DisasterRecovery.Log"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_check_worm_lockable(self) -> dict:
        """
        Check whether a snapshot can be WORM-locked (Write Once Read Many).

        Returns
        -------
        dict
            Whether the snapshot can be WORM-locked.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_worm_lockable",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_clear_worm_lock_notify_time(self) -> dict:
        """
        Clear the WORM lock expiration notification timer.

        Returns
        -------
        dict
            The clear result for the WORM lock expiration notification timer.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clear_worm_lock_notify_time",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_delete(self) -> dict:
        """
        Delete a retention policy entry.

        Returns
        -------
        dict
            The delete result for the retention policy entry.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_get(self) -> dict:
        """
        Get the current snapshot retention policy configuration.

        Returns
        -------
        dict
            The current snapshot retention policy configuration.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_get_timezone(self) -> dict:
        """
        Get the timezone used for retention policy scheduling.

        Returns
        -------
        dict
            The timezone used for retention policy scheduling.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_timezone",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_get_worm_lock(self) -> dict:
        """
        Get the WORM lock configuration for protected snapshots.

        Returns
        -------
        dict
            The WORM lock configuration for protected snapshots.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_worm_lock",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_info(self) -> dict:
        """
        Get general information about the retention policy settings.

        Returns
        -------
        dict
            The retention policy settings.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_notify_worm_lock_disable(self) -> dict:
        """
        Disable WORM lock expiration notifications.

        Returns
        -------
        dict
            The disable result for the WORM lock expiration notifications.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "notify_worm_lock_disable",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_set(self) -> dict:
        """
        Set or update the snapshot retention policy.

        Returns
        -------
        dict
            The save result for the snapshot retention policy.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_set_timezone(self) -> dict:
        """
        Set the timezone used for retention policy scheduling.

        Returns
        -------
        dict
            The save result for the retention policy timezone.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_timezone",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_retention_set_worm_lock(self) -> dict:
        """
        Enable/configure WORM lock protection for snapshots.

        Returns
        -------
        dict
            The save result for the WORM lock configuration.
        """
        api_name = "SYNO.DisasterRecovery.Retention"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_worm_lock",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)


class S2S(base_api.BaseApi):
    """
    Site to Site: replication jobs between two NAS.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args : Any
        Positional arguments forwarded to ``BaseApi``.
    **kwargs : dict[str, object]
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``S2S.Client`` unless the caller sets it.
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
            forced to ``S2S.Client`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'S2S.Client')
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
            Namespace, for example ``SYNO.S2S.Client.Job``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call.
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

    def client_l(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the Site to Site client entries.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ``l`` endpoint answers 103 on every API version: the call
            returns that error.
        """
        api_name = 'SYNO.S2S.Client'
        return self._pkg_call(api_name, 'l',
                              post=False, **params)

    def job_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the Site to Site replication jobs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Site to Site jobs under ``data`` (``jobs``, ``offset``,
            ``total``).
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def job_get(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        Get a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The matching Site to Site jobs under ``data['jobs']``.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def job_set(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        Update a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def job_create(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Create a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def job_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def job_start(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Start a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'start',
                              post=True, **params)

    def job_stop(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Stop a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'stop',
                              post=True, **params)

    def job_test_connection(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Test the connection of a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection test result for the Site to Site job.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'test_connection',
                              post=True, **params)

    def job_export_log(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Export the log of a Site to Site replication job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the Site to Site job log.
        """
        api_name = 'SYNO.S2S.Client.Job'
        return self._pkg_call(api_name, 'export_log',
                              post=False, **params)


class BackupVersion(base_api.BaseApi):
    """
    Hyper Backup: backup versions, locking, rotation and deletion.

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
            Namespace, for example ``SYNO.Backup.Version.History``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call.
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

    def backup_version_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the backup versions of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup versions of the task.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def backup_version_detail(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the detail of a backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The detail of the requested backup version.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'detail',
                              post=True, **params)

    def backup_version_list_folder(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the folders in a backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The folders contained in the backup version.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'list_folder',
                              post=False, **params)

    def backup_version_summary(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get a summary of the backup versions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The summary of the backup versions.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'summary',
                              post=False, **params)

    def backup_version_lock(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Lock a backup version to protect it from rotation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the backup version.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'lock',
                              post=True, **params)

    def backup_version_rotate(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Rotate the backup versions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rotation result for the backup versions.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'rotate',
                              post=True, **params)

    def backup_version_delete(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Delete a backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the backup version.
        """
        api_name = 'SYNO.Backup.Version'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def backup_version_history_get(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the history of a backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The history entries of the backup version.
        """
        api_name = 'SYNO.Backup.Version.History'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)


class BackupApp2(base_api.BaseApi):
    """
    Hyper Backup: application backups and restores.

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
            Namespace, for example ``SYNO.Backup.App2.Restore``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call.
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

    def backup_app2_backup_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the backup settings of an application.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup settings of the application.
        """
        api_name = 'SYNO.Backup.App2.Backup'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def backup_app2_backup_list(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        List the applications available for application backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The applications available for application backup, each with
            ``id``, ``name``, ``version`` and ``is_beta``.
        """
        api_name = 'SYNO.Backup.App2.Backup'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def backup_app2_restore_list(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the applications available for restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The applications available for restore.
        """
        api_name = 'SYNO.Backup.App2.Restore'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def backup_app2_restore_list_install(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List the applications to install before a restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The applications that have to be installed before a restore.
        """
        api_name = 'SYNO.Backup.App2.Restore'
        return self._pkg_call(api_name, 'list_install',
                              post=False, **params)


class BackupService(base_api.BaseApi):
    """
    Hyper Backup: service, repositories, certificates and restore.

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
            Namespace, for example ``SYNO.Backup.Repository.Certificate``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call.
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

    def backup_service_network_get(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the network backup settings of Backup Service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The network backup settings under ``data`` (``enable``,
            ``enable_custom_config``, ``enable_rsync_account``,
            ``rsync_sshd_port``).
        """
        api_name = 'SYNO.Backup.Service.NetworkBackup'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def backup_service_network_set(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Update the network backup settings of Backup Service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the network backup settings are saved.
        """
        api_name = 'SYNO.Backup.Service.NetworkBackup'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def backup_service_version_list(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the versions tracked by Backup Service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions tracked by Backup Service.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Version'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def backup_service_version_detail(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the detail of a version tracked by Backup Service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The detail of the tracked version.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Version'
        return self._pkg_call(api_name, 'detail',
                              post=False, **params)

    def backup_service_version_history_get(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Get the history of a version tracked by Backup Service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The history entries of the tracked version.
        """
        api_name = 'SYNO.Backup.Service.VersionBackup.Version.History'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def backup_repository_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the backup repository.
        """
        api_name = 'SYNO.Backup.Repository'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def backup_repository_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Update a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the backup repository.
        """
        api_name = 'SYNO.Backup.Repository'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def backup_repository_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the backup repository.
        """
        api_name = 'SYNO.Backup.Repository'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def backup_repository_find(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Find backup repositories.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup repositories found.
        """
        api_name = 'SYNO.Backup.Repository'
        return self._pkg_call(api_name, 'find',
                              post=False, **params)

    def backup_repository_mount_fireball(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Mount a Fireball backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mount result for the Fireball backup repository.
        """
        api_name = 'SYNO.Backup.Repository'
        return self._pkg_call(api_name, 'mount_fireball',
                              post=True, **params)

    def backup_repository_certificate_verify(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Verify the certificate of a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The certificate verification result for the repository.
        """
        api_name = 'SYNO.Backup.Repository.Certificate'
        return self._pkg_call(api_name, 'verify',
                              post=True, **params)

    def backup_repository_certificate_ignore(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Ignore the certificate of a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of ignoring the repository certificate.
        """
        api_name = 'SYNO.Backup.Repository.Certificate'
        return self._pkg_call(api_name, 'ignore',
                              post=True, **params)

    def backup_repository_login_port_get(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the login port of a backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The login port of the backup repository.
        """
        api_name = 'SYNO.Backup.Repository.LoginPort'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def backup_restore_status(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the status of the restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore progress under ``data`` (``restore_id``,
            ``current_stage``, ``processing_stage``, ``success_stage``,
            ``issue_stage``, ``finish``).
        """
        api_name = 'SYNO.Backup.Restore'
        return self._pkg_call(api_name, 'status',
                              post=False, **params)

    def backup_restore_restore(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Start a restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the restore.
        """
        api_name = 'SYNO.Backup.Restore'
        return self._pkg_call(api_name, 'restore',
                              post=True, **params)

    def backup_restore_cancel(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Cancel the restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stage left under ``data['current_stage']``.
        """
        api_name = 'SYNO.Backup.Restore'
        return self._pkg_call(api_name, 'cancel',
                              post=True, **params)


class BackupTaskExtras(base_api.BaseApi):
    """
    Hyper Backup: uncovered task operations, links, import and re-authentication.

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
            Namespace, for example ``SYNO.Backup.Task``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call.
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

    def backup_task_cancel_and_discard(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Cancel a backup task and discard its progress.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the backup task and its progress.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'cancel_and_discard',
                              post=True, **params)

    def backup_task_create(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Create a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def backup_task_relink(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Relink a backup task to its destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The relink result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'relink',
                              post=True, **params)

    def backup_task_import(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Import a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'import',
                              post=True, **params)

    def backup_task_reauth(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Re-authenticate a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The re-authentication result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'reauth',
                              post=True, **params)

    def backup_task_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Update a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def backup_task_mark(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Mark a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the task is marked.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'mark',
                              post=True, **params)

    def backup_task_get_support_cloud(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the cloud providers supported by a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cloud providers supported by the task under ``data``
            (``allow_all``, ``allow_list``).
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'get_support_cloud',
                              post=False, **params)

    def backup_task_correct_synorbd(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Correct the SynoRBD state of a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the SynoRBD state of the task is corrected.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'correct_synorbd',
                              post=True, **params)

    def backup_task_get_current_dsm_storage_layout(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Get the DSM storage layout seen by the backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The DSM storage layout seen by the backup task.
        """
        api_name = 'SYNO.Backup.Task'
        return self._pkg_call(api_name, 'get_current_dsm_storage_layout',
                              post=False, **params)


class BackupLunExtras(base_api.BaseApi):
    """
    Hyper Backup: LUN backups, sources and destination configuration.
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
            Namespace, for example ``SYNO.Backup.Lunbackup``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the namespace call on ``api_version``.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def blun_lun_check_dir(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Check a folder as a LUN backup destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the LUN backup destination folder.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'check_dir', 1,
                               **params)

    def blun_lun_check_lun(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Check a LUN for a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the LUN.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'check_lun', 1,
                               **params)

    def blun_lun_do_cksum(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Compute the checksum of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The checksum result of the LUN backup.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'do_cksum', 1,
                               **params)

    def blun_lun_enum_local_bkp_dest(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the local destinations of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The candidate destinations under ``data``: ``destDirectory``,
            ``total`` and ``items`` (``dest``, ``destValue``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_local_bkp_dest', 1,
                               **params)

    def blun_lun_enum_local_lun_dir(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the local LUN directories.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The local LUN directories.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_local_lun_dir', 1,
                               **params)

    def blun_lun_enum_local_share(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the local shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared folders under ``data`` (``items``, ``total``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_local_share', 1,
                               **params)

    def blun_lun_enum_lun(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the LUNs on the NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The LUNs under ``data`` with their count in ``total``.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_lun', 1,
                               **params)

    def blun_lun_enum_net_lun_dir(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the network LUN directories.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The network LUN directories.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_net_lun_dir', 1,
                               **params)

    def blun_lun_enum_remote_share(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the remote shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remote shared folders usable for a LUN backup.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_remote_share', 1,
                               **params)

    def blun_lun_enum_volume(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the volumes that can hold a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The volumes under ``data``: ``volume_count`` and ``volume_list``
            rows (``value``, ``display``, ``mount_point``, ``size_total``,
            ``size_free``, ``desc``, ``vol_desc``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'enum_volume', 1,
                               **params)

    def blun_lun_get_local_dest_dir(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the default local destination of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The destination folder under ``data`` (``defaultDirectory``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'get_local_dest_dir', 1,
                               **params)

    def blun_lun_get_remote_dest_dir(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the default remote destination of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remote destination folder under ``data``
            (``defaultDirectory``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'get_remote_dest_dir', 1,
                               **params)

    def blun_lun_get_self_host(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the host name and IPs this NAS publishes for LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The host identity under ``data`` (``selfHostName``, ``selfIPs``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'get_self_host', 1,
                               **params)

    def blun_lun_load_default_adv_schedule(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Get the default advanced schedule of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The default schedule under ``data`` as a ``task`` with a
            ``schedule`` object (``date``, ``date_type``, ``hour``,
            ``last_work_hour``, ``min``, ``monthly_week``, ``repeat``,
            ``repeat_hour``, ``repeat_min``, ``week_name``,
            ``next_trigger_time``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'load_default_adv_schedule', 1,
                               **params)

    def blun_lun_load_dest_status(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the status of a LUN backup destination.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the LUN backup destination.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'load_dest_status', 1,
                               **params)

    def blun_lun_load_lun_bkp_conf(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the configuration of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The configuration of the LUN backup.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'load_lun_bkp_conf', 1,
                               **params)

    def blun_lun_load_schedule(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the schedule of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The schedule of the LUN backup.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'load_schedule', 1,
                               **params)

    def blun_lun_load_task(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the settings of a LUN backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The settings of the LUN backup task.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'load_task', 1,
                               **params)

    def blun_lun_net_bkp_host(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the network backup hosts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The network backup hosts under ``data`` (``items``, ``total``).
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'net_bkp_host', 1,
                               **params)

    def blun_lun_remote_version_check(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check the version of the remote LUN backup host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The version reported by the remote LUN backup host.
        """
        return self._rest_call('SYNO.Backup.Lunbackup', 'remote_version_check', 1,
                               **params)

    def blun_source_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the source folders of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The source folders of the LUN backup.
        """
        return self._rest_call('SYNO.Backup.Source.Folder', 'list', 1,
                               **params)

    def blun_target_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the target configurations of a LUN backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The target configurations of the LUN backup.
        """
        return self._rest_call('SYNO.Backup.Target.Config', 'list', 1,
                               **params)

    def backup_share_restore_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the shared folders that can be restored from a backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared folders that can be restored from a backup.
        """
        return self._rest_call('SYNO.Backup.Share.Restore', 'list', 1,
                               **params)
