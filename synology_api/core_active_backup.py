"""Active Backup for Business API Implementation."""
from __future__ import annotations
from . import base_api

import time
import json


class ActiveBackupBusiness(base_api.BaseApi):
    """
    Active Backup for Business API Implementation.

        This class provides methods to interact with the Active Backup for Business package.

        Supported methods:
            - Getters:
                - Get package settings
                - Get tasks information
                - Get tasks versions information
                - Get devices information
                - Get devices transfer size
                - Get hypervisors information
                - Get package / devices / tasks logs
                - Get task history
                - Get task result details
                - Get storage information
            - Setters:
                - Set maximum concurrent devices
                - Set retention policy execution time
                - Set bandwidth control
                - Set use package certificate
            - Actions:
                - Run backup
                - Cancel backup
                - Remove task
                - Remove version
    """

    def __create_filter(
        self,
        log_level: str = "",
        keyword: str = "",
        from_date: int = 0,
        to_date: int = 0,
        task_status: str = "",
        result_status: str = "",
        backup_type: str = "",
        action_type: str = ""
    ):
        """
        Create a filter dictionary for API requests based on provided parameters.

        Parameters
        ----------
        log_level : str, optional
            Log level to filter by. Possible values: 'error', 'warning', 'information'. Defaults to "" (all).
        keyword : str, optional
            Keyword to filter logs or tasks. Defaults to "" (no keyword).
        from_date : int, optional
            Start of the time window (epoch seconds). Defaults to 0 (no lower bound).
        to_date : int, optional
            End of the time window (epoch seconds). Defaults to 0 (no upper bound).
        task_status : str, optional
            Task status to filter by. Defaults to "" (all statuses).
        result_status : str, optional
            Result status to filter by. Possible values: 'success', 'partial_success', 'fail', 'cancel', 'no_backup'. Defaults to "" (all).
        backup_type : str, optional
            Backup type to filter by. Possible values: 'vm', 'pc', 'physical_server', 'file_server', 'nas'. Defaults to "" (all).
        action_type : str, optional
            Action type to filter by. Possible values: 'backup', 'dedup_data', 'restore', 'migrate', 'delete_target', 'delete_version', 'delete_host', 'relink', 'create_task'. Defaults to "" (all).

        Returns
        -------
        dict
            Dictionary containing filter parameters for API requests.
        """
        log_level_map = {
            'error': 0,
            'warning': 1,
            'information': 2
        }
        result_status_map = {
            'success': 2,
            'partial_success': 3,
            'fail': 4,
            'cancel': 5,
            'no_backup': 6
        }
        backup_type_map = {
            'vm': 1,
            'pc': 2,
            'physical_server': 3,
            'file_server': 4,
            'nas': 5
        }
        action_type_map = {
            'backup': 1,
            'dedup_data': 1048576,
            'restore': [128, 1024, 2048],
            'migrate': 256,
            'delete_target': 65536,
            'delete_version': 131072,
            'delete_host': 262144,
            'relink': 2097152,
            'create_task': 268435456
        }

        filter = {}
        if keyword != "":
            filter['key_word'] = keyword
        if from_date > 0:
            filter['from_timestamp'] = from_date
        if to_date > 0:
            filter['to_timestamp'] = to_date
        if task_status:
            filter['status'] = task_status

        if log_level and log_level in log_level_map:
            filter['log_level'] = log_level_map[log_level]

        if result_status and result_status in result_status_map:
            filter['status'] = result_status_map[result_status]

        if backup_type and backup_type in backup_type_map:
            filter['backup_type'] = backup_type_map[backup_type]

        if action_type and action_type in action_type_map:
            filter['job_action'] = action_type_map[action_type]

        return filter

    def get_settings(self) -> dict[str, object]:
        """
        Get the package settings including certificate information.

            Returns
            -------
            dict[str, object]
                A dictionary containing the current settings.

            Examples
            --------
            ```json
            {
                "data": {
                    "cert_info": {
                        "cert_from_dsm": {
                            "cert_common_name": "xxxxx.myds.me",
                            "cert_issuer": "R10",
                            "cert_san": [
                                "*.xxxxx.myds.me",
                                "xxxxx.myds.me"
                            ],
                            "cert_tillTime": "May 29 18:54:13 2025 GMT"
                        },
                        "cert_from_package": {
                            "cert_common_name": "Active Backup for Business",
                            "cert_issuer": "Synology Active Backup for Business",
                            "cert_san": [
                                "Active Backup for Business"
                            ],
                            "cert_tillTime": "Apr 17 19:14:52 2034 GMT"
                        },
                        "cert_use_package": true
                    },
                    "settings": [
                        {
                            "id": 1,
                            "name": "max_concurrent_devices",
                            "value": "5"
                        },
                        {
                            "id": 2,
                            "name": "memory_usage_limit_percentage",
                            "value": "75"
                        },
                        {
                            "id": 3,
                            "name": "package_cert_id",
                            "value": "dyAaL7"
                        },
                        {
                            "id": 4,
                            "name": "enable_global_bandwidth_control",
                            "value": "false"
                        },
                        {
                            "id": 5,
                            "name": "global_backup_bandwidth_number",
                            "value": "0"
                        },
                        {
                            "id": 6,
                            "name": "enable_ip_range_bandwidth_control",
                            "value": "false"
                        },
                        {
                            "id": 7,
                            "name": "full_backup_task_ids",
                            "value": "2"
                        },
                        {
                            "name": "retention_run_hour",
                            "value": "14"
                        },
                        {
                            "name": "retention_run_min",
                            "value": "50"
                        }
                    ]
                },
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list'
        }

        return self.request_data(api_name, api_path, req_param)

    def set_concurrent_devices(self, value: int) -> dict[str, object]:
        """
        Set the maximum number of concurrent devices that can be backed up at the same time.

            Note: You can run multiple concurrent backup devices, but only up to the maximum limit you set-provided that your NAS's RAM usage does not exceed its limit.

            Note: This setting will be effective starting from the next backup.

            Parameters
            ----------
            value : int
                Maximum number of concurrent devices.

            Returns
            -------
            dict[str, object]
                A dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        settings = [{
            'name': 'max_concurrent_devices',
            'value': str(value)
        }]

        req_param = {
            'version': '1',
            'method': 'set',
            'settings': json.dumps(settings)
        }

        return self.request_data(api_name, api_path, req_param)

    def set_retention_policy_exec_time(self, hour: int, minute: int) -> dict[str, object]:
        """
        Set the time of day when the retention policy will be executed.

            Parameters
            ----------
            hour : int
                Hour in 24-hour format (0 - 23) when the retention policy will be executed.

            minute : int
                Minute (0 - 59) when the retention policy will be executed.

            Returns
            -------
            dict[str, object]
                A dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        settings = [
            {'name': 'retention_run_hour', 'value': str(hour)},
            {'name': 'retention_run_min', 'value': str(minute)}
        ]

        req_param = {
            'version': '1',
            'method': 'set',
            'settings': json.dumps(settings)
        }

        return self.request_data(api_name, api_path, req_param)

    def set_traffic_throttle(
        self,
        traffic_control: dict[str, object] = {"enable": False, "bandwidth": 0},
        ip_range: list[str] = ["", ""]
    ) -> dict[str, object]:
        """
        Set the global bandwidth control and IP range bandwidth control.

            Note: Applies only to PC, Physical Server and NAS devices.

            Note: When multiple tasks run simultaneously, the system will evenly distribute the throttled traffic.

            Parameters
            ----------
            traffic_control : dict[str, object], optional
                Traffic control settings.

                Defaults to `{ 'enable': False, 'bandwidth': 0 }` (disable traffic throttling).

                Bandwidth should be specified in MB/s.

            ip_range : list[str], optional
                If specified, traffic control will only be applied to this IP range.

                Defaults to `["", ""]` (disable IP range bandwidth control).

                First index should contain the IP range start, second index the IP range end. Only supports IPv4 format.

                Example:
                ```python
                ["192.168.0.1", "192.168.0.10"]
                ```

            Returns
            -------
            dict[str, object]
                A dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        settings = []

        def item(key: str, value: str) -> dict[str, str]:
            """
            Create a dictionary representing a setting item.

            Parameters
            ----------
            key : str
                The name of the setting.
            value : str
                The value of the setting.

            Returns
            -------
            dict[str, str]
                Dictionary with 'name' and 'value' keys.
            """
            return {'name': key, 'value': value}

        if traffic_control['enable'] and traffic_control['bandwidth'] > -1:
            settings.append(item('enable_global_bandwidth_control', 'true'))
            settings.append(item('global_backup_bandwidth_number',
                            str(traffic_control['bandwidth'])))

            if ip_range[0] and ip_range[1]:
                settings.append(
                    item('enable_ip_range_bandwidth_control', 'true'))
                settings.append(
                    item('bandwidth_control_ip_start', ip_range[0]))
                settings.append(item('bandwidth_control_ip_end', ip_range[1]))
            else:
                settings.append(
                    item('enable_ip_range_bandwidth_control', 'false'))
        else:
            settings.append(item('enable_global_bandwidth_control', 'false'))

        req_param = {
            'version': '1',
            'method': 'set',
            'settings': json.dumps(settings)
        }

        return self.request_data(api_name, api_path, req_param)

    def set_use_pkg_cert(self, use_package_cert: bool) -> dict[str, object]:
        """
        Set whether to use the self signed certificate provided by the package.

            Parameters
            ----------
            use_package_cert : bool
                Use the certificate provided by the package.

            Returns
            -------
            dict[str, object]
                A dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'set',
            'settings': '[]',
            'cert_use_package': use_package_cert
        }

        return self.request_data(api_name, api_path, req_param)

    def list_vm_hypervisor(self) -> dict[str, object]:
        """
        Get a list of all configured hypervisors present in ABB.

            Returns
            -------
            dict[str, object]
                A dictionary containing a list of hypervisors.
        """
        # TODO: Add return example to docstring

        api_name = 'SYNO.ActiveBackup.Inventory'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list'
        }

        return self.request_data(api_name, api_path, req_param)

    def list_device_transfer_size(
        self,
        time_start: int = int(time.time() - 86400),
        time_end: int = int(time.time())
    ) -> dict[str, object]:
        """
        Get a list of all devices and their respective transfer size for the given time frame.

            Parameters
            ----------
            time_start : int, optional
                Time window start time. Format must be epoch date in seconds. Defaults to 24 hours ago.

            time_end : int, optional
                Time window end time. Format must be epoch date in seconds. Defaults to current time.

            Returns
            -------
            dict[str, object]
                A dictionary containing a list of devices and their transfer size.

            Examples
            --------
            ```json
            {
                "data" : {
                    "device_list" : [
                        {
                            "device" : {
                                "agent_token" : "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                                "agentless_auth_policy" : 0,
                                "auto_discovery" : false,
                                "backup_type" : 2,
                                "create_time" : 1709413484,
                                "device_id" : 5,
                                "device_uuid" : "xxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
                                "dsm_model" : "",
                                "dsm_unique" : "",
                                "host_ip" : "192.168.0.63",
                                "host_name" : "xxxxx",
                                "host_port" : 0,
                                "hypervisor_id" : "",
                                "inventory_id" : 0,
                                "login_password" : "",
                                "login_time" : 1709413493,
                                "login_user" : "xxxx",
                                "login_user_id" : 1026,
                                "os_name" : "Windows 11(64-bit)",
                                "vm_moid_path" : ""
                            },
                            "transfer_list" : [
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 342,
                                    "processed_bytes" : 0,
                                    "result_id" : 587,
                                    "status" : 5,
                                    "time_end" : 1741895385,
                                    "time_start" : 1741894511,
                                    "transfered_bytes" : 1523580928
                                },
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 343,
                                    "processed_bytes" : 0,
                                    "result_id" : 589,
                                    "status" : 5,
                                    "time_end" : 1741896408,
                                    "time_start" : 1741896176,
                                    "transfered_bytes" : 6909067264
                                },
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 344,
                                    "processed_bytes" : 0,
                                    "result_id" : 590,
                                    "status" : 5,
                                    "time_end" : 1741896716,
                                    "time_start" : 1741896624,
                                    "transfered_bytes" : 444596224
                                },
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 346,
                                    "processed_bytes" : 0,
                                    "result_id" : 591,
                                    "status" : 2,
                                    "time_end" : 1741901184,
                                    "time_start" : 1741896737,
                                    "transfered_bytes" : 482689236992
                                },
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 347,
                                    "processed_bytes" : 0,
                                    "result_id" : 593,
                                    "status" : 2,
                                    "time_end" : 1741946439,
                                    "time_start" : 1741946267,
                                    "transfered_bytes" : 2122801152
                                },
                                {
                                    "config_device_id" : 5,
                                    "device_name" : "xxxxx",
                                    "device_result_id" : 348,
                                    "processed_bytes" : 0,
                                    "result_id" : 595,
                                    "status" : 2,
                                    "time_end" : 1741972250,
                                    "time_start" : 1741971826,
                                    "transfered_bytes" : 8208736256
                                }
                            ]
                        },
                    ],
                    "total" : 1
                },
                "success" : true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list_device_transfer_size',
            'time_start': time_start,
            'time_end': time_end
        }

        return self.request_data(api_name, api_path, req_param)

    def list_tasks(
        self,
        task_id: int = -1,
        backup_type: str = "",
        status: str = "",
        from_date: int = 0,
        to_date: int = 0,
        include_versions: bool = False,
    ) -> dict[str, object]:
        """
        Get information of one or all tasks.

            Parameters
            ----------
            task_id : int, optional
                Get information of specific task. Defaults to `-1` (all tasks).

            backup_type : str, optional
                Return only tasks matching the device type provided. Defaults to `""` (all device types).

                Possible values:
                - `"vm"`
                - `"pc"`
                - `"physical_server"`
                - `"file_server"`
                - `"nas"`

                Note that values are different when returned by the API.

                Return values mappings:
                - `1` -> `vm`
                - `2` -> `pc`
                - `3` -> `physical_server`
                - `4` -> `file_server`
                - `5` -> `nas`

            status : str, optional
                Return only tasks matching the status provided. Defaults to `""` (all status).

                Possible values:
                - `"backingup"`
                - `"waiting"`
                - `"deleting"`
                - `"unscheduled"`

            from_date : int, optional
                Only include tasks for which last backup is greater or equal to this date. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            to_date : int, optional
                Only include tasks for which last backup is less or equal to this date. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            include_versions : bool, optional
                Include versions information in the response. Defaults to `False`.

            Returns
            -------
            dict[str, object]
                Dictionary containing a list of tasks.

            Examples
            --------
            ```json
            {
                "data": {
                    "has_devices": true,
                    "has_dsm_agent": false,
                    "has_hyperv_inventories": false,
                    "has_linux_agent": false,
                    "has_mac_agent": false,
                    "has_vmware_inventories": false,
                    "has_windows_agent": true,
                    "tasks": [{
                        "agentless_backup_path" : "",
                        "agentless_backup_policy" : 0,
                        "agentless_enable_block_transfer" : false,
                        "agentless_enable_dedup" : false,
                        "agentless_enable_windows_vss" : false,
                        "allow_manual_backup" : true,
                        "backup_cache_content" : {
                            "cached_enabled" : false
                        },
                        "backup_external" : false,
                        "backup_type" : 2,
                        "bandwidth" : 0,
                        "bandwidth_content" : {
                            "backup_bandwidth_base" : 0,
                            "backup_bandwidth_number" : 0,
                            "enable" : false
                        },
                        "cbt_enable_mode" : 1,
                        "connection_timeout" : 0,
                        "custom_volume" : [],
                        "datastore_reserved_percentage" : 0,
                        "dedup_api_restore" : true,
                        "dedup_path" : "",
                        "device_count" : 1,
                        "devices" : [{
                            "agent_can_backup" : true,
                            "agent_driver_status" : "enable",
                            "agent_status" : "online",
                            "agent_token" : "xxxxxxxxxxxxxxx",
                            "agentless_auth_policy" : 0,
                            "auto_discovery" : false,
                            "backup_type" : 2,
                            "create_time" : 1709413484,
                            "device_id" : 5,
                            "device_uuid" : "xxxxxxxxxxxx",
                            "driver_status" : null,
                            "dsm_model" : "",
                            "dsm_unique" : "",
                            "host_ip" : "192.168.0.63",
                            "host_name" : "xxxxxxxxx",
                            "host_port" : 0,
                            "hypervisor_id" : "",
                            "inventory_id" : 0,
                            "login_password" : "",
                            "login_time" : 1709413493,
                            "login_user" : "xxxx",
                            "login_user_id" : 1026,
                            "os_name" : "Windows 11(64-bit)",
                            "platform_type" : 1,
                            "vm_moid_path" : ""
                        }],
                        "enable_app_aware_bkp" : false,
                        "enable_compress_transfer" : true,
                        "enable_datastore_aware" : false,
                        "enable_dedup" : true,
                        "enable_encrypt_transfer" : true,
                        "enable_notify" : false,
                        "enable_shutdown_after_complete" : false,
                        "enable_verification" : false,
                        "enable_wake_up" : false,
                        "enable_windows_working_state" : false,
                        "last_result" : {
                            "backup_type" : 2,
                            "detail_path" : "",
                            "error_count" : 0,
                            "job_action" : 1,
                            "none_count" : 0,
                            "result_id" : 593,
                            "status" : 2,
                            "success_count" : 0,
                            "task_config" : {
                                "device_list" : [
                                    {
                                        "device_id" : 5,
                                        "host_name" : "xxxxxxxxxx"
                                    }
                                ]
                            },
                            "task_id" : 5,
                            "task_name" : "xxxxxxxxxxx",
                            "time_end" : 1741946439,
                            "time_start" : 1741946267,
                            "transfered_bytes" : 2122801152,
                            "warning_count" : 0
                        },
                        "last_version_id" : 163,
                        "max_concurrent_devices" : 0,
                        "next_trigger_time" : 1742176800,
                        "pre_post_script_setting" : {
                            "post_script_path" : "",
                            "pre_script_path" : "",
                            "script_exec_mode" : 0
                        },
                        "repo_dir" : "@ActiveBackup",
                        "retention_policy" : {
                            "gfs_days" : "7",
                            "gfs_months" : "12",
                            "gfs_weeks" : "4",
                            "gfs_years" : "3",
                            "keep_all" : false,
                            "keep_versions" : 10
                        },
                        "sched_content" : {
                            "backup_window" : "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
                            "enable_backup_window" : false,
                            "is_continuous_paused" : false,
                            "repeat_hour" : 0,
                            "repeat_type" : "Weekly",
                            "run_hour" : 3,
                            "run_min" : 0,
                            "run_weekday" : [ 1, 2, 3, 4, 5 ],
                            "schedule_setting_type" : 1,
                            "start_day" : 0,
                            "start_month" : 0,
                            "start_year" : 0
                        },
                        "sched_id" : 0,
                        "sched_modify_time" : 1709413646,
                        "share_compressed" : false,
                        "share_name" : "ActiveBackupforBusiness",
                        "source_type" : 2,
                        "storage_compress_algorithm" : 0,
                        "storage_encrypt_algorithm" : 0,
                        "storage_id" : 1,
                        "target_dir" : "xxxxxxxxxxx",
                        "target_status" : "online",
                        "task_id" : 5,
                        "task_name" : "xxx",
                        "unikey" : "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                        "verification_policy" : 120,
                        "version_count" : 2,
                        "versions" : [
                        {
                            "crypto_key_id" : 0,
                            "data_format" : 1,
                            "folder_name" : "ActiveBackup_2025-03-14_105745",
                            "is_snapshot" : true,
                            "locked" : false,
                            "status" : 3,
                            "time_end" : 1741946439,
                            "time_start" : 1741946267,
                            "used_size" : 0,
                            "version_id" : 163
                        },
                        {
                            "crypto_key_id" : 0,
                            "data_format" : 1,
                            "folder_name" : "ActiveBackup_2025-03-13_211215",
                            "is_snapshot" : true,
                            "locked" : false,
                            "status" : 3,
                            "time_end" : 1741901184,
                            "time_start" : 1741896737,
                            "used_size" : 0,
                            "version_id" : 162
                        },
                        ],
                        "view_type" : "",
                        "vm_folder" : null
                    }],
                    "total": 1
                },
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']
        filter = self.__create_filter(
            backup_type=backup_type,
            task_status=status,
            from_date=from_date,
            to_date=to_date
        )

        # This API requires the task_id inside filters instead of an independent param
        if task_id > -1:
            filter['task_id'] = task_id

        req_param = {
            'version': '1',
            'method': 'list',
            'load_status': True,
            'load_result': True,
            'load_devices': True,
            'load_versions': include_versions,
            'filter': json.dumps(filter)
        }

        return self.request_data(api_name, api_path, req_param)

    def list_logs(
        self,
        task_id: int = -1,
        log_level: str = "",
        keyword: str = "",
        from_date: int = 0,
        to_date: int = 0,
        offset: int = 0,
        limit: int = 200,
    ) -> dict[str, object]:
        """
        Get logs from the package, tasks and devices.

        Notes
        -----
        From `[Activities -> Log]` screen in ABB.

            For specific task logs `[Task List -> Details -> Log]`, specify `task_id` parameter.

            Parameters
            ----------
            task_id : int, optional
                Get logs of specific task. Defaults to `-1` (all logs - package/tasks/devices).

            log_level : str, optional
                Type of logs to return. Defaults to `""` (all types).

                Possible values:
                - `"error"`
                - `"warning"`
                - `"information"`

                Note that values are different when returned by the API.

                Return values mappings:
                - 0 -> `error`
                - 1 -> `warning`
                - 2 -> `information`

            keyword : str, optional
                Keyword used to filter the results. Defaults to `""`.

            from_date : int, optional
                Date from which the results will start. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            to_date : int, optional
                Date until which the results will start. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            offset : int, optional
                Offset results by this value. Defaults to `0`.

            limit : int, optional
                Amount of results to be returned. Defaults to `200`.

            Returns
            -------
            dict[str, object]
                Dictionary containing a list of logs.

            Examples
            --------
            ```json
            {
                "count": 1,
                "logs": [
                    {
                        "backup_type": 4,
                        "device_id": 6,
                        "device_name": "xxxx",
                        "error_code": 0,
                        "log_id": 5525,
                        "log_level": 0,
                        "log_time": 1741897498,
                        "log_type": 1104,
                        "other_params": {
                            "backup_type": 4,
                            "device_id": 6,
                            "device_name": "xxxx",
                            "platform_type": 0,
                            "task_id": 8,
                            "task_name": "xxxxxxxx",
                            "user_id": 0,
                            "user_name": ""
                        },
                        "result_id": 592,
                        "task_id": 8,
                        "task_name": "xxxxxxxx",
                        "user_id": 0,
                        "user_name": ""
                    }
                ]
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        filter = self.__create_filter(log_level, keyword, from_date, to_date)

        req_param = {
            'version': '1',
            'method': 'list_log',
            'offset': offset,
            'limit': limit,
            'filter': json.dumps(filter)
        }

        if task_id > -1:
            req_param['task_id'] = task_id

        return self.request_data(api_name, api_path, req_param)

    def task_history(
        self,
        task_id: int = -1,
        status: str = "",
        keyword: str = "",
        backup_type: str = "",
        action_type: str = "",
        from_date: int = 0,
        to_date: int = 0,
        offset: int = 0,
        limit: int = 200
    ) -> dict[str, object]:
        """
        Return the history of task execution.

            Parameters
            ----------
            task_id : int, optional
                Get logs of specific task. Defaults to `-1` (all tasks).

            status : str, optional
                Return only tasks matching the status provided. Defaults to `""` (all status).

                Possible values:
                - `"success"`
                - `"partial_success"`
                - `"fail"`
                - `"cancel"`

                Note that values are different when returned by the API.

                Return values mappings:
                - `2` -> `success`
                - `3` -> `partial_success`
                - `4` -> `fail`
                - `5` -> `cancel`

            keyword : str, optional
                Keyword used to filter the results. Defaults to `""`.

            backup_type : str, optional
                Return only tasks matching the device type provided. Defaults to `""` (all device types).

                Possible values:
                - `"vm"`
                - `"pc"`
                - `"physical_server"`
                - `"file_server"`
                - `"nas"`

                Note that values are different when returned by the API.

                Return values mappings:
                - `1` -> `vm`
                - `2` -> `pc`
                - `3` -> `physical_server`
                - `4` -> `file_server`
                - `5` -> `nas`

            action_type : str, optional
                Return only tasks matching the task type provided. Defaults to `""` (all task types).

                Possible values:
                - `"backup"`
                - `"dedup_data"`
                - `"restore"`
                - `"migrate"`
                - `"delete_targe"`
                - `"delete_version"`
                - `"delete_host"`
                - `"relink"`
                - `"create_task"`

                Note that values are different when returned by the API.

                Return values mappings:
                - `1` -> `backup`
                - `1048576` -> `dedup_data`
                - `[128,1024,2048]` -> `restore`
                - `256` -> `migrate`
                - `65536` -> `delete_target`
                - `131072` -> `delete_version`
                - `262144` -> `delete_host`
                - `2097152` -> `relink`
                - `268435456` -> `create_task`

            from_date : int, optional
                Date from which the results will start. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            to_date : int, optional
                Date until which the results will start. Format must be epoch date in seconds. Defaults to `0` (no time limit).

            offset : int, optional
                Offset results by this value. Defaults to `0`.

            limit : int, optional
                Amount of results to be returned. Defaults to `200`.

            Returns
            -------
            dict[str, object]
                Dictionary containing a list of results.

            Examples
            --------
            ```json
            {
                "data": {
                    "count": 1,
                    "results": [
                        {
                            "backup_type": 2,
                            "detail_path": "",
                            "error_count": 0,
                            "job_action": 131072,
                            "none_count": 0,
                            "result_id": 594,
                            "status": 2,
                            "success_count": 1,
                            "task_config": {
                                "device_list": [
                                    {
                                        "host_name": "xxxxxxx"
                                    }
                                ]
                            },
                            "task_id": 5,
                            "task_name": "xxxxxxxxxxx",
                            "time_end": 1741952422,
                            "time_start": 1741952402,
                            "warning_count": 0
                        },
                    ]
                },
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        filter = self.__create_filter(
            result_status=status,
            keyword=keyword,
            backup_type=backup_type,
            action_type=action_type,
            from_date=from_date,
            to_date=to_date
        )

        req_param = {
            'version': '1',
            'method': 'list_result',
            'offset': offset,
            'limit': limit,
            'filter': json.dumps(filter)
        }

        if task_id > -1:
            req_param['task_id'] = task_id

        return self.request_data(api_name, api_path, req_param)

    def result_details(
        self,
        result_id: int,
        limit: int = 500,
        order_by: str = "log_level",
        direction: str = "ASC"
    ) -> dict[str, object]:
        """
        Get details of a task result log.

        Parameters
        ----------
        result_id : int
            ID of the result to get details from.

        limit : int, optional
            Amount of results to be returned. Defaults to `500`.

        order_by : str, optional
            What to order the results by. Defaults to `"log_level"`.

            Possible values:
            - `"log_level"`
            - `"log_time"`

        direction : str, optional
            Direction of the order. Defaults to `"ASC"`.

            Possible values:
            - `"ASC"`
            - `"DESC"`

        Returns
        -------
        dict[str, object]
            Dictionary containing a list of result details.

        Notes
        -----
        `result_id` can be retrieved from `list_logs()` function.

        Examples
        --------
        ```json
        {
            "data": {
                "count": 2,
                "result_detail_list": [
                    {
                        "error_code": 0,
                        "log_level": 0,
                        "log_time": 1741897456,
                        "log_type": 6002,
                        "other_params": {
                            "fs_error": -65,
                            "os_name": "smb",
                            "path": "abc",
                            "task_id": 8
                        },
                        "result_detail_id": 9526,
                        "result_id": 592
                    },
                    {
                        "error_code": 0,
                        "log_level": 0,
                        "log_time": 1741897498,
                        "log_type": 1104,
                        "other_params": {
                            "os_name": "smb",
                            "path": "",
                            "task_id": 8,
                            "task_name": "SMB LAPTOP"
                        },
                        "result_detail_id": 9527,
                        "result_id": 592
                    }
                ]
            },
            "success": true
        }
        ```
        """
        api_name = 'SYNO.ActiveBackup.Log'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list_result_detail',
            'result_id': result_id,
            'limit': limit,
            'order_by': order_by,
            'direction': direction
        }

        return self.request_data(api_name, api_path, req_param)

    def list_storage(self) -> dict[str, object]:
        """
        Get a list of all storage devices present in ABB.

            Returns
            -------
            dict[str, object]
                A dictionary containing a list of storage devices.

            Examples
            --------
            ```json
            {
                "data" : {
                    "storages" : [
                        {
                            "automount_iv" : "",
                            "automount_location" : "",
                            "backup_tasks" : [],
                            "compacting" : false,
                            "compacting_percentage" : 0,
                            "compressed_size" : 0,
                            "dedup_size" : 1617010274304,
                            "delete_tasks" : [],
                            "delete_versions" : [],
                            "device_count" : 4,
                            "device_info" : {
                            "agentless_count" : 1,
                            "agentless_size" : 0,
                            "dsm_count" : 0,
                            "dsm_size" : 0,
                            "pc_count" : 2,
                            "pc_size" : 6128863440896,
                            "server_count" : 1,
                            "server_size" : 0,
                            "vm_count" : 0,
                            "vm_size" : 0
                            },
                            "fs_name" : "btrfs",
                            "fs_type" : 3,
                            "mounted" : true,
                            "relink_state" : {
                            "alive" : false,
                            "owner" : true,
                            "state" : 0
                            },
                            "repo_dir" : "@ActiveBackup",
                            "share_name" : "ActiveBackupforBusiness",
                            "storage_compress_algorithm" : 0,
                            "storage_encrypt_algorithm" : 0,
                            "storage_id" : 1,
                            "vol_name" : "Volume 3",
                            "volume_path" : "/volume3"
                        }
                    ]
                },
                "success" : true
                }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Share'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list_storage'
        }

        return self.request_data(api_name, api_path, req_param)

    def backup_task_run(self, task_ids: list[int]) -> dict[str, object]:
        """
        Trigger a backup event for the given tasks.

            Parameters
            ----------
            task_ids : list[int]
                List of task IDs to trigger the backup event.

                Even if only one task is specified, a list has to be passed as argument.

            Returns
            -------
            dict[str, object]
                Dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'backup',
            'task_ids': str(task_ids),
            'trigger_type': '1'
        }

        return self.request_data(api_name, api_path, req_param)

    def backup_task_cancel(self, task_ids: list[int]) -> dict[str, object]:
        """
        Cancel specified ongoing task.

            Parameters
            ----------
            task_ids : list[int]
                List of task IDs to trigger the cancellation event.

                Even if only one task is specified, a list has to be passed as argument.

            Returns
            -------
            dict[str, object]
                Dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'cancel',
            'task_ids': str(task_ids)
        }

        return self.request_data(api_name, api_path, req_param)

    def backup_task_remove(self, task_ids: list[int]) -> dict[str, object]:
        """
        Remove the given tasks from ABB.

            Warning: This will remove the task and all its versions from the NAS. The backed up data will not be preserved after this operation.

            Parameters
            ----------
            task_ids : list[int]
                List of task IDs to remove.

                Even if only one task is specified, a list has to be passed as argument.

            Returns
            -------
            dict[str, object]
                Dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Task'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'remove',
            'task_ids': str(task_ids)
        }

        return self.request_data(api_name, api_path, req_param)

    def backup_task_delete_versions(self, task_id: int, versions_ids: list[int]) -> dict[str, object]:
        """
        Delete the specified versions from a task.

            Warning: This will remove the specified versions from the NAS. The corresponding versions data will not be preserved after this operation.

            Parameters
            ----------
            task_id : int
                Task ID from which to delete the versions.

            versions_ids : list[int]
                List of version IDs to delete.

            Returns
            -------
            dict[str, object]
                Dictionary containing the result of the operation.

            Examples
            --------
            ```json
            {
                "success": true
            }
            ```
        """
        api_name = 'SYNO.ActiveBackup.Version'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'delete',
            'task_id': task_id,
            'version_ids': str(versions_ids)
        }

        return self.request_data(api_name, api_path, req_param)
    # ------------------------------------------------------------------
    # SYNO.ActiveBackup.Inventory, RestoreVM and AEM.Version.
    # These three namespaces of the same package were not covered. The
    # Inventory list already exists as list_vm_hypervisor and is not
    # duplicated here. Parameters are forwarded unchanged because the
    # package does not document them; the DSM interface shows the names.
    # ------------------------------------------------------------------

    INVENTORY = 'SYNO.ActiveBackup.Inventory'
    RESTORE_VM = 'SYNO.ActiveBackup.RestoreVM'
    AEM = 'SYNO.ActiveBackup.AEM.Version'

    def _ns_call(self,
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
            Namespace, for example ``SYNO.ActiveBackup.Inventory``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The raw namespace answer from DSM.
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

    def inventory_list_child(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the children of an inventory node.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The children of the inventory node.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'list_child',
                             post=False, **params)

    def inventory_list_node(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the inventory nodes.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The inventory nodes.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'list_node',
                             post=False, **params)

    def inventory_get_node_infos(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Read the details of the given nodes.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Details of the given inventory nodes.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_node_infos',
                             post=False, **params)

    def inventory_get_node_path(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Read the path of a node in the tree.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The node path in the inventory tree.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_node_path',
                             post=False, **params)

    def inventory_list_guest_node(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the guest machines under a node.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The guest machines under the node.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'list_guest_node',
                             post=False, **params)

    def inventory_get_server_info(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Information about a protected server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Information about the protected server.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_server_info',
                             post=False, **params)

    def inventory_get_server_cache(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the cached data of a protected server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cached data of the protected server.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_server_cache',
                             post=False, **params)

    def inventory_update_cache(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Refresh the cached information of a server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The refresh result for the server cache.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'update_cache',
                             post=True, **params)

    def inventory_get_host_interface(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the network interfaces seen on a host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The network interfaces seen on the host.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_host_interface',
                             post=False, **params)

    def inventory_check_identity(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Check the identity of a host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The host identity check result.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'check_identity',
                             post=True, **params)

    def inventory_check_iscsi(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Check the iSCSI connection of a host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The iSCSI connection check result.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'check_iscsi',
                             post=True, **params)

    def inventory_list_cluster_shared_volume(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        List the shared volumes of a cluster.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared volumes of the cluster.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'list_cluster_shared_volume',
                             post=False, **params)

    def inventory_create(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Add a host to the inventory.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new host details.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def inventory_update(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Change a host in the inventory.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the host.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def inventory_remove(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Remove a host from the inventory.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'remove',
                             post=True, **params)

    def inventory_test_connection(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Test the connection to a host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection test result to the host.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'test_connection',
                             post=True, **params)

    def inventory_create_check_job(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Start a check job on a host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check job details.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'create_check_job',
                             post=True, **params)

    def inventory_cancel_check_job(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Cancel a running check job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the check job.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'cancel_check_job',
                             post=True, **params)

    def inventory_get_check_status(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the status of a check job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check job status.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'get_check_status',
                             post=False, **params)

    def inventory_merge_auto_backup_rule(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Merge an automatic backup rule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The merge result for the automatic backup rule.
        """
        api_name = 'SYNO.ActiveBackup.Inventory'
        return self._ns_call(api_name, 'merge_auto_backup_rule',
                             post=True, **params)

    def restore_vm_list_latest_version(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Read the latest version available for the restorable items.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The latest version available for the restorable items.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'list_latest_version',
                             post=False, **params)

    def restore_vm_list_spec(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the settings a VM restore can use.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The settings a VM restore can use.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'list_spec',
                             post=False, **params)

    def restore_vm_default_name(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Read the name proposed for the restored VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The default name proposed for the restored VM.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'default_restore_name',
                             post=False, **params)

    def restore_vm_check_spec(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Check the settings of a VM restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The VM restore settings check result.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'check_spec',
                             post=True, **params)

    def restore_vm_check_vmm(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Check whether Virtual Machine Manager is available.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``vmmSupported`` and ``installed``
            say whether Virtual Machine Manager is available and
            ``dsmSupported`` whether DSM can run it.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'check_vmm',
                             post=False, **params)

    def restore_vm_restore(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Start the restore of a VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the VM restore.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'restore',
                             post=True, **params)

    def restore_vm_migrate(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Migrate a restored VM to another host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The migrate result for the restored VM.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'migrate',
                             post=True, **params)

    def restore_vm_create_image(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Create the disk image of a restored VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created VM disk image.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'create_image',
                             post=True, **params)

    def restore_vm_remove_image(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Remove the disk image of a restored VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the VM disk image.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'remove_image',
                             post=True, **params)

    def restore_vm_status_image(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Read the status of a disk image.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk image status.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'status_image',
                             post=False, **params)

    def restore_vm_get_vmm_meta(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Read the VMM metadata of a backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The VMM metadata of the backup.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'get_vmm_meta',
                             post=False, **params)

    def restore_vm_set_vmm_meta(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Write the VMM metadata of a backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'set_vmm_meta',
                             post=True, **params)

    def restore_vm_remove_vmm_meta(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Remove the VMM metadata of a backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'remove_vmm_meta',
                             post=True, **params)

    def restore_vm_check_support_tcmu(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check whether the TCMU driver is available.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``data`` is true when the TCMU driver is available.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'check_support_tcmu',
                             post=False, **params)

    def restore_vm_clone_enc_cmp_image(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Clone the image of an encrypted VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clone result for the encrypted VM image.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'clone_enc_cmp_image',
                             post=True, **params)

    def restore_vm_abe_verify(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Verify the backup of a restored VM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore backup verification result.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'abe_verify',
                             post=True, **params)

    def restore_vm_job_check(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Read the status of a VM restore job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'job_check',
                             post=True, **params)

    def restore_vm_abe_cancel(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Cancel the verification of a VM backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'abe_cancel',
                             post=True, **params)

    def restore_vm_get_available_mem(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Read the memory available for a VM restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``avaiable_mb`` is the memory
            available for a VM restore in MB (DSM spells it this way).
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'get_available_mem',
                             post=False, **params)

    def restore_vm_state_writable_fuse_path(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Read whether the mounted VM path can be written.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the mounted VM path is writable.
        """
        api_name = 'SYNO.ActiveBackup.RestoreVM'
        return self._ns_call(api_name, 'state_writable_fuse_path',
                             post=False, **params)

    def aem_list_entry(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the versions available for an agentless entry.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions available for the agentless entry.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'list_entry',
                             post=False, **params)

    def aem_cloud_list_entry(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the versions available in the cloud tier.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions available in the cloud tier.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'cloud_list_entry',
                             post=False, **params)

    def aem_download(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Start the download of an AEM version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the AEM version download.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'download',
                             post=True, **params)

    def aem_cloud_portal_download(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Start the download of a version from the cloud portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the cloud portal download.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'cloud_portal_download',
                             post=True, **params)

    def aem_cloud_get_os_info(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Operating system information for a cloud version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The operating system information for the cloud version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'cloud_get_os_info',
                             post=False, **params)

    def aem_cloud_db_verification(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Run the database verification of a cloud copy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The database verification result for the cloud copy.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'cloud_db_verification',
                             post=True, **params)

    def aem_download_meta(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Read the metadata of a downloadable version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The metadata of the downloadable version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'download_meta',
                             post=False, **params)

    def aem_pre_hook(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Run the pre-hook of an AEM job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pre-hook result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'pre_hook',
                             post=True, **params)

    def aem_post_hook(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Run the post-hook of an AEM job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The post-hook result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'post_hook',
                             post=True, **params)

    def aem_lock(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Lock a version so that retention cannot delete it.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the AEM version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'lock',
                             post=True, **params)

    def aem_rollback_copy_versions(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Roll back the copies of an AEM version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rollback result for the AEM version copies.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'rollback_copy_versions',
                             post=True, **params)

    def aem_get_detail(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Read the details of a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Details of the AEM version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'get_detail',
                             post=False, **params)

    def aem_create(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Create an AEM version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new AEM version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def aem_validate_external_storage(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check that the external storage is usable.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the external storage is usable.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'validate_external_storage',
                             post=True, **params)

    def aem_get_db_backup_info(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Read the database backup information of a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The database backup information of the version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'get_db_backup_info',
                             post=False, **params)

    def aem_get_volume_info(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Read the volume information of a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The volume information of the version.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'get_volume_info',
                             post=False, **params)

    def aem_get_apdb_result(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Read the result of the application database step.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The application database step result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'get_apdb_result',
                             post=False, **params)

    def aem_restore_entry(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Restore one entry of an AEM version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for the AEM version entry.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Version'
        return self._ns_call(api_name, 'restore_entry',
                             post=True, **params)

    # ------------------------------------------------------------------
    # SYNO.ActiveBackup.Agentless: physical servers backed up without an
    # agent. Same package as the rest of this class.
    # ------------------------------------------------------------------

    def agentless_test_connection(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Test the connection to a physical server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection test result for the physical server.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'test_connection',
                             post=True, **params)

    def agentless_test_task_settings(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Check the settings of an agentless task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'test_task_settings',
                             post=True, **params)

    def agentless_list_device_folder(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the folders of an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The folders of the agentless device.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'list_device_folder',
                             post=False, **params)

    def agentless_smb_list_remote_folder(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        List a remote folder over SMB.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remote folder contents over SMB.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'smb_list_remote_folder',
                             post=False, **params)

    def agentless_test_rsync_module_connection(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Test the connection to an rsync module.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rsync module connection test result.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'test_rsync_module_connection',
                             post=True, **params)

    def agentless_test_ssh_key(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Test the SSH key of an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SSH key test result.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'test_ssh_key',
                             post=True, **params)

    def agentless_upload_ssh_key(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Upload the SSH key used by an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SSH key upload result.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'upload_ssh_key',
                             post=True, **params)

    def agentless_remove_ssh_key_tmp_file(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Remove the temporary SSH key file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the temporary SSH key file.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'remove_ssh_key_tmp_file',
                             post=True, **params)

    def agentless_create_device(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Add an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new agentless device.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'create_device',
                             post=True, **params)

    def agentless_set_device(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Change an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the agentless device.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'set_device',
                             post=True, **params)

    def agentless_get_task_setting(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the settings of the agentless task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The agentless task settings.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'get_task_setting',
                             post=False, **params)

    def agentless_get_datapath_on_storage(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Read the data path on the storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The data path on the storage.
        """
        api_name = 'SYNO.ActiveBackup.Agentless'
        return self._ns_call(api_name, 'get_datapath_on_storage',
                             post=False, **params)

    # ------------------------------------------------------------------
    # SYNO.ActiveBackup.AEM: cluster AEM, attivita, installer degli agenti,
    # NFS, script e modelli di task. AEM.Version e sopra.
    # ------------------------------------------------------------------

    def aem_check_key(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Check that the key used to join the AEM site is valid.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AEM site key check result.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'check_key',
                             post=True, **params)

    def aem_check_leader_address(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Check that the leader address of the AEM site answers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AEM leader address check result.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'check_leader_address',
                             post=True, **params)

    def aem_join(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Join this NAS to an AEM site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The join result for the NAS on the AEM site.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'join',
                             post=True, **params)

    def aem_get_join_state(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Report whether the NAS has joined an AEM site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the NAS has joined an AEM site.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'get_join_state',
                             post=False, **params)

    def aem_get_info(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Read the AEM site the NAS belongs to.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``addr`` is the site address,
            ``role`` and ``status`` the role and state of the NAS in the site.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'get_info',
                             post=False, **params)

    def aem_leave(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Leave the AEM site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'leave',
                             post=True, **params)

    def aem_leave_by_leader(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Leave the AEM site when the leader asks for it.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'leave_by_leader',
                             post=True, **params)

    def aem_edit_connection(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Change the connection settings of the AEM site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the AEM site connection settings.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'edit_connection',
                             post=True, **params)

    def aem_rebuild_workload(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Rebuild the workload of a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rebuild result for the device workload.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'rebuild_workload',
                             post=True, **params)

    def aem_rebuild_version(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Rebuild one backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The rebuild result for the backup version.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'rebuild_version',
                             post=True, **params)

    def aem_get_timezone(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Read the time zone used by the AEM site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``tz_identifier`` is the time zone of
            the site.
        """
        api_name = 'SYNO.ActiveBackup.AEM'
        return self._ns_call(api_name, 'get_timezone',
                             post=False, **params)

    def aem_activity_backup_status(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the status of a running AEM backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` was an empty object on a machine with no AEM
            job running.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Activity'
        return self._ns_call(api_name, 'backup_status',
                             post=False, **params)

    def aem_activity_backup_result(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the result of an AEM backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AEM backup result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Activity'
        return self._ns_call(api_name, 'backup_result',
                             post=False, **params)

    def aem_activity_restore_result(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Read the result of an AEM restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AEM restore result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Activity'
        return self._ns_call(api_name, 'restore_result',
                             post=False, **params)

    def aem_activity_write_vmm_log(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Write an entry in the VMM log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The write result for the VMM log entry.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Activity'
        return self._ns_call(api_name, 'write_vmm_log',
                             post=True, **params)

    def aem_agent_installer_update(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Update the installer of the AEM agent.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the AEM agent installer.
        """
        api_name = 'SYNO.ActiveBackup.AEM.AgentInstaller'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def aem_nfs_check_state(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Check the state of the NFS export used by AEM.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The NFS export state check result.
        """
        api_name = 'SYNO.ActiveBackup.AEM.NFS'
        return self._ns_call(api_name, 'check_state',
                             post=False, **params)

    def aem_nfs_apply_state(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Apply the NFS export settings the AEM site asks for.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The apply result for the NFS export settings.
        """
        api_name = 'SYNO.ActiveBackup.AEM.NFS'
        return self._ns_call(api_name, 'apply_state',
                             post=True, **params)

    def aem_script_update(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Change an AEM script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the AEM script.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Script'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def aem_script_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Delete an AEM script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the AEM script.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Script'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def aem_script_prepare_file_for_join(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Prepare the file needed to join the cluster.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The ``pre_script_name`` and ``post_script_name`` for the cluster
            join.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Script'
        return self._ns_call(api_name, 'prepare_file_for_join',
                             post=True, **params)

    def aem_task_list_with_device(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the AEM tasks together with their devices.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AEM tasks with their devices.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Task'
        return self._ns_call(api_name, 'list_with_device',
                             post=False, **params)

    def aem_task_list_auto_backup_rule(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the auto backup rules of the AEM tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.AEM.Task'
        return self._ns_call(api_name, 'list_auto_backup_rule',
                             post=False, **params)

    def aem_task_template_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create an AEM task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new AEM task template.
        """
        api_name = 'SYNO.ActiveBackup.AEM.TaskTemplate'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def aem_task_template_update(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Change an AEM task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.AEM.TaskTemplate'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def aem_task_template_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete an AEM task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.AEM.TaskTemplate'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def aem_task_template_set_order(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Change the order of the AEM task templates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the AEM task template order.
        """
        api_name = 'SYNO.ActiveBackup.AEM.TaskTemplate'
        return self._ns_call(api_name, 'set_order',
                             post=True, **params)

    # ------------------------------------------------------------------
    # Resto di Active Backup for Business: attivazione, agenti, dispositivi,
    # log, panoramica, piani, report, ripristini, impostazioni, share,
    # storage, task, modelli, versioni, carichi di lavoro e wrapper di
    # dominio, file e LDAP. I metodi gia' presenti sopra non sono ripetuti.
    # ------------------------------------------------------------------

    def activation_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Read whether the package is activated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``activated`` says whether the
            package is licensed and ``serial_number`` the serial it is bound
            to.
        """
        api_name = 'SYNO.ActiveBackup.Activation'
        return self._ns_call(api_name, 'get',
                             post=False, **params)

    def activation_set(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Activate or deactivate the package.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The activate or deactivate result for the package.
        """
        api_name = 'SYNO.ActiveBackup.Activation'
        return self._ns_call(api_name, 'set',
                             post=True, **params)

    def agent_get_client_dl_link(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the download link of the Agent for end devices.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download link for the Agent for end devices.
        """
        api_name = 'SYNO.ActiveBackup.Agent'
        return self._ns_call(api_name, 'get_client_dl_link',
                             post=False, **params)

    def agent_get_creator_dl_link(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the download link of the Agent Creator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download link for the Agent Creator.
        """
        api_name = 'SYNO.ActiveBackup.Agent'
        return self._ns_call(api_name, 'get_creator_dl_link',
                             post=False, **params)

    def agent_device_list_nodes(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        List the device nodes an agent manages.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The device nodes the agent manages.
        """
        api_name = 'SYNO.ActiveBackup.Agent.Device'
        return self._ns_call(api_name, 'list_nodes',
                             post=False, **params)

    def agent_device_update_agent(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Update the agent on a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Agent.Device'
        return self._ns_call(api_name, 'update_agent',
                             post=True, **params)

    def agent_device_upgrade(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Upgrade the agent on a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade result for the agent on the device.
        """
        api_name = 'SYNO.ActiveBackup.Agent.Device'
        return self._ns_call(api_name, 'upgrade',
                             post=True, **params)

    def agent_device_duplicate_workload(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Duplicate the workload of an agent device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The duplicate result for the agent device workload.
        """
        api_name = 'SYNO.ActiveBackup.Agent.Device'
        return self._ns_call(api_name, 'duplicate_workload',
                             post=True, **params)

    def agent_device_set_update_policy(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Change when the agent on a device updates itself.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the agent update policy.
        """
        api_name = 'SYNO.ActiveBackup.Agent.Device'
        return self._ns_call(api_name, 'set_update_policy',
                             post=True, **params)

    def delegation_create_or_update(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Grant or change a delegation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delegation details.
        """
        api_name = 'SYNO.ActiveBackup.Delegation'
        return self._ns_call(api_name, 'create_or_update',
                             post=True, **params)

    def delegation_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the delegations.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``users`` lists the delegations and
            ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Delegation'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def delegation_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Revoke a delegation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result for the delegation.
        """
        api_name = 'SYNO.ActiveBackup.Delegation'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def device_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the protected devices.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``devices`` lists the protected
            devices, ``total`` counts them and ``total_devices_of_backup_type``
            the ones of the requested backup type.
        """
        api_name = 'SYNO.ActiveBackup.Device'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def device_remove(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Remove a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the device.
        """
        api_name = 'SYNO.ActiveBackup.Device'
        return self._ns_call(api_name, 'remove',
                             post=True, **params)

    def device_list_restorable_version(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the versions of a device that can be restored.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions of the device that can be restored.
        """
        api_name = 'SYNO.ActiveBackup.Device'
        return self._ns_call(api_name, 'list_restorable_version',
                             post=False, **params)

    def device_list_tasks(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the tasks of a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The tasks of the device.
        """
        api_name = 'SYNO.ActiveBackup.Device'
        return self._ns_call(api_name, 'list_tasks',
                             post=False, **params)

    def device_set_credential(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Change the credentials of a device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the device credentials.
        """
        api_name = 'SYNO.ActiveBackup.Device'
        return self._ns_call(api_name, 'set_credential',
                             post=True, **params)

    def general_fsync(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Force the general information to disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The flush result for the general information to disk.
        """
        api_name = 'SYNO.ActiveBackup.General'
        return self._ns_call(api_name, 'fsync',
                             post=True, **params)

    def general_get_sys_mem_info(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Read how much memory the package is using.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``sysMemInfo`` holds ``free``,
            ``total`` and ``used`` memory in bytes.
        """
        api_name = 'SYNO.ActiveBackup.General'
        return self._ns_call(api_name, 'get_sys_mem_info',
                             post=False, **params)

    def general_is_syno_internal(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Report whether the machine is a Synology internal host.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``is_internal`` is 1 on a Synology
            internal host and 0 otherwise.
        """
        api_name = 'SYNO.ActiveBackup.General'
        return self._ns_call(api_name, 'is_syno_internal',
                             post=False, **params)

    def log_list_log(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the package logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``logs`` lists the log entries and
            ``count`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'list_log',
                             post=False, **params)

    def log_list_result(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the task results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``results`` lists the task results
            and ``count`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'list_result',
                             post=False, **params)

    def log_clear(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Clear the logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'clear',
                             post=True, **params)

    def log_list_result_detail(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Read the details of a task result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``result_detail_list`` lists the
            details and ``count`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'list_result_detail',
                             post=False, **params)

    def log_set_info(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Change the log settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'set_info',
                             post=True, **params)

    def log_set_send_log_setting(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Change where the logs are sent.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'set_send_log_setting',
                             post=True, **params)

    def log_get_info(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Read the log settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``retention_policy`` holds
            ``retention_days`` and ``retention_counts`` and
            ``send_log_setting`` where the logs are sent.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'get_info',
                             post=False, **params)

    def log_upload_cert(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Upload the certificate used to send the logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the log certificate.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'upload_cert',
                             post=True, **params)

    def log_send_test_log(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Send a test log to the configured server.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'send_test_log',
                             post=True, **params)

    def log_download(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Start the download of a log archive.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log archive download details.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'download',
                             post=False, **params)

    def log_check_progress(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Read the progress of the log download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log download progress.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'check_progress',
                             post=False, **params)

    def log_cancel_download(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Cancel the log download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the log download.
        """
        api_name = 'SYNO.ActiveBackup.Log'
        return self._ns_call(api_name, 'cancel_download',
                             post=True, **params)

    def overview_list_device_last_backup(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Read when each device was last backed up.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``device_list`` holds the last backup
            of each device and ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        return self._ns_call(api_name, 'list_device_last_backup',
                             post=False, **params)

    def overview_list_activity(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the recent activity.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``activity_list`` lists the recent
            activity and ``total`` counts it.
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        return self._ns_call(api_name, 'list_activity',
                             post=False, **params)

    def overview_list_device_transfer_size(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Read the transferred size for each device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The transferred size for each device.
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        return self._ns_call(api_name, 'list_device_transfer_size',
                             post=False, **params)

    def overview_list_type_transfer_size(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Read the transferred size for each backup type.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The transferred size for each backup type.
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        return self._ns_call(api_name, 'list_type_transfer_size',
                             post=False, **params)

    def overview_list_result_status_summary(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Count the task results by status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The count of task results by status.
        """
        api_name = 'SYNO.ActiveBackup.Overview'
        return self._ns_call(api_name, 'list_result_status_summary',
                             post=False, **params)

    def plan_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Read one backup plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup plan.
        """
        api_name = 'SYNO.ActiveBackup.Plan'
        return self._ns_call(api_name, 'get',
                             post=False, **params)

    def plan_list(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        List the backup plans.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null on a machine with no plans.
        """
        api_name = 'SYNO.ActiveBackup.Plan'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def plan_create(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a backup plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new backup plan.
        """
        api_name = 'SYNO.ActiveBackup.Plan'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def plan_update(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Change a backup plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the backup plan.
        """
        api_name = 'SYNO.ActiveBackup.Plan'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def plan_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a backup plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the backup plan.
        """
        api_name = 'SYNO.ActiveBackup.Plan'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def report_create(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Create a report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new report.
        """
        api_name = 'SYNO.ActiveBackup.Report'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def report_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the reports.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``reports`` lists the reports and
            ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Report'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def report_delete(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Delete a report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the report.
        """
        api_name = 'SYNO.ActiveBackup.Report'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def report_config_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Read the report schedule settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``configs`` holds the report
            schedule: ``run_hour``, ``run_min``, ``repeat_type``, ``interval``,
            ``email`` and the other fields of the form.
        """
        api_name = 'SYNO.ActiveBackup.ReportConfig'
        return self._ns_call(api_name, 'get',
                             post=False, **params)

    def report_config_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Change the report schedule settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.ReportConfig'
        return self._ns_call(api_name, 'set',
                             post=True, **params)

    def report_get_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Read one generated report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The generated report.
        """
        api_name = 'SYNO.ActiveBackup.ReportGet'
        return self._ns_call(api_name, 'get',
                             post=False, **params)

    def restore_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the restores.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``restore_infos`` lists the restores
            and ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def restore_status(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Read the status of a restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore status.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'status',
                             post=False, **params)

    def restore_stop(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Stop a restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'stop',
                             post=True, **params)

    def restore_clear(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Clear the finished restores from the list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result for the finished restores.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'clear',
                             post=True, **params)

    def restore_pause(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Pause a restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pause result for the restore.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'pause',
                             post=True, **params)

    def restore_resume(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Resume a paused restore.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The resume result for the restore.
        """
        api_name = 'SYNO.ActiveBackup.Restore'
        return self._ns_call(api_name, 'resume',
                             post=True, **params)

    def setting_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Read the package settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``settings`` lists the current values
            and ``cert_info`` the package and DSM certificates.
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def setting_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Change a package setting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the package setting.
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        return self._ns_call(api_name, 'set',
                             post=True, **params)

    def setting_get_phys_memsize(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Read the physical memory size seen by the package.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``memory_size`` is the physical
            memory size in MB.
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        return self._ns_call(api_name, 'get_phys_memsize',
                             post=False, **params)

    def setting_renew_certificate(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Renew the certificate used by the package.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Setting'
        return self._ns_call(api_name, 'renew_certificate',
                             post=True, **params)

    def share_list_storage(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the storages of the shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``storages`` lists the storages of
            the shared folders.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'list_storage',
                             post=False, **params)

    def share_list_volume(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the volumes of the shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``volumes`` lists the volumes of the
            shared folders.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'list_volume',
                             post=False, **params)

    def share_list_file(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the files of the shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files of the shared folders.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'list_file',
                             post=False, **params)

    def share_list(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        List the shared folders used for backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``shares`` lists the shared folders
            and ``default_share`` names the default one.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def share_list_encrypted(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the encrypted shared folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``shares`` lists the encrypted shared
            folders.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'list_encrypted',
                             post=False, **params)

    def share_check_file(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Check the files of a shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``error_files`` lists the files that
            failed the check and is empty when all is well.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'check_file',
                             post=False, **params)

    def share_create_fs_dir(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Create a folder in the shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new folder in the shared folder.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'create_fs_dir',
                             post=True, **params)

    def share_relink(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Relink the backup shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The relink result for the backup shared folder.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'relink',
                             post=True, **params)

    def share_remove(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Remove a shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the shared folder.
        """
        api_name = 'SYNO.ActiveBackup.Share'
        return self._ns_call(api_name, 'remove',
                             post=True, **params)

    def storage_verify(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Check the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup storage check result.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'verify',
                             post=True, **params)

    def storage_unmount(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Unmount the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unmount result for the backup storage.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'unmount',
                             post=True, **params)

    def storage_check_mount(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Check whether the backup storage is mounted.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the backup storage is mounted.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'check_mount',
                             post=False, **params)

    def storage_upload_private_key(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Upload the private key of the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The private key upload result.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'upload_private_key',
                             post=True, **params)

    def storage_download_private_key(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Download the private key of the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The private key download result.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'download_private_key',
                             post=False, **params)

    def storage_automount_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Read the automount settings of the storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The automount settings.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'automount_get',
                             post=False, **params)

    def storage_automount_list_location(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        List the locations where the storage can be mounted.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mount locations with ``location`` and ``status``.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'automount_list_location',
                             post=False, **params)

    def storage_list_dsm_share(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the DSM shared folders offered as storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The DSM shared folders offered as storage.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'list_dsm_share',
                             post=False, **params)

    def storage_mount_dsm_enc_share(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Mount the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mount result for the backup storage.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'mount_dsm_enc_share',
                             post=True, **params)

    def storage_check_dsm_share_mount(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check whether a DSM share is mounted.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the DSM share is mounted.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'check_dsm_share_mount',
                             post=True, **params)

    def storage_umount_dsm_enc_share(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Unmount the backup storage.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unmount result for the backup storage.
        """
        api_name = 'SYNO.ActiveBackup.Storage'
        return self._ns_call(api_name, 'umount_dsm_enc_share',
                             post=True, **params)

    def task_list(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        List the backup tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``tasks`` lists the tasks and the
            ``has_*`` flags say which backup types have devices.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def task_list_with_device(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the backup tasks together with their devices.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``tasks`` lists the tasks,
            ``cms_info`` describes the CMS state and ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'list_with_device',
                             post=False, **params)

    def task_create_vm_check(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Check whether a VM task can be created.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``check_list`` and ``aem_check_list``
            list the checks to pass before creating a VM task; empty means
            ready.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'create_vm_check',
                             post=True, **params)

    def task_list_vm_check(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the checks of the VM tasks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The VM task checks.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'list_vm_check',
                             post=False, **params)

    def task_vm_check_cancel(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Cancel a VM task check.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'vm_check_cancel',
                             post=True, **params)

    def task_create_vm(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Create a backup task for virtual machines.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new VM backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'create_vm',
                             post=True, **params)

    def task_create_agent(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Create a backup task for a device with the agent.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new agent backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'create_agent',
                             post=True, **params)

    def task_create_agentless(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Create a backup task for an agentless device.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new agentless backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'create_agentless',
                             post=True, **params)

    def task_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Change a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'set',
                             post=True, **params)

    def task_backup(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Start a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'backup',
                             post=True, **params)

    def task_remove(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Remove a backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'remove',
                             post=True, **params)

    def task_cancel(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Cancel a running backup task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the backup task.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'cancel',
                             post=True, **params)

    def task_cancel_waiting_backup(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Cancel the backups waiting to start.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'cancel_waiting_backup',
                             post=True, **params)

    def task_get_default_task_name(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Read the default name proposed for a task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The default task name.
        """
        api_name = 'SYNO.ActiveBackup.Task'
        return self._ns_call(api_name, 'get_default_task_name',
                             post=False, **params)

    def task_template_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the task templates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``template_list`` lists the templates
            and ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def task_template_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create a task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new task template.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def task_template_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Change a task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'set',
                             post=True, **params)

    def task_template_set_priority(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Change the priority of the task templates.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'set_priority',
                             post=True, **params)

    def task_template_remove(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Remove a task template.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the task template.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'remove',
                             post=True, **params)

    def task_template_translate_target_id(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Translate a target id into the ids the templates use.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The translated target ids.
        """
        api_name = 'SYNO.ActiveBackup.TaskTemplate'
        return self._ns_call(api_name, 'translate_target_id',
                             post=True, **params)

    def user_group_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the users and groups that can be delegated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``users_groups`` lists users and
            groups and ``total`` counts them.
        """
        api_name = 'SYNO.ActiveBackup.UserGroup'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def user_group_list_admin(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the administrators.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``users`` and ``groups`` list the
            administrators.
        """
        api_name = 'SYNO.ActiveBackup.UserGroup'
        return self._ns_call(api_name, 'list_admin',
                             post=False, **params)

    def version_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the backup versions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup versions.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def version_list_node(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the versions of a node.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions of the node.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'list_node',
                             post=False, **params)

    def version_restore(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Restore a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the version restore.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'restore',
                             post=True, **params)

    def version_lock(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Lock the backup version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the backup version.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'lock',
                             post=True, **params)

    def version_download(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Start the download of a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The version download details.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'download',
                             post=False, **params)

    def version_delete(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Delete a version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the version.
        """
        api_name = 'SYNO.ActiveBackup.Version'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def workload_create(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Create a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new workload.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'create',
                             post=True, **params)

    def workload_update(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Change a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'update',
                             post=True, **params)

    def workload_delete(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Delete a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'delete',
                             post=True, **params)

    def workload_backup(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Start the backup of a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'backup',
                             post=True, **params)

    def workload_cancel(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Cancel the backup of a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'cancel',
                             post=True, **params)

    def workload_cancel_by_activity_uid(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Cancel a workload backup by activity id.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'cancel_by_activity_uid',
                             post=True, **params)

    def workload_cancel_then_delete(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Cancel the backup of a workload and then delete it.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the workload and deleted.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'cancel_then_delete',
                             post=True, **params)

    def workload_delete_without_dedup(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Delete a workload without touching its deduplicated data.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'delete_without_dedup',
                             post=True, **params)

    def workload_get_status(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Read the status of a workload.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. ``data`` is null when the call succeeds.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'get_status',
                             post=False, **params)

    def workload_get_plan(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Read the plan a workload belongs to.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The plan the workload belongs to.
        """
        api_name = 'SYNO.ActiveBackup.Workload'
        return self._ns_call(api_name, 'get_plan',
                             post=False, **params)

    def wrapper_domain_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Read the domain settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``enable_domain`` says whether the
            domain is joined.
        """
        api_name = 'SYNO.ActiveBackup.Wrapper.Domain'
        return self._ns_call(api_name, 'get',
                             post=False, **params)

    def wrapper_domain_test_dc(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Test the connection to the domain controller.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``test_join_success`` says whether
            the domain controller answered.
        """
        api_name = 'SYNO.ActiveBackup.Wrapper.Domain'
        return self._ns_call(api_name, 'test_dc',
                             post=True, **params)

    def wrapper_domain_get_domain_list(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the domains.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``domain_list`` lists the domains.
        """
        api_name = 'SYNO.ActiveBackup.Wrapper.Domain'
        return self._ns_call(api_name, 'get_domain_list',
                             post=False, **params)

    def wrapper_file_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the files of the wrapper.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The wrapper files.
        """
        api_name = 'SYNO.ActiveBackup.Wrapper.File'
        return self._ns_call(api_name, 'list',
                             post=False, **params)

    def wrapper_ldap_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Read the LDAP settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, the LDAP settings: ``host``,
            ``base_dn``, ``profile``, ``encryption`` and the flags of the
            connection.
        """
        api_name = 'SYNO.ActiveBackup.Wrapper.LDAP'
        return self._ns_call(api_name, 'get',
                             post=False, **params)
