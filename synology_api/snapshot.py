"""
Snapshot Replication API wrapper for Synology DSM.

This module provides a class to interact with the Synology Snapshot Replication APIs.
The implementation is based on network inspection, as there is no official documentation.
"""

from __future__ import annotations
from typing import Optional
from . import base_api
import json


class Snapshot(base_api.BaseApi):
    """
    Class for interacting with Snapshot Replication APIs.

    This class implements APIs to manage snapshots.
    There is no documentation for these APIs, so the implementation is based on network inspection.

    Methods
    -------
    Getters:
        - Get all share/LUN snapshots
        - Get all replications
        - Get all LUNs

    Setters:
        - Set snapshot attributes

    Actions:
        - Create share/LUN snapshot (WORM support only for share snaps ATM)
        - Delete share/LUN snapshot
        - Sync replication

    Examples
    --------
    List snapshots for a share/LUN:
    ```python
    from synology_api import snapshot
    ss = snapshot.Snapshot('IP', 'PORT', 'USER', 'PASSWORD')

    resp_share = ss.list_snapshots('share_name')
    resp_lun = ss.list_snapshots_lun('src_lun_uuid')

    print(resp_share, resp_lun)
    ```

    Create a snapshot for a share/LUN:
    ```python
    resp_share = ss.create_snapshot('share_name')
    resp_lun = create_snapshot_lun('lun_id')

    print(resp_share, resp_lun)
    ```

    Delete snapshots for a share:
    ```python
    resp_share = ss.delete_snapshots('share_name', ['snapshot_name'])
    resp_lun = ss.delete_snapshots_lun(['snapshot_uuid'])

    print(resp_share, resp_lun)
    ```

    Set attributes for a snapshot:
    ```python
    resp = ss.set_snapshot_attr('share_name', 'snapshot_name', description='new description', lock=True)
    print(resp)
    ```
    """

    def list_snapshots(
        self,
        share_name: str,
        attribute_filter: list[str] = [],
        additional_attribute: list[str] = [],
        offset: int = 0,
        limit: int = -1
    ) -> dict[str, object]:
        """
        List snapshots for a share.

        Parameters
        ----------
        share_name : str
            Name of the share to list snapshots for.
        attribute_filter : list[str], optional
            List of attributes filter to apply. Defaults to `[]` (no filter).
            Each attribute filter is a string in the format of `"attr==value"` or `"attr=value"` and optionally prefixed with `!` to negate the filter.
            The following are examples of valid attribute filters:
                - `["!hide==true", "desc==abc"]` -> hide is not true and desc is exactly abc.
                - `["desc=abc"]` -> desc has abc in it.
        additional_attribute : list[str], optional
            List of snapshot attributes whose values are included in the response. Defaults to `[]` (only time is returned).
            Note that not all attributes are available via API. The following are confirmed to work:
                - `"desc"`
                - `"lock"`
                - `"worm_lock"`
                - `"schedule_snapshot"`
        offset : int, optional
            Offset to start listing from. Defaults to `0`.
        limit : int, optional
            Number of snapshots to return. Defaults to `-1` (all).

        Returns
        -------
        dict[str, object]
            The snapshots of the share under ``data['snapshots']`` with
            ``total``.

        Examples
        --------
        ```json
        {
            "data": {
                "snapshots": [
                    {
                        "desc": "",
                        "lock": true,
                        "schedule_snapshot": false,
                        "time": "GMT+09-2023.09.11-23.23.40",
                        "worm_lock": true,
                        "worm_lock_begin": "1694442321",
                        "worm_lock_day": "1",
                        "worm_lock_end": "1694528721"
                    }
                ],
                "total": 1
            },
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.Share.Snapshot'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '2',
            'method': 'list',
            'name': share_name,
            'filter': json.dumps({"attr": attribute_filter}),
            'additional': json.dumps(additional_attribute),
            'offset': offset,
            'limit': limit
        }

        return self.request_data(api_name, api_path, req_param)

    # This could be moved to a different class, but as we are only using 2 methods,
    # we can keep it here until we have a more complete implementation for SYNO.Core.ISCSI
    def list_snapshots_lun(
        self,
        src_lun_uuid: str,
        additional: list[str] = ["locked_app_keys", "is_worm_locked"]
    ) -> dict[str, object]:
        """
        List snapshots for a LUN.

        Parameters
        ----------
        src_lun_uuid : str
            UUID of the source LUN to list snapshots for.
        additional : list[str], optional
            Additional fields to retrieve. Specify `[]` to get only basic information.
            Defaults to `["locked_app_keys", "is_worm_locked"]`
            Possible values:
            - `"locked_app_keys"` -> If snapshot is preserved by the system, the locking package key will be returned.
            - `"is_worm_locked"` -> Whether the snapshot is locked by WORM.

        Returns
        -------
        dict[str, object]
            Dictionary containing the LUN snapshots information.

        Examples
        --------
        ```json
        {
            "data": {
                "count": 2,
                "snapshots": [
                    {
                        "create_time": 1742739365,
                        "description": "test",
                        "is_app_consistent": false,
                        "is_user_locked": true,
                        "is_worm_locked": false,
                        "locked_app_keys": [],
                        "mapped_size": 0,
                        "name": "SnapShot-1",
                        "parent_lun_id": 6,
                        "parent_uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                        "root_path": "/volume2",
                        "snapshot_id": 1,
                        "snapshot_time": 1742739365,
                        "status": "Healthy",
                        "taken_by": "user",
                        "total_size": 1073741824,
                        "type": 2,
                        "uuid": "fb388ec7-f23a-4011-8d24-08ad9b1fef34",
                        "version": "d4236543-510f-4269-ae73-7bc789aaa763",
                        "worm_lock_day": "0"
                    },
                    {
                        "create_time": 1742833700,
                        "description": "Snapshot taken by [Synology API]",
                        "is_app_consistent": false,
                        "is_user_locked": false,
                        "is_worm_locked": false,
                        "locked_app_keys": [
                            "SnapshotReplication-synodr-657f3c72-f357-400d-96df-bb8ae4e5051f"
                        ],
                        "mapped_size": 0,
                        "name": "SnapShot-2",
                        "parent_lun_id": 6,
                        "parent_uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                        "root_path": "/volume2",
                        "snapshot_id": 2,
                        "snapshot_time": 1742833700,
                        "status": "Healthy",
                        "taken_by": "user",
                        "total_size": 1073741824,
                        "type": 2,
                        "uuid": "e981770c-f56d-4cb2-b7a7-4c4b11ba8eaa",
                        "version": "58ee3b1a-192d-46fe-9cf3-0960e2a8670b",
                        "worm_lock_day": "0"
                    }
                ]
            },
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.ISCSI.LUN'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            "version": '1',
            "method": "list_snapshot",
            "src_lun_uuid": src_lun_uuid,
            "additional": json.dumps(additional)
        }

        return self.request_data(api_name, api_path, req_param)

    def list_luns(
        self,
        types: list[str] = [
            "BLOCK",
            "FILE",
            "THIN",
            "ADV",
            "SINK",
            "CINDER",
            "CINDER_BLUN",
            "CINDER_BLUN_THICK",
            "BLUN",
            "BLUN_THICK",
            "BLUN_SINK",
            "BLUN_THICK_SINK",
        ],
        additional_info: list[str] = [
            "is_action_locked",
            "is_mapped",
            "extent_size",
            "allocated_size",
            "status",
            "allow_bkpobj",
            "flashcache_status",
            "family_config",
            "snapshot_info",
        ]
    ) -> dict[str, object]:
        """
        List available LUNs.

        Parameters
        ----------
        types : list[str], optional
            Type of LUNS to retrieve.
            Defaults to `[ "BLOCK", "FILE", "THIN", "ADV", "SINK", "CINDER", "CINDER_BLUN", "CINDER_BLUN_THICK", "BLUN", "BLUN_THICK", "BLUN_SINK", "BLUN_THICK_SINK" ]`.
            Possible values:
            - `"BLOCK"`
            - `"FILE"`
            - `"THIN"`
            - `"ADV"`
            - `"SINK"`
            - `"CINDER"`
            - `"CINDER_BLUN"`
            - `"CINDER_BLUN_THICK"`
            - `"BLUN"`
            - `"BLUN_THICK"`
            - `"BLUN_SINK"`
            - `"BLUN_THICK_SINK"`
        additional_info : list[str], optional
            Additional LUN information to include in the response. Specify `[]` to get only basic information.
            Defaults to `[ "is_action_locked", "is_mapped", "extent_size", "allocated_size", "status", "allow_bkpobj", "flashcache_status", "family_config", "snapshot_info" ]`.
            Possible values:
            - `"is_action_locked"`
            - `"is_mapped"`
            - `"extent_size"`
            - `"allocated_size"`
            - `"status"`
            - `"allow_bkpobj"`
            - `"flashcache_status"`
            - `"family_config"`
            - `"snapshot_info"`

        Returns
        -------
        dict[str, object]
            A dictionary containing a list of LUNs present in the system.

        Examples
        --------
        ```json
        {
            "data": {
                "luns": [
                    {
                        "allocated_size": 0,
                        "block_size": 512,
                        "create_from": "",
                        "description": "",
                        "dev_attribs": [
                            {
                                "dev_attrib": "emulate_3pc",
                                "enable": 1
                            },
                            {
                                "dev_attrib": "emulate_tpws",
                                "enable": 1
                            },
                            {
                                "dev_attrib": "emulate_caw",
                                "enable": 1
                            },
                            {
                                "dev_attrib": "emulate_tpu",
                                "enable": 1
                            },
                            {
                                "dev_attrib": "emulate_fua_write",
                                "enable": 0
                            },
                            {
                                "dev_attrib": "emulate_sync_cache",
                                "enable": 0
                            },
                            {
                                "dev_attrib": "can_snapshot",
                                "enable": 1
                            }
                        ],
                        "dev_attribs_bitmap": 31,
                        "dev_config": "",
                        "dev_qos": {
                            "dev_limit": 0,
                            "dev_reservation": 0,
                            "dev_weight": 0,
                            "iops_enable": 0
                        },
                        "direct_io_pattern": 0,
                        "extent_size": 0,
                        "family_config": {
                            "parent_lun_name": "",
                            "parent_lun_uuid": "",
                            "parent_snapshot_time": 0,
                            "parent_snapshot_uuid": ""
                        },
                        "flashcache_id": -1,
                        "flashcache_status": "no_cache",
                        "is_action_locked": false,
                        "is_mapped": true,
                        "location": "/volume2",
                        "lun_id": 6,
                        "name": "LUN-1",
                        "restored_time": 0,
                        "retention": null,
                        "scheduled_task": [
                            {
                                "general": {
                                    "snap_rotate": true,
                                    "snap_type": "app",
                                    "task_enabled": false,
                                    "task_name": "Task LUN-1",
                                    "tid": -1,
                                    "uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
                                },
                                "schedule": {
                                    "date": "2025/3/24",
                                    "date_type": 0,
                                    "hour": 0,
                                    "last_work_hour": 0,
                                    "min": 0,
                                    "monthly_week": [],
                                    "next_trigger_time": "",
                                    "repeat": 0,
                                    "repeat_hour": 0,
                                    "repeat_hour_store_config": null,
                                    "repeat_min": 0,
                                    "repeat_min_store_config": null,
                                    "week_name": "0,1,2,3,4,5,6"
                                }
                            }
                        ],
                        "size": 1073741824,
                        "snapshots": [
                            {
                                "create_time": 1742739365,
                                "description": "test",
                                "is_app_consistent": false,
                                "is_user_locked": true,
                                "mapped_size": 0,
                                "name": "SnapShot-1",
                                "parent_lun_id": 6,
                                "parent_uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                "root_path": "/volume2",
                                "snapshot_id": 1,
                                "snapshot_time": 1742739365,
                                "status": {
                                    "progress": {
                                        "percent": -1,
                                        "step": "waiting"
                                    },
                                    "type": "Healthy"
                                },
                                "taken_by": "user",
                                "total_size": 1073741824,
                                "type": 2,
                                "uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                "version": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
                            }
                        ],
                        "status": "normal",
                        "type": 263,
                        "type_str": "BLUN",
                        "uuid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                        "vpd_unit_sn": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
                    }
                ]
            },
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.ISCSI.LUN'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            'version': '1',
            'method': 'list',
            'types': json.dumps(types),
            'additional': json.dumps(additional_info)
        }

        return self.request_data(api_name, api_path, req_param)

    def list_replication_plans(
        self,
        additional_info: list[str] = [
            "sync_policy",
            "sync_report",
            "main_site_info",
            "dr_site_info",
            "can_do",
            "op_info",
            "last_op_info",
            "topology",
            "testfailover_info",
            "retention_lock_report"
        ]
    ) -> dict[str, object]:
        """
        List replication plans.

        Parameters
        ----------
        additional_info : list[str], optional
            List of additional information to include in the response. Specify `[]` to get only basic information.
            Defaults to `["sync_policy", "sync_report", "main_site_info", "dr_site_info", "can_do", "op_info", "last_op_info", "topology", "testfailover_info", "retention_lock_report"]`.
            Possible values:
                - `"sync_policy"` -> Information about the sync policy as schedule, retention, lock, etc.
                - `"sync_report"` -> Information about the previous runs and their results / error count.
                - `"main_site_info"` -> Information about the main site.
                - `"dr_site_info"` -> Information about the destination site.
                - `"can_do"` -> Information about the actions that can be performed on the replication plan.
                - `"op_info"` -> Information about the current operation (restoring / syncing / etc.).
                - `"last_op_info"` -> Information about the last operation.
                - `"topology"` -> Information about the replication topology (main / dr site & plan information).
                - `"testfailover_info"` -> Information about the previous test failover operation.
                - `"retention_lock_report"` -> Information about the first / last snapshot.

        Returns
        -------
        dict[str, object]
            The replication plans under ``data['plans']``.

        Examples
        --------
        ```json
        {
            "data": {
                "plans": [{
                    "additional": {
                        "can_do": {
                            "can_cleanup_testfailover": false,
                            "can_delete": true,
                            "can_edit": true,
                            "can_export": false,
                            "can_failover": false,
                            "can_import": false,
                            "can_switchover": true,
                            "can_sync": true,
                            "can_testfailover": true,
                            "candidate_reprotect_new_mainsite": null
                        },
                        "dr_site_info": {
                            "hostname": "hostname",
                            "node_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                            "op_info": {
                                "op_progress": {
                                    "percentage": -1
                                },
                                "op_status": 1
                            },
                            "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                            "role": 2,
                            "status": 1,
                            "target_id": "api-1",
                            "target_name": "api-1"
                        },
                        "last_op_info": {
                            "err_code": 0,
                            "is_success": true,
                            "op_status": 16,
                            "update_time": 1742739562
                        },
                        "main_site_info": {
                            "hostname": "hostname",
                            "node_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                            "op_info": {
                                "op_progress": {
                                    "percentage": -1
                                },
                                "op_status": 1
                            },
                            "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                            "role": 1,
                            "status": 1,
                            "target_id": "api",
                            "target_name": "api"
                        },
                        "op_info": {
                            "op_progress": {
                                "percentage": -1
                            },
                            "op_status": 1
                        },
                        "retention_lock_report": {
                            "first_snapshot": "GMT+01-2025.03.23-15.17.39",
                            "last_snapshot": "GMT+01-2025.03.23-15.18.46",
                            "retain_first": false
                        },
                        "sync_policy": {
                            "enabled": true,
                            "is_app_aware": false,
                            "is_send_encrypted": false,
                            "is_sync_local_snapshots": false,
                            "mode": 2,
                            "next_trigger_time": 1742770800,
                            "notify_time_in_min": 720,
                            "readable_next_trigger_time": "Mon Mar 24 00:00:00 2025",
                            "schedule": {
                                "date_type": 0,
                                "hour": 0,
                                "last_work_hour": 0,
                                "min": 0,
                                "repeat_hour": 0,
                                "repeat_min": 0,
                                "week_name": "0,1,2,3,4,5,6"
                            },
                            "sync_window": {
                                "enabled": false,
                                "window": [
                                    16777215,
                                    16777215,
                                    16777215,
                                    16777215,
                                    16777215,
                                    16777215,
                                    16777215
                                ]
                            },
                            "worm_lock_day": 7,
                            "worm_lock_enable": false,
                            "worm_lock_notify_time": 0
                        },
                        "sync_report": {
                            "fail_sync_count": 0,
                            "recent_records": [
                                {
                                    "begin_time": 1742739460,
                                    "current_speed": 0,
                                    "data_size_byte": 750513392,
                                    "dr_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "elapsed_time": 37,
                                    "extra": {
                                        "site_task": {
                                            "site_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                            "task_op": 2
                                        }
                                    },
                                    "finish_time": 1742739497,
                                    "is_done": true,
                                    "is_stopped": false,
                                    "is_success": true,
                                    "main_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "readable_begin_time": "Sun Mar 23 15:17:40 2025",
                                    "readable_finish_time": "Sun Mar 23 15:18:17 2025",
                                    "snapshot_version": "GMT+01-2025.03.23-15.17.39",
                                    "sync_size_byte": 750513392,
                                    "total_size_byte": 750513392,
                                    "update_time": 1742739497,
                                    "version": 3
                                },
                                {
                                    "begin_time": 1742739528,
                                    "current_speed": 0,
                                    "data_size_byte": 8210,
                                    "dr_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "elapsed_time": 28,
                                    "extra": {
                                        "site_task": {
                                            "site_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                            "task_op": 2
                                        }
                                    },
                                    "finish_time": 1742739556,
                                    "is_done": true,
                                    "is_stopped": false,
                                    "is_success": true,
                                    "main_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "readable_begin_time": "Sun Mar 23 15:18:48 2025",
                                    "readable_finish_time": "Sun Mar 23 15:19:16 2025",
                                    "snapshot_version": "GMT+01-2025.03.23-15.18.46",
                                    "sync_size_byte": 8210,
                                    "total_size_byte": 8210,
                                    "update_time": 1742739556,
                                    "version": 3
                                }
                            ],
                            "success_sync_count": 2,
                            "syncing_record": null,
                            "total_success_sync_size_byte": 750521602,
                            "total_success_sync_time_sec": 65
                        },
                        "testfailover_info": null,
                        "topology": {
                            "links": [
                                {
                                    "dr_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "main_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
                                }
                            ],
                            "sites": [
                                {
                                    "addr": "",
                                    "hostname": "hostname",
                                    "node_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "plans": [
                                        {
                                            "additional": {
                                                "sync_policy": {
                                                    "enabled": true,
                                                    "is_app_aware": false,
                                                    "is_send_encrypted": false,
                                                    "is_sync_local_snapshots": false,
                                                    "mode": 2,
                                                    "next_trigger_time": 1742770800,
                                                    "notify_time_in_min": 720,
                                                    "readable_next_trigger_time": "Mon Mar 24 00:00:00 2025",
                                                    "schedule": {
                                                        "date_type": 0,
                                                        "hour": 0,
                                                        "last_work_hour": 0,
                                                        "min": 0,
                                                        "repeat_hour": 0,
                                                        "repeat_min": 0,
                                                        "week_name": "0,1,2,3,4,5,6"
                                                    },
                                                    "sync_window": {
                                                        "enabled": false,
                                                        "window": [
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215
                                                        ]
                                                    },
                                                    "worm_lock_day": 7,
                                                    "worm_lock_enable": false,
                                                    "worm_lock_notify_time": 0
                                                }
                                            },
                                            "is_to_local": true,
                                            "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                            "remote_target_name": "api-1",
                                            "role": 1,
                                            "status": 1,
                                            "target_id": "api",
                                            "target_name": "api"
                                        },
                                    ],
                                    "status": 1
                                },
                                {
                                    "addr": "",
                                    "hostname": "hostname2",
                                    "node_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                    "plans": [
                                        {
                                            "additional": {
                                                "sync_policy": {
                                                    "enabled": true,
                                                    "is_app_aware": false,
                                                    "is_send_encrypted": true,
                                                    "is_sync_local_snapshots": false,
                                                    "mode": 2,
                                                    "next_trigger_time": 1742770800,
                                                    "notify_time_in_min": 720,
                                                    "readable_next_trigger_time": "Mon Mar 24 00:00:00 2025",
                                                    "schedule": {
                                                        "date_type": 0,
                                                        "hour": 0,
                                                        "last_work_hour": 0,
                                                        "min": 0,
                                                        "repeat_hour": 0,
                                                        "repeat_min": 0,
                                                        "week_name": "0,1,2,3,4,5,6"
                                                    },
                                                    "sync_window": {
                                                        "enabled": false,
                                                        "window": [
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215,
                                                            16777215
                                                        ]
                                                    },
                                                    "worm_lock_day": 7,
                                                    "worm_lock_enable": false,
                                                    "worm_lock_notify_time": 0
                                                }
                                            },
                                            "is_to_local": false,
                                            "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                                            "remote_target_name": "api",
                                            "role": 2,
                                            "status": 1,
                                            "target_id": "api",
                                            "target_name": "api"
                                        }
                                    ],
                                    "status": 1
                                }
                            ],
                            "target": {
                                "target_id": "api",
                                "target_type": 2
                            }
                        }
                    },
                    "dr_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                    "is_to_local": true,
                    "main_site": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                    "plan_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
                    "role": 1,
                    "role_str": "mainsite",
                    "solution_type": 1,
                    "sync_mode": 2,
                    "target_id": "api",
                    "target_type": 2
                }]
            },
            "success": true
        }
        ```
        """

        api_name = 'SYNO.DR.Plan'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'list',
            'additional': json.dumps(additional_info)
        }

        return self.request_data(api_name, api_path, req_param)

    def create_snapshot(
        self,
        share_name: str,
        description: str = "",
        lock: bool = False,
        immutable: bool = False,
        immutable_days: int = 7,
    ) -> dict[str, object]:
        """
        Create a snapshot for a share.

        Parameters
        ----------
        share_name : str
            Name of the share to create a snapshot for.
        description : str, optional
            Description of the snapshot. Defaults to `""`.
        lock : bool, optional
            Whether to lock the snapshot. Defaults to `False`.
        immutable : bool, optional
            Whether to make the snapshot immutable. Defaults to `False`.
        immutable_days : int, optional
            Number of days to make the snapshot immutable for. Defaults to `7`.
            Must be greater than `0`. Mandatory if immutable is `True`.

        Returns
        -------
        dict[str, object]
            The name of the new snapshot.

        Examples
        --------
        ```json
        {
            "data": "GMT+09-2023.09.12-00.33.20",
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.Share.Snapshot'
        info = self.gen_list[api_name]
        api_path = info['path']

        snapinfo = {
            "desc": description,
            "lock": lock,
        }

        if immutable == True:
            snapinfo['worm_lock'] = True
            if immutable_days < 1:
                return "immutable_days must be greater than 0"
            snapinfo['worm_lock_day'] = immutable_days

        req_param = {
            'version': '1',
            'method': 'create',
            'snapinfo': json.dumps(snapinfo),
            'name': share_name
        }

        return self.request_data(api_name, api_path, req_param)

    def delete_snapshots(
        self,
        share_name: str,
        snapshots: list[str]
    ) -> dict[str, object]:
        """
        Delete snapshots for a share.

        Parameters
        ----------
        share_name : str
            Name of the share to delete snapshots for.
        snapshots : list[str]
            List of snapshots to delete.

        Returns
        -------
        dict[str, object]
            The delete result for the snapshots.

        Notes
        -----
        Warning: This action removes data from the file system. Use with caution.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.Share.Snapshot'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            'version': '1',
            'method': 'delete',
            'name': share_name,
            'snapshots': json.dumps(snapshots)
        }

        return self.request_data(api_name, api_path, req_param)

    def set_snapshot_attr(
        self,
        share_name: str,
        snapshot: str,
        description: Optional[str] = None,
        lock: Optional[bool] = None,
        immutable: Optional[bool] = None,
        immutable_days: Optional[int] = None
    ) -> dict[str, object]:
        """
        Set attributes for a snapshot.

        Parameters
        ----------
        share_name : str
            Name of the share to set attributes for.
        snapshot : str
            Name of the snapshot to set attributes for.
        description : str, optional
            Description of the snapshot. Defaults to `None` (no change).
        lock : bool, optional
            Whether to lock the snapshot. Defaults to `None` (no change).
        immutable : bool, optional
            Whether to make the snapshot immutable. Defaults to `None` (no change).
        immutable_days : int, optional
            Number of days to make the snapshot immutable for. Defaults to `None` (no change).
            Must be greater than `0`. Mandatory if immutable is `True`.

        Returns
        -------
        dict[str, object]
            The save result for the snapshot attributes.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.Share.Snapshot'
        info = self.gen_list[api_name]
        api_path = info['path']

        snapinfo = {}
        if description is not None:
            snapinfo['desc'] = description

        if lock is not None:
            snapinfo['lock'] = lock

        if immutable is not None:
            if immutable == False:
                return "immutable cannot be set to False"
            if immutable_days is None:
                return "immutable_days must be specified if immutable is True"
            if immutable_days < 1:
                return "immutable_days must be greater than 0"
            snapinfo['worm_lock'] = True
            snapinfo['worm_lock_day'] = immutable_days

        req_param = {
            'version': '1',
            'method': 'set',
            'snapinfo': json.dumps(snapinfo),
            'name': share_name,
            'snapshot': snapshot
        }

        return self.request_data(api_name, api_path, req_param)

    def sync_replication(
        self,
        plan_id: str,
        lock_snapshot: bool = True,
        description: str = "Snapshot taken by [Synology API]",
    ) -> dict[str, object]:
        """
        Trigger a sync for a replication plan.

        Parameters
        ----------
        plan_id : str
            ID of the replication plan to sync.
        lock_snapshot : bool, optional
            Whether to lock the snapshot to prevent rotation. Defaults to `True`.
        description : str, optional
            Description of the snapshot. Defaults to `Snapshot taken by [Synology API]`.

        Returns
        -------
        dict[str, object]
            The start result for the replication sync.

        Examples
        --------
        ```json
        {
            "success": true
        }
        ```
        """

        plans = self.list_replication_plans(
            additional_info=['sync_policy']).get('data').get('plans')
        is_send_encrypted = None
        for plan in plans:
            if plan.get('plan_id') == plan_id:
                is_send_encrypted = plan.get('additional').get(
                    'sync_policy').get('is_send_encrypted')

        api_name = 'SYNO.DR.Plan'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            "version": '1',
            "method": "sync",
            "nowait": True,
            "auto_remove": True,
            "plan_id": plan_id,
            "is_snapshot_locked": lock_snapshot,
            "is_send_encrypted": is_send_encrypted,
            "sync_description": description
        }

        return self.request_data(api_name, api_path, req_param)

    def create_snapshot_lun(
        self,
        lun_id: str,
        description: str = "Snapshot taken by [Synology API]",
        lock: bool = True,
        app_aware: bool = True
    ) -> dict[str, object]:
        """
        Create a snapshot for a LUN.

        Parameters
        ----------
        lun_id : str
            ID of the LUN to create a snapshot for.
        description : str, optional
            Description of the snapshot. Defaults to `Snapshot taken by [Synology API]`.
        lock : bool, optional
            Whether to lock the snapshot. Defaults to `True`.
        app_aware : bool, optional
            Whether to make the snapshot application aware. Defaults to `True`.

        Returns
        -------
        dict[str, object]
            The name of the new LUN snapshot.

        Notes
        -----
        At the moment, it does not support creating WORM snapshots.

        Examples
        --------
        ```json
        {
            "data": {
                "snapshot_id": 4,
                "snapshot_uuid": "31aa7808-9ffc-4689-bb70-262bb1665c9b"
            },
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.ISCSI.LUN'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            "version": '1',
            "method": "take_snapshot",
            "taken_by": "user",
            "src_lun_uuid": lun_id,
            "description": description,
            "is_locked": lock,
            "is_app_consistent": app_aware
        }

        return self.request_data(api_name, api_path, req_param)

    def delete_snapshots_lun(self, snapshot_uuids: list[str]) -> dict[str, object]:
        """
        Delete snapshots for a LUN.

        Parameters
        ----------
        snapshot_uuids : list[str]
            List of UUIDs of the snapshots to delete.

        Returns
        -------
        dict[str, object]
            If deletion fails, an error code is returned alongside the snapshot
            uuid: ```json { "data": [ { "5c9bf4a7-05ea-4cb8-b9e0-e0b0ca1186b0":
            18990540 } ], "success": true } ``` The delete result for the LUN
            snapshots.

        Notes
        -----
        Warning: This action removes data from the file system. Use with caution.

        Examples
        --------
        ```json
        {
            "data": [],
            "success": true
        }
        ```
        """

        api_name = 'SYNO.Core.ISCSI.LUN'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {
            "version": '1',
            "method": "delete_snapshot",
            "snapshot_uuids": json.dumps(snapshot_uuids)
        }

        return self.request_data(api_name, api_path, req_param)

    def snap_usage_cancel(self) -> dict:
        """
        Cancel an offline volume operation.

        Returns
        -------
        dict
            The cancel result for the offline volume operation.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "cancel",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_clean(self) -> dict:
        """
        Clean/reset the remote credential verifier.

        Returns
        -------
        dict
            The clear result for the remote credential verifier.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clean",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_get_conf(self) -> dict:
        """
        Get the Btrfs deduplication configuration.

        Returns
        -------
        dict
            The Btrfs deduplication configuration.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_conf",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_get_report(self) -> dict:
        """
        Generate a snapshot space usage report per share.

        Returns
        -------
        dict
            The snapshot space usage report for the share.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_report",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_set_conf(self) -> dict:
        """
        Set the Btrfs deduplication configuration.

        Returns
        -------
        dict
            The save result for the Btrfs deduplication configuration.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_conf",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_start(self) -> dict:
        """
        Start snapshot usage tracking.

        Returns
        -------
        dict
            The start result for snapshot usage tracking.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "start",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def snap_usage_status(self) -> dict:
        """
        Get snapshot usage tracking status.

        Returns
        -------
        dict
            The tracked shares under ``data['share_list']``.
        """
        api_name = "SYNO.Snap.Usage.Share"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "status",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dr_plan_info(self) -> dict[str, object] | str:
        """
        Get disaster recovery plan information.

        Name kept for compatibility with the version published on the
        mainline, which exposes it as ``dr_plan_info``. Delegates to
        ``replication_plan_info``, which uses the same endpoint with the
        new naming. Do not remove: it would break the code of anyone already
        using this wrapper.

        Returns
        -------
        dict[str, object] or str
            DR plan info.
        """
        return self.replication_plan_info()

    def dr_plan_get(self) -> dict[str, object] | str:
        """
        Get disaster recovery plan details.

        Compatibility alias for ``replication_plan_get``.

        Returns
        -------
        dict[str, object] or str
            DR plan details.
        """
        return self.replication_plan_get()

    def dr_topology_get(self) -> dict[str, object] | str:
        """
        Get disaster recovery topology.

        Compatibility alias for ``replication_topology_get``.

        Returns
        -------
        dict[str, object] or str
            DR topology.
        """
        return self.replication_topology_get()

    def dr_topology_list(self) -> dict[str, object] | str:
        """
        List disaster recovery topology entries.

        Compatibility alias for ``replication_topology_list``.

        Returns
        -------
        dict[str, object] or str
            DR topology list.
        """
        return self.replication_topology_list()

    def replication_plan_info(self) -> dict[str, object] | str:
        """
        Get information about the disaster recovery plans.

        Returns
        -------
        dict[str, object] or str
            Disaster recovery plan information.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'info')

    def replication_plan_get(self) -> dict[str, object] | str:
        """
        Get the details of a disaster recovery plan.

        Returns
        -------
        dict[str, object] or str
            Disaster recovery plan details.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'get')

    def replication_topology_get(self) -> dict[str, object] | str:
        """
        Get the disaster recovery topology.

        Returns
        -------
        dict[str, object] or str
            Disaster recovery topology.
        """
        api_name = 'SYNO.DR.Topology'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def replication_topology_list(self) -> dict[str, object] | str:
        """
        List the entries of the disaster recovery topology.

        Returns
        -------
        dict[str, object] or str
            Disaster recovery topology list.
        """
        api_name = 'SYNO.DR.Topology'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------
    # Replication plans: SYNO.DR.Plan, SYNO.DR.Plan.DRSite,
    # SYNO.DR.Plan.MainSite and SYNO.DR.Plan.Site.
    # list, sync, info and get of SYNO.DR.Plan already exist above as
    # list_replication_plans, sync_replication, dr_plan_info and dr_plan_get
    # and are not repeated here.
    # ------------------------------------------------------------------

    REPLICATION_PLAN = 'SYNO.DR.Plan'
    REPLICATION_SITE = 'SYNO.DR.Plan.DRSite'
    REPLICATION_MAIN_SITE = 'SYNO.DR.Plan.MainSite'
    REPLICATION_PLAN_SITE = 'SYNO.DR.Plan.Site'

    def _replication_call(self,
                          api_name: str,
                          method: str,
                          post: bool = False,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call a replication namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.DR.Plan.DRSite``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The raw replication namespace answer from DSM.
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

    def replication_plan_create(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Create a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'create',
                                      post=True, **params)

    def replication_plan_delete(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Delete a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'delete',
                                      post=True, **params)

    def replication_plan_export(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Export a replication plan configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported replication plan configuration.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'export',
                                      post=True, **params)

    def replication_plan_import_plan(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Import a replication plan from an exported configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The imported replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'import_plan',
                                      post=True, **params)

    def replication_plan_edit(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Edit a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result for the replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'edit',
                                      post=True, **params)

    def replication_plan_refresh(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Refresh the state of a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the replication plan state is refreshed.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'refresh',
                                      post=True, **params)

    def replication_plan_stop(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Stop a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'stop',
                                      post=True, **params)

    def replication_plan_pause(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Pause a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pause result for the replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'pause',
                                      post=True, **params)

    def replication_plan_switchover(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Swap roles with the replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The swap result for the plan with the remote site.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'switchover',
                                      post=True, **params)

    def replication_plan_testfailover(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Start a test failover for a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the test failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'testfailover',
                                      post=True, **params)

    def replication_plan_cleanup_testfailover(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Clean up a test failover.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cleanup result for the test failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'cleanup_testfailover',
                                      post=True, **params)

    def replication_plan_failover(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Start the failover of a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'failover',
                                      post=True, **params)

    def replication_plan_commit_failover(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Commit the failover, making the replica the primary site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The commit result for the failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'commit_failover',
                                      post=True, **params)

    def replication_plan_undo_failover(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Undo a failover and go back to normal replication.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The undo result for the failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'undo_failover',
                                      post=True, **params)

    def replication_plan_reprotect(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Reprotect a replication plan after a failover.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reprotect result for the plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'reprotect',
                                      post=True, **params)

    def replication_plan_failback(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Fail back the service to the original site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The failback result for the service at the original site.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'failback',
                                      post=True, **params)

    def replication_plan_relay(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Forward a request to the remote site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer forwarded to the remote site.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'relay',
                                      post=True, **params)

    def replication_plan_check_remote_conn(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Check the connection to the remote site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection check result to the remote site.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'check_remote_conn',
                                      post=True, **params)

    def replication_plan_get_poll_task(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Get the status of a polled operation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The polled operation status.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'get_poll_task',
                                      post=False, **params)

    def replication_plan_stop_poll_task(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Stop polling an operation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when operation polling stops.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'stop_poll_task',
                                      post=True, **params)

    def replication_plan_get_op_profile(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the operation profile of a replication plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The operation profile of the replication plan.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'get_op_profile',
                                      post=False, **params)

    def replication_plan_can_switchover(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Check whether the plan can switch over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can switch over.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_switchover',
                                      post=False, **params)

    def replication_plan_can_testfailover(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check whether the plan can run a test failover.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can run a test failover.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_testfailover',
                                      post=False, **params)

    def replication_plan_can_cleanup_testfailover(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Check whether a test failover can be cleaned up.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a test failover can be cleaned up.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_cleanup_testfailover',
                                      post=False, **params)

    def replication_plan_can_failover(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check whether the plan can fail over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can fail over.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_failover',
                                      post=False, **params)

    def replication_plan_can_commit_failover(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Check whether a failover can be committed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a failover can be committed.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_commit_failover',
                                      post=False, **params)

    def replication_plan_can_undo_failover(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Check whether a failover can be undone.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a failover can be undone.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_undo_failover',
                                      post=False, **params)

    def replication_plan_can_sync(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether the plan can sync.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can sync.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_sync',
                                      post=False, **params)

    def replication_plan_can_edit(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether the plan can be edited.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can be edited.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_edit',
                                      post=False, **params)

    def replication_plan_can_delete(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether the plan can be deleted.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can be deleted.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_delete',
                                      post=False, **params)

    def replication_plan_can_export(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether the plan can be exported.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can be exported.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_export',
                                      post=False, **params)

    def replication_plan_can_import(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether a plan can be imported.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a plan can be imported.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_import',
                                      post=False, **params)

    def replication_plan_can_reprotect(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check whether the plan can be reprotected.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan can be reprotected.
        """
        api_name = 'SYNO.DR.Plan'
        return self._replication_call(api_name, 'can_reprotect',
                                      post=False, **params)

    def replication_site_can_create(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether a replication site can be created.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a replication site can be created.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_create',
                                      post=False, **params)

    def replication_site_create(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Create a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new replication site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'create',
                                      post=True, **params)

    def replication_site_import_plan(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Import a plan on a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The plan imported on the site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'import_plan',
                                      post=True, **params)

    def replication_site_edit(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Edit a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result for the replication site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'edit',
                                      post=True, **params)

    def replication_site_sync(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Sync a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sync result for the replication site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'sync',
                                      post=True, **params)

    def replication_site_can_sync(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether the site can sync.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can sync.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_sync',
                                      post=False, **params)

    def replication_site_can_edit(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether the site can be edited.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can be edited.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_edit',
                                      post=False, **params)

    def replication_site_can_export(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether the site can be exported.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can be exported.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_export',
                                      post=False, **params)

    def replication_site_can_import(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Check whether a plan can be imported on the site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a plan can be imported on the site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_import',
                                      post=False, **params)

    def replication_site_switchover(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Swap roles from the site side.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The swap result for the site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'switchover',
                                      post=True, **params)

    def replication_site_can_switchover(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Check whether the site can switch over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can switch over.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_switchover',
                                      post=False, **params)

    def replication_site_backup_conf(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Back up the site configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The back up result for the site configuration up.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'backup_conf',
                                      post=True, **params)

    def replication_site_testfailover(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Start a test failover on the site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for a test failover on the site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'testfailover',
                                      post=True, **params)

    def replication_site_can_testfailover(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check whether the site can run a test failover.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can run a test failover.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_testfailover',
                                      post=False, **params)

    def replication_site_cleanup_testfailover(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Clean up a test failover on the site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cleanup result for the test failover on the site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'cleanup_testfailover',
                                      post=True, **params)

    def replication_site_can_cleanup_testfailover(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Check whether a test failover on the site can be cleaned up.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a test failover on the site can be cleaned up.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_cleanup_testfailover',
                                      post=False, **params)

    def replication_site_failover(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Start the failover of a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the site failover.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'failover',
                                      post=True, **params)

    def replication_site_can_failover(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Check whether the site can fail over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can fail over.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_failover',
                                      post=False, **params)

    def replication_site_reprotect(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Reprotect a replication site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reprotect result for the replication site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'reprotect',
                                      post=True, **params)

    def replication_site_can_reprotect(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check whether the site can be reprotected.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the site can be reprotected.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'can_reprotect',
                                      post=False, **params)

    def replication_site_create_target_name(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Get a target name for a new site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The target name for the new site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'create_target_name',
                                      post=False, **params)

    def replication_site_receive_snapshot(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Receive a snapshot from the remote site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive result for the snapshot from the remote site.
        """
        api_name = 'SYNO.DR.Plan.DRSite'
        return self._replication_call(api_name, 'receive_snapshot',
                                      post=True, **params)

    def replication_main_site_can_create(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Check whether a main site can be created.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a main site can be created.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_create',
                                      post=False, **params)

    def replication_main_site_create(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Create a main site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'create',
                                      post=True, **params)

    def replication_main_site_edit(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Edit a main site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result for the main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'edit',
                                      post=True, **params)

    def replication_main_site_can_edit(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check whether the main site can be edited.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can be edited.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_edit',
                                      post=False, **params)

    def replication_main_site_sync(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Sync a main site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sync result for the main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'sync',
                                      post=True, **params)

    def replication_main_site_can_sync(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Check whether the main site can sync.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can sync.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_sync',
                                      post=False, **params)

    def replication_main_site_stop(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Stop a main site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'stop',
                                      post=True, **params)

    def replication_main_site_unsync_size(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the size of the data not yet synchronized.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The size of the data not yet synchronized.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'unsync_size',
                                      post=False, **params)

    def replication_main_site_switchover(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Swap roles from the main site side.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The swap result for the main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'switchover',
                                      post=True, **params)

    def replication_main_site_can_switchover(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Check whether the main site can switch over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can switch over.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_switchover',
                                      post=False, **params)

    def replication_main_site_can_testfailover(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Check whether the main site can run a test failover.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can run a test failover.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_testfailover',
                                      post=False, **params)

    def replication_main_site_can_cleanup_testfailover(self,
                                                       **params: object,
                                                       ) -> dict[str, object] | str:
        """
        Check whether a test failover on the main site can be cleaned up.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether a test failover on the main site can be cleaned up.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_cleanup_testfailover',
                                      post=False, **params)

    def replication_main_site_can_failover(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Check whether the main site can fail over.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can fail over.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_failover',
                                      post=False, **params)

    def replication_main_site_reprotect(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Reprotect the main site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reprotect result for the main site.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'reprotect',
                                      post=True, **params)

    def replication_main_site_can_reprotect(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Check whether the main site can be reprotected.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can be reprotected.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_reprotect',
                                      post=False, **params)

    def replication_main_site_export(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Export the main site configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported main site configuration.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'export',
                                      post=True, **params)

    def replication_main_site_can_export(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Check whether the main site can be exported.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the main site can be exported.
        """
        api_name = 'SYNO.DR.Plan.MainSite'
        return self._replication_call(api_name, 'can_export',
                                      post=False, **params)

    def replication_plan_site_can_delete(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Check whether the plan site can be deleted.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the plan site can be deleted.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'can_delete',
                                      post=False, **params)

    def replication_plan_site_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Delete a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the plan site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'delete',
                                      post=True, **params)

    def replication_plan_site_stop(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Stop a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the plan site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'stop',
                                      post=True, **params)

    def replication_plan_site_pause(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Pause a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pause result for the plan site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'pause',
                                      post=True, **params)

    def replication_plan_site_edit(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Edit a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The edit result for the plan site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'edit',
                                      post=True, **params)

    def replication_plan_site_notify(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Send a notification on a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result for the notification.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'notify',
                                      post=True, **params)

    def replication_plan_site_add_log(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Add a log entry to a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the log entry is added.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'add_log',
                                      post=True, **params)

    def replication_plan_site_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the plan sites.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The list of plan sites under ``data``.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'list',
                                      post=False, **params)

    def replication_plan_site_list_snapshot(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        List the snapshots of a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The snapshots of the plan site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'list_snapshot',
                                      post=False, **params)

    def replication_plan_site_info(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get information about the replication site configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The replica support flags under ``data`` (``is_replica_supported``,
            ``max_dr_replica``, ``adv_replica_support``,
            ``global_setting_support``).

        Examples
        --------
            ```json
            {
                "data": {
                    "adv_replica_support": [
                        "btrfs_replica_cert",
                        "data_ip",
                        "encrypted_share",
                        "homes",
                        "multiple_homes",
                        "src_interface",
                        "sync_local_schedule_snapshots",
                        "sync_window"
                    ],
                    "global_setting_support": null,
                    "is_replica_supported": true,
                    "max_dr_replica": 64
                },
                "success": true
            }
            ```
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'info',
                                      post=False, **params)

    def replication_plan_site_get_setting(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the settings of a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The site settings under ``data`` (``max_sending_size``,
            ``window_sched_id``).

        Examples
        --------
            ```json
            {
                "data": {
                    "max_sending_size": 1,
                    "window_sched_id": -1
                },
                "success": true
            }
            ```
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'get_setting',
                                      post=False, **params)

    def replication_plan_site_set_setting(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Set the settings of a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the plan site settings.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'set_setting',
                                      post=True, **params)

    def replication_plan_site_set(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Set the configuration of a plan site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the plan site configuration.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'set',
                                      post=True, **params)

    def replication_plan_site_check_replica_conn(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Check the connection to the replica site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection check result to the replica site.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'check_replica_conn',
                                      post=True, **params)

    def replication_plan_site_check_supported(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Check which replication features the site supports.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The replication features the site supports.
        """
        api_name = 'SYNO.DR.Plan.Site'
        return self._replication_call(api_name, 'check_supported',
                                      post=False, **params)

    # Alias dei nomi precedenti, mantenuti per compatibilita.
    dr_plan_info = replication_plan_info
    dr_plan_get = replication_plan_get
    dr_topology_get = replication_topology_get
    dr_topology_list = replication_topology_list

    # ------------------------------------------------------------------
    # SYNO.Replica.Share and SYNO.Replica.Volume: replication of shared
    # folders and volumes, same package as the plans above.
    # ------------------------------------------------------------------

    def replica_share_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new share replica.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'create',
                                      post=True, **params)

    def replica_share_create_share(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Create the shared folder on the replica side.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared folder created on the replica side.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'create_share',
                                      post=True, **params)

    def replica_share_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the replica of a shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share replica details.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'get',
                                      post=False, **params)

    def replica_share_get_share_status(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Get the status of a shared folder replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared folder replica status.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'get_share_status',
                                      post=False, **params)

    def replica_share_lock_snap(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Lock the snapshots of a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the share replica snapshots.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'lock_snap',
                                      post=True, **params)

    def replica_share_unlock_snap(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Unlock the snapshots of a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unlock result for the share replica snapshots.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'unlock_snap',
                                      post=True, **params)

    def replica_share_lock_snap_path(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Lock the snapshots of a path in a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the share replica snapshots of the path.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'lock_snap_path',
                                      post=True, **params)

    def replica_share_unlock_snap_path(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Unlock the snapshots of a path in a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unlock result for the share replica snapshots of the path.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'unlock_snap_path',
                                      post=True, **params)

    def replica_share_pre_recv(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Prepare the receive of a share snapshot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the share snapshot receive.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'pre_recv',
                                      post=True, **params)

    def replica_share_post_recv(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Finish the receive of a share snapshot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The finish result for the share snapshot receive.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'post_recv',
                                      post=True, **params)

    def replica_share_get_recv_sync_status(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Get the receive sync status of a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive sync status of the share replica.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'get_recv_sync_status',
                                      post=False, **params)

    def replica_share_validate_share_set(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Validate a share replica configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share replica configuration validation result.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'validate_share_set',
                                      post=True, **params)

    def replica_share_validate_share_delete(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Validate the deletion of a share replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share replica deletion validation result.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'validate_share_delete',
                                      post=True, **params)

    def replica_share_receive(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Receive a snapshot from the remote site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive result for the snapshot from the remote site.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'receive',
                                      post=True, **params)

    def replica_share_sync_finish(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Mark a share replica sync as finished.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the share replica sync is marked as finished.
        """
        api_name = 'SYNO.Replica.Share'
        return self._replication_call(api_name, 'sync_finish',
                                      post=True, **params)

    def replica_volume_create_volume(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Create a volume replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new volume replica.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'create_volume',
                                      post=True, **params)

    def replica_volume_get_volume_status(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the status of a volume replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The volume replica status.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'get_volume_status',
                                      post=False, **params)

    def replica_volume_lock_snap(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Lock the snapshots of a volume replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the volume replica snapshots.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'lock_snap',
                                      post=True, **params)

    def replica_volume_unlock_snap(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Unlock the snapshots of a volume replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unlock result for the volume replica snapshots.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'unlock_snap',
                                      post=True, **params)

    def replica_volume_pre_recv(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Prepare the receive of a volume snapshot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the volume snapshot receive.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'pre_recv',
                                      post=True, **params)

    def replica_volume_post_recv(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Finish the receive of a volume snapshot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The finish result for the volume snapshot receive.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'post_recv',
                                      post=True, **params)

    def replica_volume_list_snaps(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the snapshots of a volume replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The snapshots of the volume replica.
        """
        api_name = 'SYNO.Replica.Volume'
        return self._replication_call(api_name, 'list_snaps',
                                      post=False, **params)


class BtrfsReplica(base_api.BaseApi):
    """
    Btrfs replication between volumes and NAS: snapshots, tokens and receive.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args : Any
        Positional arguments forwarded to ``BaseApi``.
    **kwargs : dict[str, object]
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``Btrfs.Replica`` unless the caller sets it.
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
            forced to ``Btrfs.Replica`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'Btrfs.Replica')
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
            Namespace, for example ``SYNO.Btrfs.Replica.Core``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The raw package namespace answer from DSM.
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

    def replica_list_snap(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the snapshots of a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The snapshots of the replica.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'list_snap',
                              post=False, **params)

    def replica_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The replica details.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def replica_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set a replica configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the replica configuration.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def replica_create(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Create a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new replica.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def replica_receive(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Receive a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive result for the replica.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'receive',
                              post=True, **params)

    def replica_set_token(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Set the token used to receive a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the replica receive token.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'set_token',
                              post=True, **params)

    def replica_set_direction(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the direction of a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the replica direction.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'set_direction',
                              post=True, **params)

    def replica_get_remote_snap_path(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the remote snapshot path of a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remote snapshot path of the replica.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'get_remote_snap_path',
                              post=False, **params)

    def replica_delete_subvol(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Delete the subvolume of a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the replica subvolume.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'delete_subvol',
                              post=True, **params)

    def replica_start_recv_server(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Start the receive server for a replica.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the replica receive server starts.
        """
        api_name = 'SYNO.Btrfs.Replica'
        return self._pkg_call(api_name, 'start_recv_server',
                              post=True, **params)

    def core_get_recv_token(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the receive token.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive token.
        """
        api_name = 'SYNO.Btrfs.Replica.Core'
        return self._pkg_call(api_name, 'get_recv_token',
                              post=False, **params)

    def core_drop_recv_token(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Drop the receive token.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The drop result for the receive token.
        """
        api_name = 'SYNO.Btrfs.Replica.Core'
        return self._pkg_call(api_name, 'drop_recv_token',
                              post=True, **params)

    def core_get_sync_size(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the size of the data to sync.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The size of the data to sync.
        """
        api_name = 'SYNO.Btrfs.Replica.Core'
        return self._pkg_call(api_name, 'get_sync_size',
                              post=False, **params)


class DRCredential(base_api.BaseApi):
    """
    Disaster Recovery: replication credentials, configuration and test.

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
            Namespace, for example ``SYNO.DR.Credential``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The raw package namespace answer from DSM.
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

    def dr_credential_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Set the replication credentials.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the replication credentials.
        """
        api_name = 'SYNO.DR.Credential'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def dr_credential_reverse_set(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Set the credentials in reverse, from the remote site.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the credentials from the remote site.
        """
        api_name = 'SYNO.DR.Credential'
        return self._pkg_call(api_name, 'reverse_set',
                              post=True, **params)

    def dr_credential_test_set(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Test the credentials before saving them.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The credential test result.
        """
        api_name = 'SYNO.DR.Credential'
        return self._pkg_call(api_name, 'test_set',
                              post=True, **params)

    def dr_credential_test_cred_id(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Test an existing credential by id.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The credential test result for the given credential id.
        """
        api_name = 'SYNO.DR.Credential'
        return self._pkg_call(api_name, 'test_cred_id',
                              post=True, **params)
