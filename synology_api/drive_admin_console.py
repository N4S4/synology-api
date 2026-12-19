"""
Synology Drive Admin Console API wrapper.

This module provides a Python interface for managing Synology Drive Admin Console,
including status, configuration, connections, logs, shares, and settings.
"""

from __future__ import annotations
from typing import Optional
from . import base_api


class AdminConsole(base_api.BaseApi):
    """
    Synology Drive Admin Console API implementation.

    This class provides methods to retrieve and manage Synology Drive Admin Console status,
    configuration, connections, logs, shares, and settings.
    """

    def status_info(self) -> dict[str, object] | str:
        """
        Get Synology Drive status information.

        Returns
        -------
        dict[str, object] or str
            Status information.
        """
        api_name = 'SYNO.SynologyDrive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get_status'}

        return self.request_data(api_name, api_path, req_param)

    def config_info(self) -> dict[str, object] | str:
        """
        Get Synology Drive configuration information.

        Returns
        -------
        dict[str, object] or str
            Configuration information.
        """
        api_name = 'SYNO.SynologyDrive.Config'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def connections(self) -> dict[str, object] | str:
        """
        Get summary of Synology Drive connections.

        Returns
        -------
        dict[str, object] or str
            Connections summary.
        """
        api_name = 'SYNO.SynologyDrive.Connection'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'summary'}

        return self.request_data(api_name, api_path, req_param)

    def drive_check_user(self) -> dict[str, object] | str:
        """
        Check user status in Synology Drive.

        Returns
        -------
        dict[str, object] or str
            User check result.
        """
        api_name = 'SYNO.SynologyDrive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'check_user'}

        return self.request_data(api_name, api_path, req_param)

    def active_connections(self) -> dict[str, object] | str:
        """
        Get list of active Synology Drive connections.

        Returns
        -------
        dict[str, object] or str
            List of active connections.
        """
        api_name = 'SYNO.SynologyDrive.Connection'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def active_sync_connections(self) -> dict[str, object] | str:
        """
        Get list of active Synology Drive ShareSync connections.

        Returns
        -------
        dict[str, object] or str
            List of active ShareSync connections.
        """
        api_name = 'SYNO.SynologyDriveShareSync.Connection'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def share_active_list(self) -> dict[str, object] | str:
        """
        Get list of active shares in Synology Drive.

        Returns
        -------
        dict[str, object] or str
            List of active shares.
        """
        api_name = 'SYNO.SynologyDrive.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list_active'}

        return self.request_data(api_name, api_path, req_param)

    def log(
        self,
        share_type: str = 'all',
        get_all: bool = False,
        limit: int = 1000,
        keyword: str = '',
        date_from: int = 0,
        date_to: int = 0,
        username: str = '',
        target: str = 'user'
    ) -> dict[str, object] | str:
        """
        Get Synology Drive logs.

        Parameters
        ----------
        share_type : str, optional
            Type of share to filter logs (default is 'all').
        get_all : bool, optional
            Whether to get all logs (default is False).
        limit : int, optional
            Maximum number of logs to return (default is 1000).
        keyword : str, optional
            Keyword to filter logs (default is '').
        date_from : int, optional
            Start date in epoch format (default is 0).
        date_to : int, optional
            End date in epoch format (default is 0).
        username : str, optional
            Username to filter logs (default is '').
        target : str, optional
            Target type to filter logs (default is 'user').

        Returns
        -------
        dict[str, object] or str
            Log information.
        """
        api_name = 'SYNO.SynologyDrive.Log'
        info = self.gen_list[api_name]
        api_path = info['path']

        if get_all:
            get_all = 'true'
        elif not get_all:
            get_all = 'false'
        else:
            return 'get_all must be True or False'

        req_param = {'version': info['maxVersion'], 'method': 'list', 'share_type': share_type, 'get_all': get_all,
                     'limit': limit, 'keyword': keyword, 'datefrom': date_from, 'dateto': date_to, 'username': username,
                     'target': target}

        return self.request_data(api_name, api_path, req_param)

    def c2fs_share(self) -> dict[str, object] | str:
        """
        Get list of C2FS shares.

        Returns
        -------
        dict[str, object] or str
            List of C2FS shares.
        """
        api_name = 'SYNO.C2FS.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def settings(self) -> dict[str, object] | str:
        """
        Get Synology Drive settings.

        Returns
        -------
        dict[str, object] or str
            Settings information.
        """
        api_name = 'SYNO.SynologyDrive.Settings'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def db_usage(self) -> dict[str, object] | str:
        """
        Get Synology Drive database usage.

        Returns
        -------
        dict[str, object] or str
            Database usage information.
        """
        api_name = 'SYNO.SynologyDrive.DBUsage'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def delete_status(self) -> dict[str, object] | str:
        """
        Get status of deleted nodes in Synology Drive.

        Returns
        -------
        dict[str, object] or str
            Delete status information.
        """
        api_name = 'SYNO.SynologyDrive.Node.Delete'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'status'}

        return self.request_data(api_name, api_path, req_param)

    def file_property_transfer_status(self) -> dict[str, object] | str:
        """
        Get file property transfer status for User Home migration.

        Returns
        -------
        dict[str, object] or str
            File property transfer status.
        """
        api_name = 'SYNO.SynologyDrive.Migration.UserHome'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'status'}

        return self.request_data(api_name, api_path, req_param)

    def user_sync_profile(self, user: str = '', start: int = 0, limit: str | int = 'null') -> dict[str, object] | str:
        """
        Get user sync profile(s).

        Parameters
        ----------
        user : str, optional
            Username to filter profiles (default is '').
        start : int, optional
            Start index for pagination (default is 0).
        limit : str or int, optional
            Maximum number of profiles to return (default is 'null').

        Returns
        -------
        dict[str, object] or str
            User sync profile information.
        """
        api_name = 'SYNO.SynologyDrive.Profiles'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'start': start, 'limit': limit, 'user': user}

        return self.request_data(api_name, api_path, req_param)

    # ═══════════════════════════════════════════════════════════════════════
    # Additional Drive APIs (not in original AdminConsole)
    # ═══════════════════════════════════════════════════════════════════════

    def drive_info(self) -> dict[str, object] | str:
        """
        Get Synology Drive Server information.

        Returns
        -------
        dict[str, object] or str
            Server metadata including DSM ID, versioning settings,
            display preferences, and beta feature flags.

        Examples
        --------
            >>> admin.drive_info()
        """
        api_name = 'SYNO.SynologyDrive.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def drive_dsm_info(self) -> dict[str, object] | str:
        """
        Get DSM integration information for Drive.

        Returns
        -------
        dict[str, object] or str
            DSM-level Drive settings and integration status.

        Examples
        --------
            >>> admin.drive_dsm_info()
        """
        api_name = 'SYNO.SynologyDrive.DSM'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def drive_statistics(self) -> dict[str, object] | str:
        """
        Get Synology Drive usage statistics.

        Returns
        -------
        dict[str, object] or str
            Statistics including file counts, user counts,
            and storage usage breakdowns.

        Examples
        --------
            >>> admin.drive_statistics()
        """
        api_name = 'SYNO.SynologyDrive.Statistics'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def drive_activation(self) -> dict[str, object] | str:
        """
        Get Synology Drive license activation status.

        Returns
        -------
        dict[str, object] or str
            Activation status, time, and serial number.

        Examples
        --------
            >>> admin.drive_activation()
        """
        api_name = 'SYNO.SynologyDrive.Activation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def drive_share_list(self) -> dict[str, object] | str:
        """
        List all Synology Drive shares (team folders).

        Unlike :meth:`share_active_list` which uses ``list_active``,
        this method uses the full ``list`` endpoint returning all
        shares regardless of activity status.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.
            Each item includes share name, permissions, watermark
            settings, and download restrictions.

        Examples
        --------
            >>> admin.drive_share_list()
        """
        api_name = 'SYNO.SynologyDrive.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def drive_team_folder_list(self) -> dict[str, object] | str:
        """
        List all Synology Drive team folders.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.

        Examples
        --------
            >>> admin.drive_team_folder_list()
        """
        api_name = 'SYNO.SynologyDrive.TeamFolders'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def drive_privilege_list(
        self, offset: int = 0, limit: int = 100
    ) -> dict[str, object] | str:
        """
        List Synology Drive user privileges.

        Parameters
        ----------
        offset : int, optional
            Pagination offset (default 0).
        limit : int, optional
            Maximum results per page (default 100).

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"users": [...], "total": N, "offset": N}, "success": true}``.

        Examples
        --------
            >>> admin.drive_privilege_list()
            >>> admin.drive_privilege_list(offset=100, limit=50)
        """
        api_name = 'SYNO.SynologyDrive.Privilege'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['maxVersion'],
            'method': 'list',
            'offset': offset,
            'limit': limit,
        }

        return self.request_data(api_name, api_path, req_param)

    def drive_task_list(self) -> dict[str, object] | str:
        """
        List Synology Drive background tasks.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.

        Examples
        --------
            >>> admin.drive_task_list()
        """
        api_name = 'SYNO.SynologyDrive.Tasks'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def drive_label_list(self) -> dict[str, object] | str:
        """
        List Synology Drive file labels/tags.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.

        Examples
        --------
            >>> admin.drive_label_list()
        """
        api_name = 'SYNO.SynologyDrive.Labels'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def drive_notification_list(
        self, offset: int = 0, limit: int = 50
    ) -> dict[str, object] | str:
        """
        List Synology Drive notifications.

        Parameters
        ----------
        offset : int, optional
            Pagination offset (default 0).
        limit : int, optional
            Maximum results per page (default 50).

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.

        Examples
        --------
            >>> admin.drive_notification_list()
        """
        api_name = 'SYNO.SynologyDrive.Notifications'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': info['maxVersion'],
            'method': 'list',
            'offset': offset,
            'limit': limit,
        }

        return self.request_data(api_name, api_path, req_param)

    def drive_node_locking_option(self) -> dict[str, object] | str:
        """
        Get Synology Drive file locking configuration.

        Returns
        -------
        dict[str, object] or str
            File locking settings including auto-lock, view-level
            permissions, and supported file type views.

        Examples
        --------
            >>> admin.drive_node_locking_option()
        """
        api_name = 'SYNO.SynologyDrive.NodeLockingOption'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def sharesync_config(self) -> dict[str, object] | str:
        """
        Get Synology Drive ShareSync configuration.

        Returns
        -------
        dict[str, object] or str
            ShareSync settings including conflict policy,
            rename handling, repository location, and
            synchronization mode.

        Examples
        --------
            >>> admin.sharesync_config()
        """
        api_name = 'SYNO.SynologyDriveShareSync.Config'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def index_pause(self, time_pause: int = 60) -> dict[str, object] | str:
        """
        Pause native client index for a specified duration.

        Parameters
        ----------
        time_pause : int, optional
            Pause duration in seconds (default is 60).

        Returns
        -------
        dict[str, object] or str
            The pause result for the native client index for a specified
            duration.
        """
        api_name = 'SYNO.SynologyDrive.Index'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set_native_client_index_pause',
                     'pause_duration': time_pause}

        return self.request_data(api_name, api_path, req_param)


class DriveExtras(base_api.BaseApi):
    """
    Synology Drive: the calls confirmed by the probe.

    The package namespaces use ``gen_list`` and versions different from
    ``maxVersion``: every method declares its own.
    """

    def _drive_call(self,
                    api_name: str,
                    method: str,
                    api_version: int,
                    post: bool = False,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Call a Synology Drive namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.SynologyDrive.Files``.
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
            The result of a Synology Drive namespace on a confirmed version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(
            api_name, info['path'], req_param,
            method='post' if post else None)

    def drive_appintegration_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the app integrations.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The app integrations under ``data`` (``data``, ``items``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.AppIntegration', 'list', 1,
                                **params)

    def drive_dbusage_status(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the database usage status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The database usage status under ``data`` (``finish``).
        """
        return self._drive_call('SYNO.SynologyDrive.DBUsage', 'status', 1,
                                **params)

    def drive_filerequest_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get a file request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file request.
        """
        return self._drive_call('SYNO.SynologyDrive.FileRequest', 'get', 1,
                                **params)

    def drive_filerequest_public_get(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get a public file request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The public file request.
        """
        return self._drive_call('SYNO.SynologyDrive.FileRequest.Public', 'get', 1,
                                **params)

    def drive_files_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'get', 11,
                                **params)

    def drive_files_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'list', 11,
                                **params)

    def drive_files_search(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Search the files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for files under ``data`` (``items``,
            ``search_time``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'search', 11,
                                **params)

    def drive_hybridshare_privilege_list(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List the Hybrid Share privileges.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Hybrid Share privileges under ``data`` (``enabled_count``,
            ``list``, ``offset``, ``quota``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.HybridShare.Privilege', 'list', 1,
                                **params)

    def drive_keymanagement_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the key management settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The key management settings.
        """
        return self._drive_call('SYNO.SynologyDrive.KeyManagement', 'get', 1,
                                **params)

    def drive_keymanagement_list(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the key management items.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The key management items under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.KeyManagement', 'list', 1,
                                **params)

    def drive_metrics_token_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the metrics token.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The metrics token under ``data`` (``metrics_token``).
        """
        return self._drive_call('SYNO.SynologyDrive.Metrics.Token', 'get', 1,
                                **params)

    def drive_migration_userhome_list(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        List the user home migration items.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The user home migration items under ``data`` (``items``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Migration.UserHome', 'list', 1,
                                **params)

    def drive_node_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the nodes.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The nodes under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Node', 'list', 1,
                                **params)

    def drive_nodelocking_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the node locks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The node locks under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.NodeLocking', 'list', 1,
                                **params)

    def drive_office_status(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the Office status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Office status under ``data`` (``migration``, ``start``).
        """
        return self._drive_call('SYNO.SynologyDrive.Office', 'status', 1,
                                **params)

    def drive_privilege_status(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the privilege status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The privilege status under ``data`` (``batch_mode``, ``progress``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Privilege', 'status', 1,
                                **params)

    def drive_scim_user_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get a SCIM user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SCIM user.
        """
        return self._drive_call('SYNO.SynologyDrive.SCIM.User', 'get', 1,
                                **params)

    def drive_share_priv_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the share privileges.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share privileges under ``data`` (``list``, ``offset``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Share.Priv', 'list', 1,
                                **params)

    def drive_sharing_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the sharing links.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing links.
        """
        return self._drive_call('SYNO.SynologyDrive.Sharing', 'list', 2,
                                **params)

    def drive_sharing_report_status(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the sharing report status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing report status under ``data`` (``status``).
        """
        return self._drive_call('SYNO.SynologyDrive.Sharing.Report', 'status', 1,
                                **params)

    def drive_users_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the user settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The user settings under ``data`` (``archive_codepage``,
            ``displayname_result``, ``displayname_setting``,
            ``enable_chat_notification``, ``enable_email_notification``,
            ``enable_mydrive``, ``is_admin``, ``name``, ``nickname``,
            ``preferred_color``).
        """
        return self._drive_call('SYNO.SynologyDrive.Users', 'get', 1,
                                **params)

    def drive_webhooks_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The webhook.
        """
        return self._drive_call('SYNO.SynologyDrive.Webhooks', 'get', 2,
                                **params)

    def drive_webhooks_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the webhooks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The webhooks.
        """
        return self._drive_call('SYNO.SynologyDrive.Webhooks', 'list', 2,
                                **params)

    def drive_sharesync_session_get(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the ShareSync session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ShareSync session under ``data`` (``filtered_extensions``,
            ``filtered_max_upload_size``, ``filtered_names``,
            ``filtered_paths``, ``user_defined_extensions``,
            ``user_defined_names``).
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'get', 1,
                                **params)

    def drive_root_get_directory_service_status(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Get the directory service status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The directory service status under ``data`` (``domain_names``).
        """
        return self._drive_call('SYNO.SynologyDrive', 'get_directory_service_status', 1,
                                post=False, **params)

    def drive_advancesharing_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the advanced sharing settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The advanced sharing settings.
        """
        return self._drive_call('SYNO.SynologyDrive.AdvanceSharing', 'get', 1,
                                post=False, **params)

    def drive_advancesharing_public_auth(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Authenticate on a public advanced sharing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The authentication result for the public advanced sharing.
        """
        return self._drive_call('SYNO.SynologyDrive.AdvanceSharing.Public', 'auth', 1,
                                post=True, **params)

    def drive_filerequest_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the file requests.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file requests.
        """
        return self._drive_call('SYNO.SynologyDrive.FileRequest', 'list', 1,
                                post=False, **params)

    def drive_files_access(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Access a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The access result for the file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'access', 11,
                                post=True, **params)

    def drive_files_convert_office(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Convert a file with Office.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The convert result for the file with Office.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'convert_office', 11,
                                post=True, **params)

    def drive_files_get_thumbnail(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the thumbnail of a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The thumbnail of a file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'get_thumbnail', 11,
                                post=False, **params)

    def drive_files_label(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Set the label of a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the label of a file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'label', 11,
                                post=True, **params)

    def drive_files_list_ancestor(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the ancestors of a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ancestors of a file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'list_ancestor', 11,
                                post=False, **params)

    def drive_files_list_backup_tasks(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        List the backup tasks of the files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup tasks of the files under ``data`` (``items``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'list_backup_tasks', 11,
                                post=False, **params)

    def drive_files_list_labelled(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the labelled files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The labelled files.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'list_labelled', 11,
                                post=False, **params)

    def drive_files_list_starred(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the starred files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The starred files under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'list_starred', 11,
                                post=False, **params)

    def drive_files_lock(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Lock a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'lock', 11,
                                post=True, **params)

    def drive_files_recent(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the recent files.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The recent files under ``data`` (``items``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'recent', 11,
                                post=False, **params)

    def drive_files_request_access(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Request access to a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The access request result for the file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'request_access', 11,
                                post=True, **params)

    def drive_files_request_unlock(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Request the unlock of a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unlock request result for the file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'request_unlock', 11,
                                post=True, **params)

    def drive_files_shared_with_me(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the files shared with me.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files shared with me under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'shared_with_me', 11,
                                post=False, **params)

    def drive_files_shared_with_others(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the files shared with others.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files shared with others under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'shared_with_others', 11,
                                post=False, **params)

    def drive_files_star(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Star a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The star result for the file.
        """
        return self._drive_call('SYNO.SynologyDrive.Files', 'star', 11,
                                post=True, **params)

    def drive_index_get_native_client_status(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Get the native client index status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The native client index status under ``data`` (``num_of_event``,
            ``time_to_resume``).
        """
        return self._drive_call('SYNO.SynologyDrive.Index', 'get_native_client_status', 1,
                                post=False, **params)

    def drive_info_quota(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the quota information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The quota information under ``data`` (``share_list``).
        """
        return self._drive_call('SYNO.SynologyDrive.Info', 'quota', 2,
                                post=False, **params)

    def drive_labels_check_delegated(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check whether the labels are delegated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the labels are delegated.
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'check_delegated', 3,
                                post=False, **params)

    def drive_labels_check_owner(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Check the label owner.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the label owner.
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'check_owner', 3,
                                post=False, **params)

    def drive_labels_delegate(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Delegate the labels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delegation result for the labels.
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'delegate', 3,
                                post=True, **params)

    def drive_labels_list_delegated(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the delegated labels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delegated labels under ``data`` (``delegate_group_list``,
            ``delegate_user_list``).
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'list_delegated', 3,
                                post=False, **params)

    def drive_labels_list_shared(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the shared labels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared labels under ``data`` (``items``, ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'list_shared', 3,
                                post=False, **params)

    def drive_labels_owner_transfer(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Transfer the label ownership.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ownership transfer result for the labels.
        """
        return self._drive_call('SYNO.SynologyDrive.Labels', 'owner_transfer', 3,
                                post=False, **params)

    def drive_log_export(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Export the logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the logs.
        """
        return self._drive_call('SYNO.SynologyDrive.Log', 'export', 1,
                                post=True, **params)

    def drive_photos_get_metadata(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the photo metadata.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The photo metadata.
        """
        return self._drive_call('SYNO.SynologyDrive.Photos', 'get_metadata', 3,
                                post=False, **params)

    def drive_revisions_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the revisions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revisions.
        """
        return self._drive_call('SYNO.SynologyDrive.Revisions', 'list', 2,
                                post=False, **params)

    def drive_scim_photo_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get a SCIM photo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SCIM photo.
        """
        return self._drive_call('SYNO.SynologyDrive.SCIM.Photo', 'get', 1,
                                post=False, **params)

    def drive_services_synologychat_bind(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Bind the Synology Chat service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The bind result for the Synology Chat service.
        """
        return self._drive_call('SYNO.SynologyDrive.Services.SynologyChat', 'bind', 1,
                                post=True, **params)

    def drive_services_synologychat_list(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List the Synology Chat service settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Synology Chat service settings.
        """
        return self._drive_call('SYNO.SynologyDrive.Services.SynologyChat', 'list', 1,
                                post=False, **params)

    def drive_settings_list_targets(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the settings targets.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The settings targets under ``data`` (``list``, ``offset``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDrive.Settings', 'list_targets', 3,
                                post=False, **params)

    def drive_shard_init(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Initialise the shard.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The initialize result for the shard.
        """
        return self._drive_call('SYNO.SynologyDrive.Shard', 'init', 1,
                                post=True, **params)

    def drive_share_get_migrate_index_home_config(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Get the migrate index home configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The migrate index home configuration under ``data`` (``config``,
            ``has_mount_point``, ``home_service_enabled``,
            ``migrated_to_index_home``, ``to_migrate_count``).
        """
        return self._drive_call('SYNO.SynologyDrive.Share', 'get_migrate_index_home_config', 2,
                                post=False, **params)

    def drive_sharing_get_base_url(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the sharing base URL.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing base URL under ``data`` (``base_url``).
        """
        return self._drive_call('SYNO.SynologyDrive.Sharing', 'get_base_url', 2,
                                post=False, **params)

    def drive_sharing_sync_to_device(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Sync a sharing to a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sync result for the sharing to a device.
        """
        return self._drive_call('SYNO.SynologyDrive.Sharing', 'sync_to_device', 2,
                                post=True, **params)

    def drive_sharing_report_list_target(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List the sharing report targets.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing report targets.
        """
        return self._drive_call('SYNO.SynologyDrive.Sharing.Report', 'list_target', 1,
                                post=False, **params)

    def drive_string_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the strings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The strings.
        """
        return self._drive_call('SYNO.SynologyDrive.String', 'get', 1,
                                post=False, **params)

    def drive_tasks_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task.
        """
        return self._drive_call('SYNO.SynologyDrive.Tasks', 'get', 1,
                                post=False, **params)

    def drive_teamfolders_list_members(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the team folder members.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The team folder members.
        """
        return self._drive_call('SYNO.SynologyDrive.TeamFolders', 'list_members', 1,
                                post=False, **params)

    def drive_trash_empty(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Empty the trash.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The empty result for the trash.
        """
        return self._drive_call('SYNO.SynologyDrive.Trash', 'empty', 2,
                                post=True, **params)

    def drive_trash_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the trash.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The trash.
        """
        return self._drive_call('SYNO.SynologyDrive.Trash', 'list', 2,
                                post=False, **params)

    def drive_trash_list_ancestor(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the ancestors in the trash.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ancestors in the trash.
        """
        return self._drive_call('SYNO.SynologyDrive.Trash', 'list_ancestor', 2,
                                post=False, **params)

    def drive_users_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the users.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The users.
        """
        return self._drive_call('SYNO.SynologyDrive.Users', 'list', 1,
                                post=False, **params)

    def drive_sharesync_connection_auth(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Authenticate a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The authentication result for the ShareSync connection.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'auth', 1,
                                post=True, **params)

    def drive_sharesync_connection_get(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Get a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ShareSync connection.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'get', 1,
                                post=False, **params)

    def drive_sharesync_connection_pause(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Pause a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the ShareSync connection is paused.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'pause', 1,
                                post=True, **params)

    def drive_sharesync_connection_resume(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Resume a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the ShareSync connection is resumed.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'resume', 1,
                                post=True, **params)

    def drive_sharesync_connection_test(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Test a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the ShareSync connection.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'test', 1,
                                post=True, **params)

    def drive_sharesync_connection_unlink(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Unlink a ShareSync connection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unlink result for the ShareSync connection.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Connection', 'unlink', 1,
                                post=True, **params)

    def drive_sharesync_session_list(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the ShareSync sessions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ShareSync sessions.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'list', 1,
                                post=False, **params)

    def drive_sharesync_session_list_subfolder(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        List the subfolders of a ShareSync session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The subfolders of a ShareSync session under ``data``
            (``children``).
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'list_subfolder', 1,
                                post=False, **params)

    def drive_sharesync_session_list_sync_history(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        List the ShareSync session history.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ShareSync session history under ``data`` (``history_items``,
            ``total``).
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'list_sync_history', 1,
                                post=False, **params)

    def drive_sharesync_session_list_syncfolder(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        List the sync folders of a ShareSync session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sync folders of a ShareSync session under ``data``
            (``syncfolder_list``).
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'list_syncfolder', 1,
                                post=False, **params)

    def drive_sharesync_session_refresh(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Refresh a ShareSync session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the ShareSync session is refreshed.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'refresh', 1,
                                post=True, **params)

    def drive_sharesync_session_test(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Test a ShareSync session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the ShareSync session is tested.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session', 'test', 1,
                                post=True, **params)

    def drive_node_download_status(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the node download status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The node download status.
        """
        return self._drive_call('SYNO.SynologyDrive.Node.Download', 'status', 1,
                                **params)

    def drive_node_restore_status(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the node restore status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The node restore status.
        """
        return self._drive_call('SYNO.SynologyDrive.Node.Restore', 'status', 1,
                                **params)

    def drive_sharesync_sessionset_status(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the ShareSync session set status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ShareSync session set status.
        """
        return self._drive_call('SYNO.SynologyDriveShareSync.Session.Set', 'status', 1,
                                **params)

    def drive_services_documentviewer_create(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Create the Document Viewer service entry.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Document Viewer service entry.
        """
        return self._drive_call('SYNO.SynologyDrive.Services.DocumentViewer', 'create', 1,
                                **params)

    def drive_services_videostation_create(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Create the Video Station service entry.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the Video Station service entry.
        """
        return self._drive_call('SYNO.SynologyDrive.Services.VideoStation', 'create', 1,
                                **params)
