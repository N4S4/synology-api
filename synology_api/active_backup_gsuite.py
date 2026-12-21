"""Active Backup for Google Workspace (G Suite) Implementation."""
from __future__ import annotations

from . import base_api


class ActiveBackupGSuite(base_api.BaseApi):
    """
    Active Backup for Google Workspace implementation.

    The package exposes the namespaces ``SYNO.ActiveBackupGSuite`` and
    ``SYNO.ActiveBackupGSuite.Portal``. Neither name contains ``Core``, so
    the class asks for the API list filtered by ``ActiveBackupGSuite``:
    with the default filter every method below would raise KeyError.

    Supported methods:
    - Getters:
        - List tasks
        - List task logs
        - Get a single task log
        - Get the per service logs
        - List remote and local users
        - List remote and local team drives
        - List user storage
        - Test the connection
        - Get the task setting

    - Setters:
        - Create task
        - Set the task setting
        - Update the user list

    - Actions:
        - Run backup
        - Cancel backup
        - Delete task
        - Delete user storage
        - Delete team drive storage

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``ActiveBackupGSuite`` unless the caller sets it.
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
            forced to ``ActiveBackupGSuite`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'ActiveBackupGSuite')
        super().__init__(*args, **kwargs)

    def _call(self,
              api_name: str,
              method: str,
              post: bool = True,
              **params: object,
              ) -> dict[str, object] | str:
        """
        Send a call to an Active Backup for Google Workspace endpoint.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.ActiveBackupGSuite``.
        method : str
            Method name, for example ``list_tasks``.
        post : bool, optional
            Send the request as POST. Defaults to True, which is what the
            package UI does for both reads and writes.
        **params : object
            Parameters forwarded to DSM as they are. The package
            documentation does not describe them, so they are not typed
            here: pass the same names the DSM web interface uses.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        info = self.core_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param,
                                 method='post' if post else None)

    def list_tasks(self) -> dict[str, object] | str:
        """
        List the backup tasks configured in the package.

        Returns
        -------
        dict[str, object] or str
            Tasks with their id, name, state and last run time.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_tasks')

    def get_task_setting(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the settings of a task.

        Parameters
        ----------
        **params : object
            Task selector, normally ``task_id``.

        Returns
        -------
        dict[str, object] or str
            Task settings.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_task_setting',
                          **params)

    def set_task_setting(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update the settings of a task.

        Parameters
        ----------
        **params : object
            Fields to change, normally ``task_id`` plus the modified keys.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'set_task_setting',
                          **params)

    def create_task(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a backup task.

        Parameters
        ----------
        **params : object
            Task definition: name, target services and schedule.

        Returns
        -------
        dict[str, object] or str
            API response with the new task id.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'create_task', **params)

    def delete_task(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a backup task.

        Parameters
        ----------
        **params : object
            Task selector, normally ``task_id``.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'delete_task', **params)

    def backup_task(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Start a backup run.

        Parameters
        ----------
        **params : object
            Task selector, normally ``task_id``.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'backup_task', **params)

    def cancel_task(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Cancel a running backup.

        Parameters
        ----------
        **params : object
            Task selector, normally ``task_id``.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'cancel_task', **params)

    def list_task_logs(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the log entries of the tasks.

        Parameters
        ----------
        **params : object
            Filters and pagination, for example ``offset`` and ``limit``.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_task_logs',
                          **params)

    def get_task_log(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get a single log entry with its details.

        Parameters
        ----------
        **params : object
            Log selector, normally ``log_id``.

        Returns
        -------
        dict[str, object] or str
            Log entry.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_task_log', **params)

    def get_all_log(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the aggregated log of all services.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_all_log', **params)

    def get_general_log(self,
                        offset: int = 0,
                        limit: int = 50,
                        ) -> dict[str, object] | str:
        """
        Get the general log, the one shown on the package overview.

        Parameters
        ----------
        offset : int, optional
            First entry to return. Defaults to 0.
        limit : int, optional
            How many entries to return. Defaults to 50. DSM answers with
            "Lost parameters for this API" when either one is missing.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_general_log',
                          offset=offset, limit=limit)

    def get_file_log(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the log of the Drive (file) service.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_file_log', **params)

    def get_mail_log(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the log of the Gmail (mail) service.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_mail_log', **params)

    def get_contact_log(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the log of the Contacts service.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_contact_log',
                          **params)

    def get_calendar_log(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the log of the Calendar service.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Log entries.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'get_calendar_log',
                          **params)

    def test_connection(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Test the connection with Google Workspace.

        Parameters
        ----------
        **params : object
            Credentials or service selector, as in the package wizard.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'test_connection',
                          **params)

    def test_task_settings(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Validate a task definition before saving it.

        Parameters
        ----------
        **params : object
            Task definition to validate.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'test_task_settings',
                          **params)

    def list_remote_user(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the users available in the Google Workspace tenant.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Remote users.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_remote_user',
                          **params)

    def list_local_user(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the users already known to the package.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Local users.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_local_user',
                          **params)

    def list_remote_team_drive(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the shared drives available in the tenant.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Remote shared drives.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_remote_team_drive',
                          **params)

    def list_local_team_drive(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the shared drives known to the package.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Local shared drives.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_local_team_drive',
                          **params)

    def list_local_all_service(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the services enabled for the local tenant.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Enabled services.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_local_all_service',
                          **params)

    def update_user_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Refresh the user list of a task from the tenant.

        Parameters
        ----------
        **params : object
            Task selector, normally ``task_id``.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'update_user_list',
                          **params)

    def list_user_storage(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the storage used by each user.

        Parameters
        ----------
        **params : object
            Filters and pagination.

        Returns
        -------
        dict[str, object] or str
            Storage per user.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'list_user_storage',
                          **params)

    def delete_user_storage(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Delete the backup data of a user.

        Parameters
        ----------
        **params : object
            User selector, normally ``user_id`` or the account address.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name, 'delete_user_storage',
                          **params)

    def delete_team_drive_storage(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Delete the backup data of a shared drive.

        Parameters
        ----------
        **params : object
            Drive selector, normally the shared drive id.

        Returns
        -------
        dict[str, object] or str
            API response.
        """
        api_name = 'SYNO.ActiveBackupGSuite'
        return self._call(api_name,
                          'delete_team_drive_storage', **params)
