"""
Synology Download Station API wrapper.

This module provides a Python interface for managing downloads, tasks, RSS feeds, and BT searches
on Synology NAS devices using the Download Station application.
"""

from __future__ import annotations

import json
from typing import Optional, Any

from . import base_api
from .utils import get_data_for_request_from_file


class DownloadStation(base_api.BaseApi):
    """
    Core Download Station API implementation for Synology NAS.

    This class provides methods to manage downloads, tasks, RSS feeds, and BT searches.

    Supported methods:
        - Getters:
            - Get Download Station info.
            - Get Download Station config.
            - Get Download Station statistics.
            - Get RSS site info list.
            - Get schedule info.
            - Get info for specific tasks.
            - List download tasks.
            - Get RSS feed list.
            - Get RSS feed filter list.
            - Get BT search results.
            - Get BT search categories.
            - Get BT search modules.
        - Setters:
            - Set Download Station server config.
            - Set schedule config.
            - Create a new download task.
            - Edit a download task.
            - Delete a download task.
            - Add RSS feed filter.
            - Set RSS feed filter.
            - Delete RSS feed filter.
        - Actions:
            - Download task source.
            - Clear all finished BT download tasks.
            - Delete all BT download tasks.
            - Pause a download task.
            - Resume a download task.
            - Pause all BT download tasks.
            - Resume all BT download tasks.
            - Refresh RSS site.
            - Start a BT search.
            - Clean BT search tasks.

    Parameters
    ----------
    ip_address : str
        IP address or hostname of the Synology NAS.
    port : str
        Port number to connect to.
    username : str
        Username for authentication.
    password : str
        Password for authentication.
    secure : bool, optional
        Use HTTPS if True, HTTP if False (default is False).
    cert_verify : bool, optional
        Verify SSL certificates (default is False).
    dsm_version : int, optional
        DSM version (default is 7).
    debug : bool, optional
        Enable debug output (default is True).
    otp_code : Optional[str], optional
        One-time password for 2FA (default is None).
    device_id : Optional[str], optional
        Device ID (default is None).
    device_name : Optional[str], optional
        Device name (default is None).
    interactive_output : bool, optional
        Enable interactive output (default is True).
    download_st_version : int, optional
        Download Station API version (default is None).
    quickconnect_id : str, optional
        QuickConnect ID for relay-based access. Defaults to None.
    """

    def __init__(self,
                 ip_address: Optional[str] = None,
                 port: Optional[str] = None,
                 username: Optional[str] = None,
                 password: Optional[str] = None,
                 secure: bool = False,
                 cert_verify: bool = False,
                 dsm_version: int = 7,
                 debug: bool = True,
                 otp_code: Optional[str] = None,
                 device_id: Optional[str] = None,
                 device_name: Optional[str] = None,
                 interactive_output: bool = True,
                 download_st_version: int = None,
                 quickconnect_id: Optional[str] = None
                 ) -> None:
        """
        Initialize the DownloadStation API wrapper.

        Parameters
        ----------
        ip_address : str
            IP address or hostname of the Synology NAS.
        port : str
            Port number to connect to.
        username : str
            Username for authentication.
        password : str
            Password for authentication.
        secure : bool, optional
            Use HTTPS if True, HTTP if False (default is False).
        cert_verify : bool, optional
            Verify SSL certificates (default is False).
        dsm_version : int, optional
            DSM version (default is 7).
        debug : bool, optional
            Enable debug output (default is True).
        otp_code : Optional[str], optional
            One-time password for 2FA (default is None).
        device_id : Optional[str], optional
            Device ID (default is None).
        device_name : Optional[str], optional
            Device name (default is None).
        interactive_output : bool, optional
            Enable interactive output (default is True).
        download_st_version : int, optional
            Download Station API version (default is None).
        quickconnect_id : str, optional
            QuickConnect ID for relay-based access. When provided, `ip_address`
            and `port` are not required.
        """

        super(DownloadStation, self).__init__(ip_address, port, username, password, secure, cert_verify,
                                              dsm_version, debug, otp_code, device_id, device_name, 'DownloadStation',
                                              quickconnect_id=quickconnect_id)

        self._bt_search_id: str = ''
        self._bt_search_id_list: list[str] = []
        self.session.get_api_list('DownloadStation')

        self.download_list: Any = self.session.app_api_list

        self.interactive_output: bool = interactive_output

        if download_st_version == 2:
            self.download_st_version = '2'
        else:
            self.download_st_version = ''
            self._v2_checked: bool = False
            self._v2_available: bool = False

    def get_info(self) -> dict[str, object] | str:
        """
        Get Download Station info.

        Returns
        -------
        dict[str, object] or str
            Download Station info.
        """
        api_name = 'SYNO.DownloadStation.Info'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'getinfo'}

        return self.request_data(api_name, api_path, req_param)

    def get_config(self) -> dict[str, object] | str:
        """
        Get Download Station config.

        Returns
        -------
        dict[str, object] or str
            Download Station config.
        """
        api_name = 'SYNO.DownloadStation.Info'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'getconfig'}

        return self.request_data(api_name, api_path, req_param)

    def set_server_config(self,
                          bt_max_download: Optional[int] = None,
                          bt_max_upload: Optional[int] = None,
                          emule_max_download: Optional[int] = None,
                          emule_max_upload: Optional[int] = None,
                          nzb_max_download: Optional[int] = None,
                          http_max_download: Optional[int] = None,
                          ftp_max_download: Optional[int] = None,
                          emule_enabled: Optional[bool] = None,
                          unzip_service_enabled: Optional[bool] = None,
                          default_destination: Optional[str] = None,
                          emule_default_destination: Optional[str] = None
                          ) -> dict[str, object] | str:
        """
        Set Download Station server configuration.

        Parameters
        ----------
        bt_max_download : Optional[int], optional
            Maximum BT download speed.
        bt_max_upload : Optional[int], optional
            Maximum BT upload speed.
        emule_max_download : Optional[int], optional
            Maximum eMule download speed.
        emule_max_upload : Optional[int], optional
            Maximum eMule upload speed.
        nzb_max_download : Optional[int], optional
            Maximum NZB download speed.
        http_max_download : Optional[int], optional
            Maximum HTTP download speed.
        ftp_max_download : Optional[int], optional
            Maximum FTP download speed.
        emule_enabled : Optional[bool], optional
            Enable eMule.
        unzip_service_enabled : Optional[bool], optional
            Enable unzip service.
        default_destination : Optional[str], optional
            Default download destination.
        emule_default_destination : Optional[str], optional
            Default eMule download destination.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Download Station server configuration is
            saved.
        """
        api_name = 'SYNO.DownloadStation.Info'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'setserverconfig'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def schedule_info(self) -> dict[str, object] | str:
        """
        Get Download Station schedule configuration.

        Returns
        -------
        dict[str, object] or str
            Schedule configuration.
        """
        api_name = 'SYNO.DownloadStation.Schedule'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'getconfig'}

        return self.request_data(api_name, api_path, req_param)

    def schedule_set_config(self, enabled: bool = False, emule_enabled: bool = False) -> dict[str, object] | str:
        """
        Set Download Station schedule configuration.

        Parameters
        ----------
        enabled : bool, optional
            Enable schedule (default is False).
        emule_enabled : bool, optional
            Enable eMule schedule (default is False).

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Download Station schedule configuration
            is saved.
        """
        api_name = 'SYNO.DownloadStation.Schedule'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'setconfig', 'enabled': str(enabled).lower(),
                     'emule_enabled': str(emule_enabled).lower()}

        if type(enabled) is not bool or type(emule_enabled) is not bool:
            return 'Please set enabled to True or False'

        return self.request_data(api_name, api_path, req_param)

    def tasks_list(self,
                   additional_param: Optional[str | list[str]] = None,
                   offset: int = 0,
                   limit: int = -1
                   ) -> dict[str, object] | str:
        """
        List download tasks.

        Parameters
        ----------
        additional_param : Optional[str or list[str]], optional
            Additional fields to retrieve.
        offset : int, optional
            Offset for pagination (default is 0).
        limit : int, optional
            Maximum number of tasks to retrieve (default is -1).

        Returns
        -------
        dict[str, object] or str
            List of download tasks.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'additional': additional_param, 'limit': limit,
                     'offset': offset}

        if additional_param is None:
            additional_param = ['detail', 'transfer',
                                'file', 'tracker', 'peer']

        req_param['additional'] = ",".join(
            additional_param if isinstance(additional_param, list)
            else [additional_param])

        return self.request_data(api_name, api_path, req_param)

    def tasks_info(self, task_id, additional_param: Optional[str | list[str]] = None) -> dict[str, object] | str:
        """
        Get information for specific download tasks.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).
        additional_param : Optional[str or list[str]], optional
            Additional fields to retrieve.

        Returns
        -------
        dict[str, object] or str
            Task information.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        method = 'getinfo' if self.download_st_version == '' else 'get'
        req_param = {'version': info['maxVersion'], 'method': method,
                     'id': task_id, 'additional': additional_param}

        if additional_param is None:
            additional_param = ['detail', 'transfer',
                                'file', 'tracker', 'peer']
        elif isinstance(additional_param, str):
            additional_param = [additional_param]
        elif isinstance(additional_param, list):
            if not all(isinstance(a, str) for a in additional_param):
                return "additional_param must be a string or a list of strings."
        else:
            return "additional_param must be a string or a list of strings."

        req_param['additional'] = ",".join(additional_param)
        req_param['id'] = ",".join(
            task_id if isinstance(task_id, list) else [task_id])

        return self.request_data(api_name, api_path, req_param)

    def tasks_source(self, task_id) -> bytes:
        """
        Download task source.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).

        Returns
        -------
        bytes
            Task source content.
        """
        # DownloadStation2 is required here
        api_name = 'SYNO.DownloadStation2.Task.Source'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'download', 'id': task_id}

        return self.request_data(api_name, api_path, req_param, response_json=False).content

    def get_task_list(self, list_id: str) -> dict[str, any]:
        """
        Get info from a task list containing the files to be downloaded.

        This is to be used after creating a task, and before starting the download.

        Parameters
        ----------
        list_id : str
            List ID returned by create_task.

        Returns
        -------
        dict[str, any]
            A dictionary containing a task list information.

        Examples
        --------
        ```json
        {
            "data" : {
                "files" : [
                    {
                        "index" : 0,
                        "name" : "Pulp.Fiction.1994.2160p.4K.BluRay.x265.10bit.AAC5.1-[YTS.MX].mkv",
                        "size" : 2391069024
                    },
                    {
                        "index" : 1,
                        "name" : "YTSProxies.com.txt",
                        "size" : 604
                    },
                    {
                        "index" : 2,
                        "name" : "www.YTS.MX.jpg",
                        "size" : 53226
                    }
                ],
                "size" : 7835426779,
                "title" : "Pulp Fiction (1994) [2160p] [4K] [BluRay] [5.1] [YTS.MX]",
                "type" : "bt"
            },
        }
        ```
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task.List'
        info = self.download_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'get', 'list_id': list_id}

        return self.request_data(api_name, api_path, req_param)

    def create_task(self,
                    url: Optional[str] = None,
                    file_path: Optional[str] = None,
                    destination: str = "",
                    ) -> dict[str, object] | str:
        """
        Create a new download task.

        You can choose between a url or a file path (.torrent).

        The underlying API call depends on ``download_st_version``:

        - **V1** (default, ``download_st_version`` is ``None`` or ``''``):
          Uses the ``SYNO.DownloadStation.Task`` endpoint with the ``uri`` parameter.
        - **V2** (``download_st_version=2``):
          Uses the ``SYNO.DownloadStation2.Task`` endpoint with ``type=url``
          and ``url=[...]`` parameters. Note: the V2 API is reserved by Synology
          for internal use and may return ``Preserve for other purpose`` on most
          DSM installations.

        Parameters
        ----------
        url : str, optional
            Download URL. Use either `url` or `file_path`.
        file_path : str, optional
            Path to a file (e.g. a .torrent) to download.
        destination : str, optional
            Download destination folder (default is ""). If DownloadStation has
            no default destination configured, the API will return an error
            asking for one.

        Returns
        -------
        dict[str, object] or str
            The create result for the download task.
        """
        # Validate only a url or a file path.
        if bool(url) == bool(file_path):
            raise ValueError("You can't specify both 'url' and 'file_path'")

        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']

        if file_path:
            fields = {
                "api": api_name,
                "method": "create",
                "version": str(info["maxVersion"]),
                "type": '"file"',
                "file": '["torrent"]',
                "destination": f'"{destination}"',
                "create_list": "true"
            }
            data = get_data_for_request_from_file(
                file_path=file_path, fields=fields, called_from='DownloadStation')

            return self.request_data(api_name, api_path, method='post', data=data, req_param={})

        # V1 API (SYNO.DownloadStation.Task) uses 'uri' parameter.
        # V2 API (SYNO.DownloadStation2.Task) uses 'type=url' + 'url=[...]' parameters.
        #
        # V2 with POST avoids HTTP 414 (URI Too Large) for long URLs
        # like magnet links with many trackers. The V2 API is reserved by
        # Synology and may return 'Preserve for other purpose' on some DSM
        # versions - in that case we fall back to V1 GET.
        # See: https://github.com/N4S4/synology-api/issues/431
        if self.download_st_version == '2':
            req_param = {'version': info['maxVersion'], 'method': 'create', 'type': 'url',
                         'create_list': 'true', 'destination': destination, 'url': f'["{url}"]'}
            return self.request_data(api_name, api_path, req_param, method='post')

        # Auto-detect V2 support (only when download_st_version is not explicitly set)
        if not self._v2_checked:
            self._v2_checked = True
            try:
                v2_api_name = 'SYNO.DownloadStation2.Task'
                v2_info = self.download_list.get(v2_api_name)
                if v2_info is not None:
                    v2_req = {'version': v2_info['maxVersion'], 'method': 'create',
                              'type': 'url', 'create_list': 'true',
                              'destination': destination, 'url': f'["{url}"]'}
                    result = self.request_data(v2_api_name, v2_info['path'],
                                               v2_req, method='post')
                    if isinstance(result, dict) and result.get('success'):
                        self._v2_available = True
                        return result
            except Exception:
                pass  # V2 blocked - fall through to V1

        if self._v2_available:
            v2_api_name = 'SYNO.DownloadStation2.Task'
            v2_info = self.download_list[v2_api_name]
            req_param = {'version': v2_info['maxVersion'], 'method': 'create', 'type': 'url',
                         'create_list': 'true', 'destination': destination, 'url': f'["{url}"]'}
            return self.request_data(v2_api_name, v2_info['path'], req_param, method='post')

        # V1 fallback
        req_param = {'version': info['maxVersion'],
                     'method': 'create', 'uri': url}
        if destination:
            req_param['destination'] = destination
        return self.request_data(api_name, api_path, req_param)

    def delete_task(self, task_id: str, force: bool = False) -> dict[str, object] | str:
        """
        Delete a download task.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).
        force : bool, optional
            Force delete (default is False).

        Returns
        -------
        dict[str, object] or str
            The delete result for the download task.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'delete', 'id': task_id,
                 'force_complete': str(force).lower()}

        if type(task_id) is list:
            param['id'] = ",".join(task_id)

        return self.request_data(api_name, api_path, param)

    def clear_finished_tasks(self) -> dict[str, object] | str:
        """
        Clear all finished BT download tasks.

        This deletes BT tasks that have completed
        (status 5 = ``'finished'``).

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the finished BT download tasks are cleared.

        Notes
        -----
        The ``type_inverse=true`` parameter ensures only BT tasks are
        deleted (emule type tasks are excluded).
        """
        api_name = 'SYNO.DownloadStation2.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': '2', 'method': 'delete_condition',
                 'type': json.dumps(['emule']),
                 'type_inverse': 'true',
                 'status': json.dumps([5])}

        return self.request_data(api_name, api_path, param)

    def delete_all_tasks(self) -> dict[str, object] | str:
        """
        Delete all BT download tasks regardless of status.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when all BT download tasks are deleted.

        Warnings
        --------
        This will delete **all** BT tasks including those currently
        downloading. Use with caution.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': '2', 'method': 'delete_condition',
                 'type': json.dumps(['emule']),
                 'type_inverse': 'true'}

        return self.request_data(api_name, api_path, param)

    def pause_all_tasks(self) -> dict[str, object] | str:
        """
        Pause all BT download tasks.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when all BT download tasks are paused.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': '2', 'method': 'pause_condition',
                 'type': json.dumps(['emule']),
                 'type_inverse': 'true'}

        return self.request_data(api_name, api_path, param)

    def resume_all_tasks(self) -> dict[str, object] | str:
        """
        Resume all paused BT download tasks.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when all paused BT download tasks are resumed.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': '2', 'method': 'resume_condition',
                 'type': json.dumps(['emule']),
                 'type_inverse': 'true'}

        return self.request_data(api_name, api_path, param)

    def pause_task(self, task_id: str) -> dict[str, object] | str:
        """
        Pause a download task.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).

        Returns
        -------
        dict[str, object] or str
            The pause result for the download task.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'pause', 'id': task_id}

        if type(task_id) is list:
            param['id'] = ",".join(task_id)

        return self.request_data(api_name, api_path, param)

    def resume_task(self, task_id: str) -> dict[str, object] | str:
        """
        Resume a download task.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).

        Returns
        -------
        dict[str, object] or str
            The resume result for the download task.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'resume', 'id': task_id}

        if type(task_id) is list:
            param['id'] = ",".join(task_id)

        return self.request_data(api_name, api_path, param)

    def edit_task(self, task_id: str, destination: str = 'sharedfolder') -> dict[str, object] | str:
        """
        Edit a download task.

        Parameters
        ----------
        task_id : str or list[str]
            Task ID(s).
        destination : str, optional
            New download destination (default is 'sharedfolder').

        Returns
        -------
        dict[str, object] or str
            The update result for the download task.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.Task'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'edit',
                 'id': task_id, 'destination': destination}

        if type(task_id) is list:
            param['id'] = ",".join(task_id)

        return self.request_data(api_name, api_path, param)

    def download_task_list(
        self,
        list_id: str,
        file_indexes: list[int],
        destination: str,
        create_subfolder: bool = True
    ) -> dict[str, object] | str:
        """
        Download files from a task list.

        Parameters
        ----------
        list_id : str
            Task list ID.
        file_indexes : list[int]
            List of file indexes to download.
            For example, if `get_task_list()` returns `files: [{index: 0, name: "file1.txt"}, {index: 1, name: "file2.txt"}]`, then `file_indexes = [1]` will download only file2.txt.
        destination : str
            Download destination, e.g. 'sharedfolder/subfolder'
        create_subfolder : bool, optional
            Create subfolder. Defaults to `True`

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the task_id for the started download task.

        Examples
        --------
        ```json
        {
            'data': {
                'task_id': 'username/SYNODLTaskListDownload1759340338C7C39ABA'
            }
        }
        ```
        """
        api_name = 'SYNO.DownloadStation' + \
            self.download_st_version + '.Task.List.Polling'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {
            'version': info['maxVersion'],
            'method': 'download',
            'list_id': list_id,
            'file_indexes': ",".join(map(str, file_indexes)),
            'destination': destination,
            'create_subfolder': create_subfolder
        }

        return self.request_data(api_name, api_path, param)

    def get_statistic_info(self) -> dict[str, object] | str:
        """
        Get Download Station statistics.

        Returns
        -------
        dict[str, object] or str
            Statistics information.
        """
        api_name = 'SYNO.DownloadStation.Statistic'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'getinfo'}

        return self.request_data(api_name, api_path, param)

    def get_rss_info_list(self, offset: Optional[int] = None, limit: Optional[int] = None) -> dict[str, object] | str:
        """
        Get RSS site info list.

        Parameters
        ----------
        offset : Optional[int], optional
            Offset for pagination.
        limit : Optional[int], optional
            Maximum number of RSS sites to retrieve.

        Returns
        -------
        dict[str, object] or str
            RSS site info list.
        """
        api_name = 'SYNO.DownloadStation.RSS.Site'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'list'}

        if offset is not None:
            param['offset'] = offset
        if limit is not None:
            param['limit'] = limit

        return self.request_data(api_name, api_path, param)

    def refresh_rss_site(self, rss_id: Optional[str] = None) -> dict[str, object] | str:
        """
        Refresh an RSS site.

        Parameters
        ----------
        rss_id : Optional[str], optional
            RSS site ID.

        Returns
        -------
        dict[str, object] or str
            The refresh result for the RSS site.
        """
        api_name = 'SYNO.DownloadStation.RSS.Site'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'refresh', 'id': rss_id}

        if rss_id is None:
            return 'Enter a valid ID check if you have any with get_rss_info_list()'
        elif type(rss_id) is list:
            rss_id = ','.join(rss_id)
            param['id'] = rss_id

        return self.request_data(api_name, api_path, param)

    def rss_feed_list(self,
                      rss_id: Optional[str] = None,
                      offset: Optional[int] = None,
                      limit: Optional[int] = None
                      ) -> dict[str, object] | str:
        """
        Get RSS feed list.

        Parameters
        ----------
        rss_id : Optional[str], optional
            RSS site ID.
        offset : Optional[int], optional
            Offset for pagination.
        limit : Optional[int], optional
            Maximum number of RSS feeds to retrieve.

        Returns
        -------
        dict[str, object] or str
            RSS feed list.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.RSS.Feed'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'list', 'id': rss_id}

        if rss_id is None:
            return 'Enter a valid ID check if you have any with get_rss_info_list()'
        elif type(rss_id) is list:
            rss_id = ','.join(rss_id)
            param['id'] = rss_id

        if offset is not None:
            param['offset'] = offset
        if limit is not None:
            param['limit'] = limit

        return self.request_data(api_name, api_path, param)

    def rss_feed_filter_list(self,
                             feed_id: Optional[int] = None,
                             offset: Optional[int] = None,
                             limit: Optional[int] = None
                             ) -> dict[str, object] | str:
        """
        Get RSS feed filter list.

        Parameters
        ----------
        feed_id : int, optional
            RSS feed ID.
        offset : int, optional
            Offset for pagination.
        limit : int, optional
            Maximum number of filters to retrieve.

        Returns
        -------
        dict[str, object] or str
            RSS feed filter list.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.RSS.Filter'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'list', 'feed_id': feed_id}

        if feed_id is None:
            return 'Enter a valid ID check if you have any with get_rss_info_list()'

        if offset is not None:
            param['offset'] = offset
        if limit is not None:
            param['limit'] = limit

        return self.request_data(api_name, api_path, param)

    def rss_feed_filter_add(self,
                            feed_id: int = None,
                            filter_name: str = None,
                            match: str = None,
                            not_match: str = None,
                            destination: str = None,
                            is_regex: bool = False
                            ) -> dict[str, object] | str:
        """
        Add RSS feed filter.

        Parameters
        ----------
        feed_id : int
            RSS feed ID.
        filter_name : str
            Filter name.
        match : str
            Match pattern.
        not_match : str
            Not match pattern.
        destination : str
            Download destination.
        is_regex : bool, optional
            Use regex for matching (default is False).

        Returns
        -------
        dict[str, object] or str
            The add result for the RSS feed filter.
        """

        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.RSS.Filter'
        info = self.download_list[api_name]
        api_path = info['path']

        param = {'version': info['maxVersion'], 'method': 'add', 'feed_id': feed_id,
                 'name': f'"{filter_name}"', 'match': f'"{match}"', 'not_match': f'"{not_match}"',
                 'destination': f'"{destination}"', 'is_regex': str(is_regex).lower()}

        if type(is_regex) is not bool:
            return 'Please set is_regex to True or False'

        if feed_id is None:
            return 'Enter a valid ID check if you have any with get_rss_info_list()'

        return self.request_data(api_name, api_path, param)

    def rss_feed_filter_set(self,
                            filter_id: int = None,
                            filter_name: str = None,
                            match: str = None,
                            not_match: str = None,
                            destination: str = None,
                            is_regex: bool = False
                            ) -> dict[str, object] | str:
        """
        Set RSS feed filter.

        Parameters
        ----------
        filter_id : int
            Filter ID.
        filter_name : str
            Filter name.
        match : str
            Match pattern.
        not_match : str
            Not match pattern.
        destination : str
            Download destination.
        is_regex : bool, optional
            Use regex for matching (default is False).

        Returns
        -------
        dict[str, object] or str
            The update result for the RSS feed filter.
        """

        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.RSS.Filter'
        info = self.download_list[api_name]
        api_path = info['path']

        param = {'version': info['maxVersion'], 'method': 'set', 'feed_id': 'null', 'id': filter_id,
                 'name': f'"{filter_name}"', 'match': f'"{match}"', 'not_match': f'"{not_match}"',
                 'destination': f'"{destination}"', 'is_regex': str(is_regex).lower()}

        if type(is_regex) is not bool:
            return 'Please set is_regex to True or False'

        if filter_id is None:
            return 'Enter a valid ID check if you have any with rss_feed_filter_list()'

        return self.request_data(api_name, api_path, param)

    def rss_feed_filter_delete(self,
                               filter_id: int = None,
                               ) -> dict[str, object] | str:
        """
        Delete RSS feed filter.

        Parameters
        ----------
        filter_id : int
            Filter ID.

        Returns
        -------
        dict[str, object] or str
            The delete result for the RSS feed filter.
        """

        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.RSS.Filter'
        info = self.download_list[api_name]
        api_path = info['path']

        param = {'version': info['maxVersion'],
                 'method': 'delete', 'id': filter_id}

        if filter_id is None:
            return 'Enter a valid ID check if you have any with rss_feed_filter_list()'

        return self.request_data(api_name, api_path, param)

    def start_bt_search(self, keyword: Optional[str] = None, module: str = 'all') -> dict[str, object] | str:
        """
        Start a BT search.

        Parameters
        ----------
        keyword : Optional[str], optional
            Search keyword.
        module : str, optional
            BT search module (default is 'all').

        Returns
        -------
        dict[str, object] or str
            BT search task information or message.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.BTSearch'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'start'}

        if keyword is None:
            return 'Did you enter a keyword to search?'
        else:
            param['keyword'] = keyword

        param['module'] = module

        self._bt_search_id = self.request_data(
            api_name, api_path, param)['data']['taskid']

        self._bt_search_id_list.append(self._bt_search_id)

        message = ('You can now check the status of request with '
                   'get_bt_search_results(), your id is: '
                   + self._bt_search_id)
        if self.interactive_output:
            output = message
        else:
            output = {"message": message, "taskid": self._bt_search_id}

        return output

    def get_bt_search_results(self,
                              taskid: Optional[str] = None,
                              offset: Optional[int] = None,
                              limit: Optional[int] = None,
                              sort_by: Optional[str] = None,
                              sort_direction: Optional[str] = None,
                              filter_category: Optional[str] = None,
                              filter_title: Optional[str] = None
                              ) -> dict[str, object] | str:
        """
        Get BT search results.

        Parameters
        ----------
        taskid : Optional[str], optional
            BT search task ID.
        offset : Optional[int], optional
            Offset for pagination.
        limit : Optional[int], optional
            Maximum number of results to retrieve.
        sort_by : Optional[str], optional
            Field to sort by.
        sort_direction : Optional[str], optional
            Sort direction.
        filter_category : Optional[str], optional
            Filter by category.
        filter_title : Optional[str], optional
            Filter by title.

        Returns
        -------
        dict[str, object] or str
            BT search results.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.BTSearch'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'list', 'taskid': taskid}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'param', 'taskid']:
                if val is not None:
                    param[str(key)] = val

        if taskid is None:
            return 'Enter a valid taskid, you can choose one of ' + str(self._bt_search_id_list)
        elif type(taskid) is list:
            param['taskid'] = ','.join(taskid)

        return self.request_data(api_name, api_path, param)

    def get_bt_search_category(self) -> dict[str, object] | str:
        """
        Get BT search categories.

        Returns
        -------
        dict[str, object] or str
            BT search categories.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.BTSearch'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, param)

    def clean_bt_search(self, taskid: Optional[str | list[str]] = None) -> dict[str, object] | str:
        """
        Clean BT search tasks.

        Parameters
        ----------
        taskid : Optional[str or list[str]], optional
            BT search task ID(s).

        Returns
        -------
        dict[str, object] or str
            The clean result for the BT search tasks.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.BTSearch'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'],
                 'method': 'clean', 'taskid': taskid}

        if taskid is None:
            return 'Enter a valid taskid, you can choose one of ' + str(self._bt_search_id_list)
        elif type(taskid) is list:
            param['taskid'] = ','.join(taskid)
            for item in taskid:
                self._bt_search_id_list.remove(item)
        else:
            self._bt_search_id_list.remove(taskid)

        return self.request_data(api_name, api_path, param)

    def get_bt_module(self) -> dict[str, object] | str:
        """
        Get BT search modules.

        Returns
        -------
        dict[str, object] or str
            BT search modules.
        """
        api_name = 'SYNO.DownloadStation' + self.download_st_version + '.BTSearch'
        info = self.download_list[api_name]
        api_path = info['path']
        param = {'version': info['maxVersion'], 'method': 'getModule'}

        return self.request_data(api_name, api_path, param)

    # ------------------------------------------------------------------
    # SYNO.DownloadStation2.Settings and the parts of
    # SYNO.DownloadStation2.Task not covered above (task get/edit and the
    # condition methods, BT, Complete, List, Polling, NZB, Statistic, eMule).
    # create/delete/pause/resume/list/source already exist above and are not
    # repeated.
    # ------------------------------------------------------------------

    def _ds2_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a Download Station 2 namespace, walking versions down on 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.DownloadStation2.Settings.BT``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the Download Station 2 namespace call after walking
            the versions down.
        """
        info = self.download_list[api_name]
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

    def settings_auto_extraction_get(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the auto extraction settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The automatic extraction settings under ``data`` (``enable_unzip``,
            ``enable_unzip_service``, ``create_subfolder``, ``delete_archive``,
            ``unzip_location``, ``unzip_to_path``, ``unzip_overwrite``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.AutoExtraction'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_auto_extraction_set(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Update the auto extraction settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the automatic extraction settings.
        """
        api_name = 'SYNO.DownloadStation2.Settings.AutoExtraction'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_bt_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the BitTorrent settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent settings under ``data`` (``dht_port``,
            ``enable_dht``, ``enable_port_forwarding``, ``enable_preview``,
            ``enable_seeding_auto_remove``, ``encrypt``, ``max_download_rate``,
            ``max_upload_rate``, ``max_peer``, ``seeding_interval``,
            ``seeding_ratio``, ``tcp_port``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.BT'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_bt_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Update the BitTorrent settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the BitTorrent settings are saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BT'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_bts_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the BitTorrent search engines.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent search engine plugins under ``data['plugins']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def settings_bts_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The settings of the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_bts_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update the settings of a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_bts_verify(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Verify a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The verification result for the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'verify',
                              post=True, **params)

    def settings_bts_create(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Create a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'create',
                              post=True, **params)

    def settings_bts_delete(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Delete a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def settings_bts_update_check(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check for search engine updates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update check result for the search engines.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'update_check',
                              post=False, **params)

    def settings_bts_update(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Update a BitTorrent search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the BitTorrent search engine.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'update',
                              post=True, **params)

    def settings_bts_toggle_plugins(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Enable or disable the search engine plugins.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The toggle result for the search engine plugins.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'toggle_plugins',
                              post=True, **params)

    def settings_bts_test_connection(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Test the connection to a search engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search engine plugins after the connection test under
            ``data['plugins']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.BTSearch'
        return self._ds2_call(api_name, 'test_connection',
                              post=True, **params)

    def settings_emule_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the eMule settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule settings under ``data['enable_emule']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Emule'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_emule_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Update the eMule settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the eMule settings.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Emule'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_emule_location_get(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the eMule download location.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule download location under ``data['default_destination']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Emule.Location'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_emule_location_set(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Update the eMule download location.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the eMule download location is saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Emule.Location'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_file_hosting_verify(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Verify a file hosting service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The verification result for the file hosting service.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'verify',
                              post=True, **params)

    def settings_file_hosting_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get a file hosting service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The settings of the file hosting service.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_file_hosting_set(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Update a file hosting service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the file hosting service.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_file_hosting_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the file hosting services.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file hosting services, each with ``name``, ``displayname``,
            ``description``, ``enabled``, ``experimental``, ``auth_needed``,
            ``removable``, ``type`` and ``version``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def settings_file_hosting_update(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Update the file hosting services.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the file hosting services.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'update',
                              post=True, **params)

    def settings_file_hosting_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Delete a file hosting service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the file hosting service.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def settings_file_hosting_create(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Create a file hosting service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the file hosting service.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FileHosting'
        return self._ds2_call(api_name, 'create',
                              post=True, **params)

    def settings_ftp_http_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the FTP and HTTP settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The FTP and HTTP settings under ``data`` (``enable_ftp_max_conn``,
            ``ftp_http_max_download_rate``, ``ftp_max_conn``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.FtpHttp'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_ftp_http_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Update the FTP and HTTP settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the FTP and HTTP settings are saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.FtpHttp'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_global_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the global Download Station settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The global Download Station settings under ``data``
            (``download_volume``, ``enable_emule``, ``enable_unzip_service``,
            ``volume_count``, ``volume_list``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.Global'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_global_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Update the global Download Station settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the global Download Station settings are
            saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Global'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_global_read_progress(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the progress of the global settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The progress flag under ``data['running']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Global'
        return self._ds2_call(api_name, 'read_progress',
                              post=False, **params)

    def settings_location_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the download location settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download location settings under ``data``
            (``default_destination``, ``enable_torrent_nzb_watch``,
            ``enable_delete_torrent_nzb_watch``, ``torrent_nzb_watch_folder``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.Location'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_location_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Update the download location settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the download location settings are saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Location'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_nzb_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the Usenet settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Usenet settings under ``data`` (``conn_per_download``,
            ``enable_auth``, ``enable_encryption``, ``enable_parchive``,
            ``enable_remove_parfiles``, ``max_download_rate``, ``port``,
            ``server``, ``username``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.Nzb'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_nzb_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update the Usenet settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Usenet settings are saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Nzb'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_rss_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the RSS settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The RSS settings under ``data['update_interval']``.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Rss'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_rss_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update the RSS settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the RSS settings.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Rss'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def settings_scheduler_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the scheduler settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The scheduler settings under ``data`` (``download_rate``,
            ``enable_schedule``, ``max_tasks``, ``max_tasks_limit``, ``order``,
            ``schedule``, ``upload_rate``).
        """
        api_name = 'SYNO.DownloadStation2.Settings.Scheduler'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def settings_scheduler_set(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Update the scheduler settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the scheduler settings are saved.
        """
        api_name = 'SYNO.DownloadStation2.Settings.Scheduler'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def task_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get a download task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The details of the download task.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def task_edit(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Update a download task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the download task.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        return self._ds2_call(api_name, 'edit',
                              post=True, **params)

    def task_resume_condition(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the condition that resumes a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the resume condition of the task is set.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        return self._ds2_call(api_name, 'resume_condition',
                              post=True, **params)

    def task_pause_condition(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Set the condition that pauses a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the pause condition of the task is set.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        return self._ds2_call(api_name, 'pause_condition',
                              post=True, **params)

    def task_delete_condition(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the condition that deletes a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the delete condition of the task is set.
        """
        api_name = 'SYNO.DownloadStation2.Task'
        return self._ds2_call(api_name, 'delete_condition',
                              post=True, **params)

    def task_bt_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the BitTorrent settings of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent settings of the task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def task_bt_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Update the BitTorrent settings of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the BitTorrent settings of the task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def task_bt_file_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the files of a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files of the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.File'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def task_bt_file_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Choose the files of a torrent task to download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file selection result for the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.File'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def task_bt_file_copy(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Copy the files of a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The copy result for the torrent task files.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.File'
        return self._ds2_call(api_name, 'copy',
                              post=True, **params)

    def task_bt_peer_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the peers of a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The peers of the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.Peer'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def task_bt_tracker_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the trackers of a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The trackers of the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.Tracker'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def task_bt_tracker_add(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Add a tracker to a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the tracker of the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.Tracker'
        return self._ds2_call(api_name, 'add',
                              post=True, **params)

    def task_bt_tracker_delete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Remove a tracker from a torrent task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the tracker of the torrent task.
        """
        api_name = 'SYNO.DownloadStation2.Task.BT.Tracker'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def task_complete_start(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Start the completion of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for completing the task.
        """
        api_name = 'SYNO.DownloadStation2.Task.Complete'
        return self._ds2_call(api_name, 'start',
                              post=True, **params)

    def task_complete_status(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the completion status of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The completion status of the task.
        """
        api_name = 'SYNO.DownloadStation2.Task.Complete'
        return self._ds2_call(api_name, 'status',
                              post=False, **params)

    def task_complete_stop(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Stop the completion of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for completing the task.
        """
        api_name = 'SYNO.DownloadStation2.Task.Complete'
        return self._ds2_call(api_name, 'stop',
                              post=True, **params)

    def task_list_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get a task list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def task_list_download(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Download a task list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List'
        return self._ds2_call(api_name, 'download',
                              post=True, **params)

    def task_list_delete(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Delete a task list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def task_list_polling_download(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Start a polling download of the task list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the polling download of the task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List.Polling'
        return self._ds2_call(api_name, 'download',
                              post=True, **params)

    def task_list_polling_download_status(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the status of a polling download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the polling download of the task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List.Polling'
        return self._ds2_call(api_name, 'download_status',
                              post=False, **params)

    def task_list_polling_download_stop(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Stop a polling download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the polling download of the task list.
        """
        api_name = 'SYNO.DownloadStation2.Task.List.Polling'
        return self._ds2_call(api_name, 'download_stop',
                              post=True, **params)

    def task_nzb_file_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the files of a Usenet task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files of the Usenet task.
        """
        api_name = 'SYNO.DownloadStation2.Task.NZB.File'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def task_nzb_log_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the log of a Usenet task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log of the Usenet task.
        """
        api_name = 'SYNO.DownloadStation2.Task.NZB.Log'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def task_statistic_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the task statistics.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The task statistics under ``data`` (``download_rate``,
            ``upload_rate``).
        """
        api_name = 'SYNO.DownloadStation2.Task.Statistic'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def task_emule_list_upload(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the eMule upload tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule upload tasks.
        """
        api_name = 'SYNO.DownloadStation2.Task.eMule'
        return self._ds2_call(api_name, 'list_upload',
                              post=False, **params)

    # ------------------------------------------------------------------
    # Rest of SYNO.DownloadStation2: BitTorrent search, captcha, package
    # modules, RSS, thumbnails and eMule.
    # ------------------------------------------------------------------

    def ds2_btsearch_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the BitTorrent search results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent search results.
        """
        api_name = 'SYNO.DownloadStation2.BTSearch'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_btsearch_list_category(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the BitTorrent search categories.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent search categories.
        """
        api_name = 'SYNO.DownloadStation2.BTSearch'
        return self._ds2_call(api_name, 'list_category',
                              post=False, **params)

    def ds2_btsearch_list_plugin_status(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        List the status of the BitTorrent search plugins.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the BitTorrent search plugins.
        """
        api_name = 'SYNO.DownloadStation2.BTSearch'
        return self._ds2_call(api_name, 'list_plugin_status',
                              post=False, **params)

    def ds2_btsearch_start(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Start a BitTorrent search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the BitTorrent search.
        """
        api_name = 'SYNO.DownloadStation2.BTSearch'
        return self._ds2_call(api_name, 'start',
                              post=True, **params)

    def ds2_btsearch_stop(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Stop a BitTorrent search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the BitTorrent search.
        """
        api_name = 'SYNO.DownloadStation2.BTSearch'
        return self._ds2_call(api_name, 'stop',
                              post=True, **params)

    def ds2_captcha_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the CAPTCHA providers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The CAPTCHA task ids under ``data['task_ids']``.
        """
        api_name = 'SYNO.DownloadStation2.Captcha'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_captcha_download(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Download a CAPTCHA image.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The CAPTCHA image download result.
        """
        api_name = 'SYNO.DownloadStation2.Captcha'
        return self._ds2_call(api_name, 'download',
                              post=False, **params)

    def ds2_captcha_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Set the CAPTCHA response.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result for the CAPTCHA response.
        """
        api_name = 'SYNO.DownloadStation2.Captcha'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def ds2_package_info_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the Download Station package information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Download Station package information under ``data`` (``major``,
            ``minor``, ``build_number``, ``is_manager``).
        """
        api_name = 'SYNO.DownloadStation2.Package.Info'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def ds2_package_module_list(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        List the Download Station package modules.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Download Station package modules under ``data['listItems']``.
        """
        api_name = 'SYNO.DownloadStation2.Package.Module'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_package_module_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get a Download Station package module.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Download Station package module.
        """
        api_name = 'SYNO.DownloadStation2.Package.Module'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def ds2_package_service_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the Download Station package services.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Download Station package services under ``data``
            (``enable_bt_preview``, ``enable_emule``, ``enable_unzip``,
            ``is_unzip_service_enable``).
        """
        api_name = 'SYNO.DownloadStation2.Package.Service'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def ds2_rss_feed_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the RSS feeds.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The RSS feeds under ``data`` (``items``, ``total``,
            ``is_updating``).
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_rss_feed_add(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Add an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'add',
                              post=True, **params)

    def ds2_rss_feed_update(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Update an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'update',
                              post=True, **params)

    def ds2_rss_feed_updateall(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Update all the RSS feeds.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when all RSS feeds are updated.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'updateall',
                              post=True, **params)

    def ds2_rss_feed_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def ds2_rss_feed_delete(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Delete an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Feed'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def ds2_rss_filter_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the RSS filters.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The RSS filters.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Filter'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_rss_filter_add(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Add an RSS filter.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the RSS filter.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Filter'
        return self._ds2_call(api_name, 'add',
                              post=True, **params)

    def ds2_rss_filter_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Update an RSS filter.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the RSS filter.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Filter'
        return self._ds2_call(api_name, 'set',
                              post=True, **params)

    def ds2_rss_filter_test(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Test an RSS filter.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the RSS filter.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Filter'
        return self._ds2_call(api_name, 'test',
                              post=True, **params)

    def ds2_rss_filter_delete(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Delete an RSS filter.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the RSS filter.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Filter'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def ds2_rss_item_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the items of an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The items of the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Item'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_rss_item_clear(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Clear the items of an RSS feed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result for the items of the RSS feed.
        """
        api_name = 'SYNO.DownloadStation2.RSS.Item'
        return self._ds2_call(api_name, 'clear',
                              post=True, **params)

    def ds2_thumbnail_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the thumbnail of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The thumbnail of the task.
        """
        api_name = 'SYNO.DownloadStation2.Thumbnail'
        return self._ds2_call(api_name, 'get',
                              post=False, **params)

    def ds2_thumbnail_download(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Download the thumbnail of a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the thumbnail of the task.
        """
        api_name = 'SYNO.DownloadStation2.Thumbnail'
        return self._ds2_call(api_name, 'download',
                              post=False, **params)

    def ds2_emule_search_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the eMule search results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule search results.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Search'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_emule_search_start(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Start an eMule search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the eMule search.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Search'
        return self._ds2_call(api_name, 'start',
                              post=True, **params)

    def ds2_emule_search_stop(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Stop an eMule search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the eMule search.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Search'
        return self._ds2_call(api_name, 'stop',
                              post=True, **params)

    def ds2_emule_search_download(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Download an eMule search result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the eMule search result.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Search'
        return self._ds2_call(api_name, 'download',
                              post=True, **params)

    def ds2_emule_server_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the eMule servers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule servers.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'list',
                              post=False, **params)

    def ds2_emule_server_add(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Add an eMule server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the eMule server.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'add',
                              post=True, **params)

    def ds2_emule_server_delete(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Delete an eMule server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the eMule server.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'delete',
                              post=True, **params)

    def ds2_emule_server_connect(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Connect to an eMule server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connect result for the eMule server.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'connect',
                              post=True, **params)

    def ds2_emule_server_disconnect(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Disconnect from the eMule server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disconnect result for the eMule server.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'disconnect',
                              post=True, **params)

    def ds2_emule_server_connect_kad(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Connect to the Kademlia network.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connect result for the Kademlia network.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'connect_kad',
                              post=True, **params)

    def ds2_emule_server_get_status(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the eMule server status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The eMule server status.
        """
        api_name = 'SYNO.DownloadStation2.eMule.Server'
        return self._ds2_call(api_name, 'get_status',
                              post=False, **params)


class DownloadStationExtras(base_api.BaseApi):
    """
    Download Station: BitTorrent search and RSS feeds.

    Uses the full API list (``gen_list``) and the version confirmed by the
    probe on the NAS.
    """

    def _ds_call(self,
                 api_name: str,
                 method: str,
                 api_version: int,
                 post: bool = False,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Call a Download Station namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.DownloadStation.BTSearch``.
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
            The answer of the Download Station namespace call on the confirmed
            API version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(
            api_name, info['path'], req_param,
            method='post' if post else None)

    def ds_btsearch_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the BitTorrent search results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The BitTorrent search results under ``data`` (``items``,
            ``offset``, ``total``).
        """
        return self._ds_call('SYNO.DownloadStation.BTSearch', 'list', 1,
                             **params)

    def ds_rss_feed_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the RSS feeds.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The RSS feeds.
        """
        return self._ds_call('SYNO.DownloadStation.RSS.Feed', 'list', 1,
                             **params)
