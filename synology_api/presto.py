"""Presto Server API wrapper."""
from __future__ import annotations

from . import base_api


class PrestoServer(base_api.BaseApi):
    """
    Presto Server: service, licenses, N2N, tasks, policies and reports.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``PrestoServer`` unless the caller sets it.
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
            forced to ``PrestoServer`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'PrestoServer')
        super().__init__(*args, **kwargs)

    def _presto_call(self,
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
            Namespace, for example ``SYNO.PrestoServer.N2N.Server``.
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

    def presto_get_status(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the Presto service status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The service state, with ``status``.
        """
        api_name = 'SYNO.PrestoServer'
        return self._presto_call(api_name, 'get_status',
                                 post=False, **params)

    def presto_get_client_link(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the client download link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The client link.
        """
        api_name = 'SYNO.PrestoServer'
        return self._presto_call(api_name, 'get_client_link',
                                 post=False, **params)

    def presto_connection_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the Presto connections.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connections, with ``items`` and ``total``.
        """
        api_name = 'SYNO.PrestoServer.Connection'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_connection_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete a Presto connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.PrestoServer.Connection'
        return self._presto_call(api_name, 'delete',
                                 post=True, **params)

    def presto_license_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the Presto license status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The license status, including ``license_status`` and ``license``.
        """
        api_name = 'SYNO.PrestoServer.License'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_license_get_purchase_params(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Get the license purchase parameters.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The purchase parameters.
        """
        api_name = 'SYNO.PrestoServer.License'
        return self._presto_call(api_name, 'get_purchase_params',
                                 post=False, **params)

    def presto_license_get_trial(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the trial license information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The trial license information.
        """
        api_name = 'SYNO.PrestoServer.License'
        return self._presto_call(api_name, 'get_trial',
                                 post=False, **params)

    def presto_license_check_password(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check the license password.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The password check, with ``auth_success``.
        """
        api_name = 'SYNO.PrestoServer.License'
        return self._presto_call(api_name, 'check_password',
                                 post=True, **params)

    def presto_log_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the Presto logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The logs, with ``logs`` and ``total``.
        """
        api_name = 'SYNO.PrestoServer.Log'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_log_export(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Export the Presto logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data.
        """
        api_name = 'SYNO.PrestoServer.Log'
        return self._presto_call(api_name, 'export',
                                 post=False, **params)

    def presto_log_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Delete the Presto logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.PrestoServer.Log'
        return self._presto_call(api_name, 'delete',
                                 post=True, **params)

    def presto_n2n_server_list_servers(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the N2N servers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The N2N servers, with ``servers`` and ``total``.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'list_servers',
                                 post=False, **params)

    def presto_n2n_server_list_path(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the paths of an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The N2N server paths.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'list_path',
                                 post=False, **params)

    def presto_n2n_server_add(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Add an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'add',
                                 post=True, **params)

    def presto_n2n_server_edit(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Edit an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'edit',
                                 post=True, **params)

    def presto_n2n_server_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result, with ``event_id`` and ``peer_id``.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'delete',
                                 post=True, **params)

    def presto_n2n_server_check_add(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check the settings of a new N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'check_add',
                                 post=True, **params)

    def presto_n2n_server_check_edit(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check the settings of an existing N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'check_edit',
                                 post=True, **params)

    def presto_n2n_server_create_folder(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Create a folder on an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create folder result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'create_folder',
                                 post=True, **params)

    def presto_n2n_server_login(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Log in to an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The login result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'login',
                                 post=True, **params)

    def presto_n2n_server_logout(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Log out of an N2N server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The logout result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'logout',
                                 post=True, **params)

    def presto_n2n_server_get_result(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the result of an N2N server operation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The operation result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Server'
        return self._presto_call(api_name, 'get_result',
                                 post=False, **params)

    def presto_n2n_task_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the N2N transfer tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The N2N tasks, with ``tasks``.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_n2n_task_add(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Add an N2N transfer task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'add',
                                 post=True, **params)

    def presto_n2n_task_edit(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Edit an N2N transfer task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'edit',
                                 post=True, **params)

    def presto_n2n_task_delete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Delete an N2N transfer task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'delete',
                                 post=True, **params)

    def presto_n2n_task_run(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Run an N2N transfer task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The run result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'run',
                                 post=True, **params)

    def presto_n2n_task_cancel(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Cancel an N2N transfer task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'cancel',
                                 post=True, **params)

    def presto_n2n_task_get_member_detail(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the member details of an N2N task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The member details.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'get_member_detail',
                                 post=False, **params)

    def presto_n2n_task_get_member_detail_from_db(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Get the member details of an N2N task from the database.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The member details.
        """
        api_name = 'SYNO.PrestoServer.N2N.Task'
        return self._presto_call(api_name, 'get_member_detail_from_db',
                                 post=False, **params)

    def presto_policy_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the Presto policies.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The policies, with ``profile_list``.
        """
        api_name = 'SYNO.PrestoServer.Policy'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_policy_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Set a Presto policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.PrestoServer.Policy'
        return self._presto_call(api_name, 'set',
                                 post=True, **params)

    def presto_report_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get a Presto report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The report.
        """
        api_name = 'SYNO.PrestoServer.Report'
        return self._presto_call(api_name, 'get',
                                 post=False, **params)

    def presto_report_download(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Download a Presto report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported report data.
        """
        api_name = 'SYNO.PrestoServer.Report'
        return self._presto_call(api_name, 'download',
                                 post=False, **params)

    def presto_report_config_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the report configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The report configuration, with ``configs``.
        """
        api_name = 'SYNO.PrestoServer.Report.Config'
        return self._presto_call(api_name, 'get',
                                 post=False, **params)

    def presto_report_config_set(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Set the report configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.PrestoServer.Report.Config'
        return self._presto_call(api_name, 'set',
                                 post=True, **params)

    def presto_report_operation_list(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the report operations.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The report operations, with ``reports`` and ``total``.
        """
        api_name = 'SYNO.PrestoServer.Report.Operation'
        return self._presto_call(api_name, 'list',
                                 post=False, **params)

    def presto_report_operation_generate(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Generate a report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The generate result.
        """
        api_name = 'SYNO.PrestoServer.Report.Operation'
        return self._presto_call(api_name, 'generate',
                                 post=True, **params)

    def presto_report_operation_delete(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Delete a report operation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.PrestoServer.Report.Operation'
        return self._presto_call(api_name, 'delete',
                                 post=True, **params)

    def presto_setting_bandwidth_get(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the bandwidth settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The bandwidth settings, including ``download`` and ``upload``.
        """
        api_name = 'SYNO.PrestoServer.Setting.Bandwidth'
        return self._presto_call(api_name, 'get',
                                 post=False, **params)

    def presto_setting_bandwidth_set(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Set the bandwidth settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.PrestoServer.Setting.Bandwidth'
        return self._presto_call(api_name, 'set',
                                 post=True, **params)

    def presto_statistic_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the Presto transfer statistics.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The statistics, with ``transferred_file`` and ``transferred_size``.
        """
        api_name = 'SYNO.PrestoServer.Statistic'
        return self._presto_call(api_name, 'get',
                                 post=False, **params)
