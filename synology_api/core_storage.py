"""
Synology Core Storage API wrapper.

This module provides a Python interface for managing storage resources
on Synology NAS devices, including disks, pools, volumes, iSCSI LUNs,
quotas, and recycle bins.
"""

from __future__ import annotations
from typing import Optional
from . import base_api


class CoreStorage(base_api.BaseApi):
    """
    Core Storage API implementation for Synology NAS.

    This class provides methods to manage storage disks, pools, volumes,
    iSCSI LUNs, quotas, and recycle bin operations.
    """

    def _use_storage_manager(self) -> bool:
        """
        Whether the NAS exposes the Storage Manager API (DSM 7.4 and later).

        Returns
        -------
        bool
            True when ``SYNO.Storage.CGI.Storage`` is present in the full API
            list, meaning the legacy ``SYNO.Core.Storage.*`` endpoints are no
            longer served and ``load_info`` should be used instead.
        """
        return 'SYNO.Storage.CGI.Storage' in getattr(self, 'gen_list', {})

    # ─── SYNO.Core.Storage.Disk ─────────────────────────────────────────

    def storage_disk_list(self) -> dict[str, object] | str:
        """
        List all storage disks.

        On DSM 7.4 and later the legacy ``SYNO.Core.Storage.Disk`` endpoint is
        no longer served, so this method transparently uses the Storage Manager
        ``load_info`` endpoint and returns the same result shape.

        Returns
        -------
        dict[str, object] or str
            List of storage disks and their status.
        """
        if self._use_storage_manager():
            result = self.storage_load_info()
            data = result.get('data', {}) if isinstance(result, dict) else {}
            return {'success': True, 'data': {'disks': data.get('disks', [])}}

        api_name = 'SYNO.Core.Storage.Disk'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def storage_disk_get(self, disk_id: str) -> dict[str, object] | str:
        """
        Get information for a specific disk.

        Parameters
        ----------
        disk_id : str
            The disk identifier (e.g., 'sda').

        Returns
        -------
        dict[str, object] or str
            Disk information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': disk_id}

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.Storage.Disk.FWUpgrade ───────────────────────────────

    def storage_disk_fw_upgrade_get(self) -> dict[str, object] | str:
        """
        Get disk firmware upgrade status.

        Returns
        -------
        dict[str, object] or str
            Firmware upgrade availability and status.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def storage_disk_fw_upgrade_start(
            self, disk_id: str) -> dict[str, object] | str:
        """
        Start a disk firmware upgrade.

        Parameters
        ----------
        disk_id : str
            The disk identifier to upgrade.

        Returns
        -------
        dict[str, object] or str
            The start result for the disk firmware upgrade.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'start',
                     'id': disk_id}

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.Storage.Pool ─────────────────────────────────────────

    def storage_pool_list(self) -> dict[str, object] | str:
        """
        List all storage pools.

        On DSM 7.4 and later the legacy ``SYNO.Core.Storage.Pool`` endpoint is
        no longer served, so this method transparently uses the Storage Manager
        ``load_info`` endpoint and returns the same result shape.

        Returns
        -------
        dict[str, object] or str
            List of storage pools.
        """
        if self._use_storage_manager():
            result = self.storage_load_info()
            data = result.get('data', {}) if isinstance(result, dict) else {}
            return {'success': True,
                    'data': {'storagePools': data.get('storagePools', [])}}

        api_name = 'SYNO.Core.Storage.Pool'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def storage_pool_get(self, pool_id: str) -> dict[str, object] | str:
        """
        Get information for a specific storage pool.

        Parameters
        ----------
        pool_id : str
            The storage pool identifier.

        Returns
        -------
        dict[str, object] or str
            Storage pool information.
        """
        api_name = 'SYNO.Core.Storage.Pool'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': pool_id}

        return self.request_data(api_name, api_path, req_param)

    def storage_pool_set(self, pool_id: str,
                         description: Optional[str] = None) -> dict[str, object] | str:
        """
        Update storage pool settings.

        Parameters
        ----------
        pool_id : str
            The storage pool identifier.
        description : str, optional
            New description for the pool.

        Returns
        -------
        dict[str, object] or str
            The update result for the storage pool settings.
        """
        api_name = 'SYNO.Core.Storage.Pool'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'id': pool_id}
        if description is not None:
            req_param['description'] = description

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.Storage.Volume ───────────────────────────────────────

    def storage_volume_list(self) -> dict[str, object] | str:
        """
        List all storage volumes.

        On DSM 7.4 and later the legacy ``SYNO.Core.Storage.Volume`` endpoint
        is no longer served, so this method transparently uses the Storage
        Manager ``load_info`` endpoint and returns the same result shape.

        Returns
        -------
        dict[str, object] or str
            List of storage volumes.
        """
        if self._use_storage_manager():
            result = self.storage_load_info()
            data = result.get('data', {}) if isinstance(result, dict) else {}
            return {'success': True, 'data': {'volumes': data.get('volumes', [])}}

        api_name = 'SYNO.Core.Storage.Volume'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def storage_volume_get(self, volume_path: str) -> dict[str, object] | str:
        """
        Get information for a specific volume.

        Parameters
        ----------
        volume_path : str
            The volume path (e.g., '/volume1').

        Returns
        -------
        dict[str, object] or str
            Volume information.
        """
        api_name = 'SYNO.Core.Storage.Volume'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'volume_path': volume_path}

        return self.request_data(api_name, api_path, req_param)

    def storage_volume_set(self, volume_path: str,
                           description: Optional[str] = None) -> dict[str, object] | str:
        """
        Update volume settings.

        Parameters
        ----------
        volume_path : str
            The volume path (e.g., '/volume1').
        description : str, optional
            New description for the volume.

        Returns
        -------
        dict[str, object] or str
            The update result for the volume settings.
        """
        api_name = 'SYNO.Core.Storage.Volume'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'volume_path': volume_path}
        if description is not None:
            req_param['description'] = description

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.Storage.iSCSILUN ────────────────────────────────────

    def iscsi_lun_list(self) -> dict[str, object] | str:
        """
        List all iSCSI LUNs.

        Returns
        -------
        dict[str, object] or str
            List of iSCSI LUNs.
        """
        api_name = 'SYNO.Core.Storage.iSCSILUN'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def iscsi_lun_get(self, lun_id: str) -> dict[str, object] | str:
        """
        Get information for a specific iSCSI LUN.

        Parameters
        ----------
        lun_id : str
            The iSCSI LUN identifier.

        Returns
        -------
        dict[str, object] or str
            iSCSI LUN information.
        """
        api_name = 'SYNO.Core.Storage.iSCSILUN'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': lun_id}

        return self.request_data(api_name, api_path, req_param)

    def iscsi_lun_set(self, lun_id: str,
                      name: Optional[str] = None,
                      description: Optional[str] = None) -> dict[str, object] | str:
        """
        Update iSCSI LUN settings.

        Parameters
        ----------
        lun_id : str
            The iSCSI LUN identifier.
        name : str, optional
            New name for the LUN.
        description : str, optional
            New description for the LUN.

        Returns
        -------
        dict[str, object] or str
            The update result for the iSCSI LUN settings.
        """
        api_name = 'SYNO.Core.Storage.iSCSILUN'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'id': lun_id}
        if name is not None:
            req_param['name'] = name
        if description is not None:
            req_param['description'] = description

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Storage.CGI - Storage Manager (gen_list only) ──────────────

    def storage_load_info(self) -> dict[str, object] | str:
        """
        Get full Storage Manager overview.

        Returns disk, pool, volume, enclosure and port information
        in a single call. This is the primary endpoint used by the
        Storage Manager web UI.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"disks": [...], "detected_pools": [...],
            "overview_data": {...}, "ports": [...], ...}, "success": true}``.

        Examples
        --------
            >>> storage.storage_load_info()
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'load_info'}

        return self.request_data(api_name, api_path, req_param)

    def storage_smart_scheduler_list(self) -> dict[str, object] | str:
        """
        List S.M.A.R.T. test schedules.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"items": [...], "total": N}, "success": true}``.
            Each item includes schedule type, frequency, and target disks.

        Examples
        --------
            >>> storage.storage_smart_scheduler_list()
        """
        api_name = 'SYNO.Storage.CGI.Smart.Scheduler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def storage_hdd_manager_get(self) -> dict[str, object] | str:
        """
        Get HDD health threshold settings.

        Returns S.M.A.R.T. warning thresholds for bad sectors,
        remaining life, and other disk health indicators.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"BadSctrThrEn": ..., "RemainLifeThrEn": ...,
            ...}, "success": true}``.

        Examples
        --------
            >>> storage.storage_hdd_manager_get()
        """
        api_name = 'SYNO.Storage.CGI.HddMan'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def storage_spare_list(self) -> dict[str, object] | str:
        """
        List hot spare disks.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"hotSpares": [...]}, "success": true}``.

        Examples
        --------
            >>> storage.storage_spare_list()
        """
        api_name = 'SYNO.Storage.CGI.Spare'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.Quota ───────────────────────────────────────────────

    def quota_get(self, volume_path: str) -> dict[str, object] | str:
        """
        Get quota settings for a volume.

        Parameters
        ----------
        volume_path : str
            The volume path (e.g., '/volume1').

        Returns
        -------
        dict[str, object] or str
            Quota configuration.
        """
        api_name = 'SYNO.Core.Quota'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'volume_path': volume_path}

        return self.request_data(api_name, api_path, req_param)

    def quota_list(self) -> dict[str, object] | str:
        """
        List quota settings for all volumes.

        Returns
        -------
        dict[str, object] or str
            List of quota settings.
        """
        api_name = 'SYNO.Core.Quota'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def quota_set(self, volume_path: str,
                  enabled: bool = True,
                  quota_mb: Optional[int] = None) -> dict[str, object] | str:
        """
        Set quota for a volume.

        Parameters
        ----------
        volume_path : str
            The volume path (e.g., '/volume1').
        enabled : bool, optional
            Enable or disable quota. Defaults to True.
        quota_mb : int, optional
            Quota size in megabytes.

        Returns
        -------
        dict[str, object] or str
            The save result for the quota for a volume.
        """
        api_name = 'SYNO.Core.Quota'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'volume_path': volume_path,
                     'enabled': str(enabled).lower()}
        if quota_mb is not None:
            req_param['quota'] = quota_mb

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.RecycleBin ──────────────────────────────────────────

    def recycle_bin_get(self) -> dict[str, object] | str:
        """
        Get recycle bin settings.

        Returns
        -------
        dict[str, object] or str
            Recycle bin configuration.
        """
        api_name = 'SYNO.Core.RecycleBin'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def recycle_bin_set(self, enabled: bool = True,
                        retention_days: Optional[int] = None) -> dict[str, object] | str:
        """
        Set recycle bin configuration.

        Parameters
        ----------
        enabled : bool, optional
            Enable or disable recycle bin. Defaults to True.
        retention_days : int, optional
            Number of days to retain deleted files.

        Returns
        -------
        dict[str, object] or str
            The save result for the recycle bin configuration.
        """
        api_name = 'SYNO.Core.RecycleBin'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'enable': str(enabled).lower()}
        if retention_days is not None:
            req_param['retention_days'] = retention_days

        return self.request_data(api_name, api_path, req_param)

    def recycle_bin_clean(
            self, share_name: Optional[str] = None) -> dict[str, object] | str:
        """
        Empty the recycle bin.

        Parameters
        ----------
        share_name : str, optional
            Shared folder name to clean. If None, cleans all recycle bins.

        Returns
        -------
        dict[str, object] or str
            The empty result for the recycle bin.
        """
        api_name = 'SYNO.Core.RecycleBin'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'clean'}
        if share_name is not None:
            req_param['share_name'] = share_name

        return self.request_data(api_name, api_path, req_param)

    # ─── SYNO.Core.RecycleBin.User ─────────────────────────────────────

    def recycle_bin_user_get(self, user: str) -> dict[str, object] | str:
        """
        Get per-user recycle bin settings.

        Parameters
        ----------
        user : str
            The username.

        Returns
        -------
        dict[str, object] or str
            Per-user recycle bin configuration.
        """
        api_name = 'SYNO.Core.RecycleBin.User'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'user': user}

        return self.request_data(api_name, api_path, req_param)

    def recycle_bin_user_set(self, user: str,
                             enabled: bool = True) -> dict[str, object] | str:
        """
        Set per-user recycle bin configuration.

        Parameters
        ----------
        user : str
            The username.
        enabled : bool, optional
            Enable or disable per-user recycle bin. Defaults to True.

        Returns
        -------
        dict[str, object] or str
            The save result for the per-user recycle bin configuration.
        """
        api_name = 'SYNO.Core.RecycleBin.User'
        info = self.core_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'user': user, 'enable': str(enabled).lower()}

        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_check_quota(self) -> dict:
        """
        Check storage quota usage.

        Returns
        -------
        dict
            The check result for the storage quota usage.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_quota",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_dry_run(self) -> dict:
        """
        Run a dry-run (simulation) operation.

        Returns
        -------
        dict
            The run result for the dry-run (simulation) operation.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "dry_run",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_get_schedule_plan(self) -> dict:
        """
        Get the current schedule plan.

        Returns
        -------
        dict
            The current schedule plan.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_schedule_plan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_get_status(self) -> dict:
        """
        Get the current operational status.

        Returns
        -------
        dict
            The current operational status.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_status",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_get_volume_info(self) -> dict:
        """
        Get volume information.

        Returns
        -------
        dict
            The volume information.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_volume_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_manual_dedupe(self) -> dict:
        """
        Manually trigger data deduplication.

        Returns
        -------
        dict
            The trigger result for the data deduplication.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "manual_dedupe",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_rescan_quota_v2(self) -> dict:
        """
        Rescan storage quota (version 2).

        Returns
        -------
        dict
            The rescan result for the storage quota (version 2).
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "rescan_quota_v2",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_set_reclaim_type(self) -> dict:
        """
        Set the space reclamation type.

        Returns
        -------
        dict
            The save result for the space reclamation type.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_reclaim_type",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_set_schedule_plan(self) -> dict:
        """
        Set or update the schedule plan.

        Returns
        -------
        dict
            The save result for the or update the schedule plan.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_schedule_plan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_set_volume_schedule_config(self) -> dict:
        """
        Configure the volume schedule.

        Returns
        -------
        dict
            The configure result for the volume schedule.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_volume_schedule_config",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def btrfs_dedupe_stop(self) -> dict:
        """
        Stop the current operation.

        Returns
        -------
        dict
            The stop result for the current operation.
        """
        api_name = "SYNO.Storage.CGI.BtrfsDedupe"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "stop",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_disable_passive(self) -> dict:
        """
        Disable passive cache protection mode.

        Returns
        -------
        dict
            The disable result for the passive cache protection mode.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "disable_passive",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_enable_passive(self) -> dict:
        """
        Enable passive cache protection mode.

        Returns
        -------
        dict
            The enable result for the passive cache protection mode.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enable_passive",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_get_config(self) -> dict:
        """
        Get the current configuration.

        Returns
        -------
        dict
            The current configuration.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_config",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_get_status(self) -> dict:
        """
        Get the current operational status.

        Returns
        -------
        dict
            The current operational status.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_status",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_get_status_all(self) -> dict:
        """
        Get the status of all items.

        Returns
        -------
        dict
            The status of all items.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_status_all",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def cache_protection_update_config(self) -> dict:
        """
        Update the configuration.

        Returns
        -------
        dict
            The update result for the configuration.
        """
        api_name = "SYNO.Storage.CGI.Cache.Protection"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "update_config",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_do_data_scrubbing(self) -> dict:
        """
        Start a data scrubbing operation.

        Returns
        -------
        dict
            The start result for the data scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "do_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_do_disk_scan(self) -> dict:
        """
        Start a disk scan operation.

        Returns
        -------
        dict
            The start result for the disk scan operation.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "do_disk_scan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_ignore_data_scrubbing(self) -> dict:
        """
        Ignore/skip a data scrubbing operation.

        Returns
        -------
        dict
            The ignore result for the data scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "ignore_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_is_building(self) -> dict:
        """
        Check if the storage is currently building/rebuilding.

        Returns
        -------
        dict
            The check result for the if the storage is currently
            building/rebuilding.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "is_building",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_is_data_scrubbing(self) -> dict:
        """
        Check if data scrubbing is currently running.

        Returns
        -------
        dict
            The check result for the if data scrubbing is currently running.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "is_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_reboot_after_rebuild(self) -> dict:
        """
        Get or configure auto-reboot after rebuild.

        Returns
        -------
        dict
            The or configure auto-reboot after rebuild.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "reboot_after_rebuild",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_remove_ask_for_fsck(self) -> dict:
        """
        Clear the file-system check prompt.

        Returns
        -------
        dict
            The clear result for the file-system check prompt.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_ask_for_fsck",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_remove_ask_for_fsck_scan(self) -> dict:
        """
        Clear the fsck scan prompt.

        Returns
        -------
        dict
            The clear result for the fsck scan prompt.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_ask_for_fsck_scan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_remove_ask_for_remap_scan(self) -> dict:
        """
        Clear the remap scan prompt.

        Returns
        -------
        dict
            The clear result for the remap scan prompt.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_ask_for_remap_scan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_remove_ask_for_wcache_lost_data_scrubbing(self) -> dict:
        """
        Clear the write-cache lost data scrubbing prompt.

        Returns
        -------
        dict
            The clear result for the write-cache lost data scrubbing prompt.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_ask_for_wcache_lost_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def storage_check_should_ask_for_fsck_scan(self) -> dict:
        """
        Check whether an fsck scan prompt should be shown.

        Returns
        -------
        dict
            Whether an fsck scan prompt should be shown.
        """
        api_name = "SYNO.Storage.CGI.Check"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "should_ask_for_fsck_scan",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def detected_pool_assemble(self) -> dict:
        """
        Assemble/re-assemble a detected storage pool.

        Returns
        -------
        dict
            The assemble result for the detected storage pool.
        """
        api_name = "SYNO.Storage.CGI.DetectedPool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "assemble",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def detected_pool_remove(self) -> dict:
        """
        Remove a component.

        Returns
        -------
        dict
            The remove result for the component.
        """
        api_name = "SYNO.Storage.CGI.DetectedPool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def dual_enclosure_load(self) -> dict:
        """
        Load/retrieve all entries.

        Returns
        -------
        dict
            The entries.
        """
        api_name = "SYNO.Storage.CGI.DualEnclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "load",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_exp_fw_fail_get(self) -> dict:
        """
        Get expansion unit firmware failure information.

        Returns
        -------
        dict
            The expansion unit firmware failure information.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "exp_fw_fail_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_exp_fw_update(self) -> dict:
        """
        Update expansion unit firmware.

        Returns
        -------
        dict
            The update result for the expansion unit firmware.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "exp_fw_update",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_exp_fw_update_cancel_notify(self) -> dict:
        """
        Cancel expansion unit firmware update notification.

        Returns
        -------
        dict
            The cancel result for the expansion unit firmware update
            notification.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "exp_fw_update_cancel_notify",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_exp_fw_update_list_get(self) -> dict:
        """
        Get the list of available expansion unit firmware updates.

        Returns
        -------
        dict
            The list of available expansion unit firmware updates.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "exp_fw_update_list_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_exp_fw_update_status_get(self) -> dict:
        """
        Get the status of expansion unit firmware update.

        Returns
        -------
        dict
            The status of expansion unit firmware update.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "exp_fw_update_status_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_is_exp_connected(self) -> dict:
        """
        Check if the expansion unit is connected.

        Returns
        -------
        dict
            The check result for the if the expansion unit is connected.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "is_exp_connected",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_load(self) -> dict:
        """
        Load all enclosure information.

        Returns
        -------
        dict
            The enclosure information.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "load",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_exp_fw_fail_get(self) -> dict:
        """
        Get SHA expansion unit firmware failure information.

        Returns
        -------
        dict
            The SHA expansion unit firmware failure information.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_exp_fw_fail_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_exp_fw_update(self) -> dict:
        """
        Update SHA expansion unit firmware.

        Returns
        -------
        dict
            The update result for the SHA expansion unit firmware.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_exp_fw_update",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_exp_fw_update_cancel_notify(self) -> dict:
        """
        Cancel SHA expansion unit firmware update notification.

        Returns
        -------
        dict
            The cancel result for the SHA expansion unit firmware update
            notification.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_exp_fw_update_cancel_notify",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_exp_fw_update_list_get(self) -> dict:
        """
        List SHA expansion unit firmware updates available.

        Returns
        -------
        dict
            The SHA expansion unit firmware updates available.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_exp_fw_update_list_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_exp_fw_update_status_get(self) -> dict:
        """
        Get SHA expansion unit firmware update status.

        Returns
        -------
        dict
            The SHA expansion unit firmware update status.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_exp_fw_update_status_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def enclosure_sha_is_exp_connected(self) -> dict:
        """
        Check if the SHA expansion unit is connected.

        Returns
        -------
        dict
            The check result for the if the SHA expansion unit is connected.
        """
        api_name = "SYNO.Storage.CGI.Enclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sha_is_exp_connected",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_disable(self) -> dict:
        """
        Disable offline volume operations.

        Returns
        -------
        dict
            The disable result for the offline volume operations.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "disable",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_enable(self) -> dict:
        """
        Enable the feature.

        Returns
        -------
        dict
            The enable result for the feature.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enable",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_get_info(self) -> dict:
        """
        Get flash cache information.

        Returns
        -------
        dict
            The flash cache information.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_pack_for_ma(self) -> dict:
        """
        Package OAuth credentials for the mail account.

        Returns
        -------
        dict
            The package result for the OAuth credentials for the mail account.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pack_for_ma",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_repair(self) -> dict:
        """
        Repair/recover the entity.

        Returns
        -------
        dict
            The repair result for the entity.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "repair",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_reset(self) -> dict:
        """
        Reset the Taipei enclosure.

        Returns
        -------
        dict
            The reset result for the Taipei enclosure.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "reset",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_set_autounlock_key(self) -> dict:
        """
        Set an auto-unlock key for the encryption vault.

        Returns
        -------
        dict
            The save result for the auto-unlock key for the encryption vault.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_autounlock_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_set_for_ma(self) -> dict:
        """
        Set the person mail account for the Mail Account service.

        Returns
        -------
        dict
            The save result for the person mail account for the Mail Account
            service.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_for_ma",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_sync_to_passive(self) -> dict:
        """
        Sync data to the passive enclosure.

        Returns
        -------
        dict
            The sync result for the data to the passive enclosure.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "sync_to_passive",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_verify_passwd(self) -> dict:
        """
        Verify the encryption vault password.

        Returns
        -------
        dict
            The verify result for the encryption vault password.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "verify_passwd",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_unlock_enter_passwd(self) -> dict:
        """
        Enter passwd.

        Returns
        -------
        dict
            The enter result for the passwd.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault.UnlockMode"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enter_passwd",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_unlock_get_passwd_wrong_record(self) -> dict:
        """
        Get passwd wrong record.

        Returns
        -------
        dict
            The passwd wrong record.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault.UnlockMode"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_passwd_wrong_record",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def encryption_vault_unlock_skip_passwd(self) -> dict:
        """
        Skip passwd.

        Returns
        -------
        dict
            The skip result for the passwd.
        """
        api_name = "SYNO.Storage.CGI.EncryptionKeyVault.UnlockMode"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "skip_passwd",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_add_drive(self) -> dict:
        """
        Add an SSD drive to the flash cache.

        Returns
        -------
        dict
            The add result for the SSD drive to the flash cache.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "add_drive",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_advisor_history_get(self) -> dict:
        """
        Get the Security Advisor scan history.

        Returns
        -------
        dict
            The Security Advisor scan history.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "advisor_history_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_advisor_poll(self) -> dict:
        """
        Poll for Security Advisor scan progress.

        Returns
        -------
        dict
            The poll result for the for Security Advisor scan progress.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "advisor_poll",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_advisor_start(self) -> dict:
        """
        Start a Security Advisor security scan.

        Returns
        -------
        dict
            The start result for the Security Advisor security scan.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "advisor_start",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_advisor_stop(self) -> dict:
        """
        Stop a running Security Advisor scan.

        Returns
        -------
        dict
            The stop result for the running Security Advisor scan.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "advisor_stop",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_check_can_create(self) -> dict:
        """
        Check if a new user can be created.

        Returns
        -------
        dict
            The check result for the if a new user can be created.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_can_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_check_can_lock_space(self) -> dict:
        """
        Check if deduplication space can be locked.

        Returns
        -------
        dict
            The check result for the if deduplication space can be locked.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_can_lock_space",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_check_pin_metadata_and_rec_size(self) -> dict:
        """
        Check pinned metadata and record size settings.

        Returns
        -------
        dict
            The check result for the pinned metadata and record size settings.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_pin_metadata_and_rec_size",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_check_system_raid(self) -> dict:
        """
        Check system RAID configuration on the pool.

        Returns
        -------
        dict
            The check result for the system RAID configuration on the pool.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_system_raid",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_check_volume_abnormal_cant_create_cache(self) -> dict:
        """
        Check if a volume abnormality prevents cache creation.

        Returns
        -------
        dict
            The check result for the if a volume abnormality prevents cache
            creation.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_volume_abnormal_cant_create_cache",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_configure(self) -> dict:
        """
        Configure DSM FindMe (QuickConnect) settings.

        Returns
        -------
        dict
            The configure result for the DSM FindMe (QuickConnect) settings.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "configure",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_create_feasibility_hard_check(self) -> dict:
        """
        Run a feasibility check for pool creation.

        Returns
        -------
        dict
            The run result for the feasibility check for pool creation.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create_feasibility_hard_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_enable(self) -> dict:
        """
        Enable a flash cache.

        Returns
        -------
        dict
            The enable result for the flash cache.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enable",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_estimate_mem_size(self) -> dict:
        """
        Estimate memory requirements for pool operations.

        Returns
        -------
        dict
            The estimate result for the memory requirements for pool
            operations.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "estimate_mem_size",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_estimate_raid_size(self) -> dict:
        """
        Estimate the RAID size for a pool.

        Returns
        -------
        dict
            The estimate result for the RAID size for a pool.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "estimate_raid_size",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_is_redundancy_degraded(self) -> dict:
        """
        Check if pool redundancy is degraded.

        Returns
        -------
        dict
            The check result for the if pool redundancy is degraded.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "is_redundancy_degraded",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_remove(self) -> dict:
        """
        Remove SSDs from a flash cache.

        Returns
        -------
        dict
            The remove result for the SSDs from a flash cache.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_remove_cancel(self) -> dict:
        """
        Cancel a volume removal operation.

        Returns
        -------
        dict
            The cancel result for the volume removal operation.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_cancel",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_repair(self) -> dict:
        """
        Repair a flash cache.

        Returns
        -------
        dict
            The repair result for the flash cache.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "repair",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_replace(self) -> dict:
        """
        Replace SSDs in a flash cache.

        Returns
        -------
        dict
            The replace result for the SSDs in a flash cache.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "replace",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_shared_cache_config_get(self) -> dict:
        """
        Get the shared SSD cache configuration.

        Returns
        -------
        dict
            The shared SSD cache configuration.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "shared_cache_config_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def flashcache_shared_cache_config_set(self) -> dict:
        """
        Set the shared SSD cache configuration.

        Returns
        -------
        dict
            The save result for the shared SSD cache configuration.
        """
        api_name = "SYNO.Storage.CGI.Flashcache"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "shared_cache_config_set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_check_loop(self) -> dict:
        """
        Check the deduplication background loop status.

        Returns
        -------
        dict
            The check result for the deduplication background loop status.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_loop",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_delete_key(self) -> dict:
        """
        Delete an encryption key from the vault.

        Returns
        -------
        dict
            The delete result for the encryption key from the vault.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_erase_all_data(self) -> dict:
        """
        Erase all data on spare disks.

        Returns
        -------
        dict
            The erase result for the data on spare disks.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "erase_all_data",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_get(self) -> dict:
        """
        Get KMIP server configuration.

        Returns
        -------
        dict
            The KMIP server configuration.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_get_key_list(self) -> dict:
        """
        List all encryption keys in the vault.

        Returns
        -------
        dict
            The encryption keys in the vault.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_key_list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_get_server_hostname(self) -> dict:
        """
        Get the hostname of the storage server.

        Returns
        -------
        dict
            The hostname of the storage server.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_server_hostname",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_get_version_info(self) -> dict:
        """
        Get HA license version information.

        Returns
        -------
        dict
            The HA license version information.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_version_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_import_cert(self) -> dict:
        """
        Import a KMIP server certificate.

        Returns
        -------
        dict
            The import result for the KMIP server certificate.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "import_cert",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_import_server_ca(self) -> dict:
        """
        Import the KMIP server CA certificate.

        Returns
        -------
        dict
            The import result for the KMIP server CA certificate.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "import_server_ca",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_list_cert(self) -> dict:
        """
        List KMIP client certificates.

        Returns
        -------
        dict
            The KMIP client certificates.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list_cert",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_remove_cert(self) -> dict:
        """
        Remove a KMIP certificate.

        Returns
        -------
        dict
            The remove result for the KMIP certificate.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_cert",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_renew_cert(self) -> dict:
        """
        Renew a KMIP certificate.

        Returns
        -------
        dict
            The renew result for the KMIP certificate.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "renew_cert",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_set(self) -> dict:
        """
        Configure KMIP server settings.

        Returns
        -------
        dict
            The configure result for the KMIP server settings.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_set_cert(self) -> dict:
        """
        Set/configure a KMIP certificate.

        Returns
        -------
        dict
            The save result for the KMIP certificate.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_cert",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_test_conn(self) -> dict:
        """
        Test the KMIP server connection.

        Returns
        -------
        dict
            The test result for the KMIP server connection.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "test_conn",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def kmip_transfer_data(self) -> dict:
        """
        Transfer volume data to another location.

        Returns
        -------
        dict
            The transfer result for the volume data to another location.
        """
        api_name = "SYNO.Storage.CGI.KMIP"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "transfer_data",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_cancel_data_scrubbing(self) -> dict:
        """
        Cancel an ongoing data scrubbing operation.

        Returns
        -------
        dict
            The cancel result for the ongoing data scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "cancel_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_check_fast_repair(self) -> dict:
        """
        Check if a fast repair is possible on the pool.

        Returns
        -------
        dict
            The check result for the if a fast repair is possible on the pool.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "check_fast_repair",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_create(self) -> dict:
        """
        Create a new storage pool on the NAS.

        Returns
        -------
        dict
            The create result for the new storage pool on the NAS.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_data_scrubbing(self) -> dict:
        """
        Get/set data scrubbing status for the pool.

        Returns
        -------
        dict
            The data scrubbing status for the pool.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_data_scrubbing_plain(self) -> dict:
        """
        Run a plain data scrubbing operation (no dedupe).

        Returns
        -------
        dict
            The run result for the plain data scrubbing operation (no dedupe).
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "data_scrubbing_plain",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_deactivate(self) -> dict:
        """
        Deactivate the flash cache.

        Returns
        -------
        dict
            The deactivate result for the flash cache.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "deactivate",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_delete(self) -> dict:
        """
        Delete an existing storage pool (destructive - all data lost).

        Returns
        -------
        dict
            The delete result for the existing storage pool (destructive - all
            data lost).
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_edit_desc(self) -> dict:
        """
        Edit the description of a user account.

        Returns
        -------
        dict
            The edit result for the description of a user account.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "edit_desc",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_enum_resource(self) -> dict:
        """
        Enumerate resources within a storage pool.

        Returns
        -------
        dict
            The resources within a storage pool.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enum_resource",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_estimate_size(self) -> dict:
        """
        Estimate the resulting size after pool expansion.

        Returns
        -------
        dict
            The estimate result for the resulting size after pool expansion.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "estimate_size",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_expand_by_add_disk(self) -> dict:
        """
        Expand a storage pool by adding new disks.

        Returns
        -------
        dict
            The expand result for the storage pool by adding new disks.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_by_add_disk",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_expand_unallocated(self) -> dict:
        """
        Expand a pool using unallocated space.

        Returns
        -------
        dict
            The expand result for the pool using unallocated space.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_unallocated",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_expand_unfinished_shr(self) -> dict:
        """
        Resume an interrupted SHR expansion.

        Returns
        -------
        dict
            The resume result for the interrupted SHR expansion.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_unfinished_shr",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_get_setting(self) -> dict:
        """
        Get the flash cache settings.

        Returns
        -------
        dict
            The flash cache settings.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_setting",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_is_disk_detected_old_info(self) -> dict:
        """
        Check if a detected disk has old RAID information.

        Returns
        -------
        dict
            The check result for the if a detected disk has old RAID
            information.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "is_disk_detected_old_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_migrate(self) -> dict:
        """
        Migrate a storage pool to a different RAID type.

        Returns
        -------
        dict
            The migrate result for the storage pool to a different RAID type.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "migrate",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_pause_data_scrubbing(self) -> dict:
        """
        Pause an ongoing data scrubbing operation.

        Returns
        -------
        dict
            The pause result for the ongoing data scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pause_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_pre_delete_check(self) -> dict:
        """
        Check if a pool can be safely deleted.

        Returns
        -------
        dict
            The check result for the if a pool can be safely deleted.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pre_delete_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_reassemble(self) -> dict:
        """
        Re-assemble a pool from detected disks.

        Returns
        -------
        dict
            The re-assemble result for the pool from detected disks.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "reassemble",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_remove_missing_pool(self) -> dict:
        """
        Remove a missing storage pool.

        Returns
        -------
        dict
            The remove result for the missing storage pool.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_missing_pool",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_remove_raid_sb_cache(self) -> dict:
        """
        Remove RAID superblock cache.

        Returns
        -------
        dict
            The remove result for the RAID superblock cache.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "remove_raid_sb_cache",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_repair(self) -> dict:
        """
        Repair a degraded storage pool.

        Returns
        -------
        dict
            The repair result for the degraded storage pool.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "repair",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_replace(self) -> dict:
        """
        Replace a failing disk in a storage pool with a new one.

        Returns
        -------
        dict
            The replace result for the failing disk in a storage pool with a
            new one.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "replace",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_set_setting(self) -> dict:
        """
        Configure advanced storage pool settings.

        Returns
        -------
        dict
            The configure result for the advanced storage pool settings.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_setting",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def pool_update_raid_sb_cache(self) -> dict:
        """
        Update RAID superblock cache.

        Returns
        -------
        dict
            The update result for the RAID superblock cache.
        """
        api_name = "SYNO.Storage.CGI.Pool"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "update_raid_sb_cache",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def scrubbing_get_state(self, space_id: str) -> dict:
        """
        Get the current data scrubbing state for a storage space.

        Parameters
        ----------
        space_id : str
            Storage space/volume identifier to query scrubbing state for.

        Returns
        -------
        dict
            Scrubbing state for the specified space.
        """
        api_name = "SYNO.Storage.CGI.Scrubbing"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_state",
            "version": 1,
            "space_id": space_id,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_get_health_info(self) -> dict:
        """
        Get storage health information.

        Returns
        -------
        dict
            The storage health information.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_health_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_get_latest_online_drive_db_info(self) -> dict:
        """
        Get the latest online drive database info.

        Returns
        -------
        dict
            The latest online drive database info.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_latest_online_drive_db_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_get_smart_info(self) -> dict:
        """
        Get S.M.A.R.T. information for all disks.

        Returns
        -------
        dict
            The S.M.A.R.T. information for all disks.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_smart_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_list(self) -> dict:
        """
        List all entries.

        Returns
        -------
        dict
            The entries.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "list",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_secure_erase(self) -> dict:
        """
        Securely erase a disk in the pool.

        Returns
        -------
        dict
            The securely result for the erase a disk in the pool.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "secure_erase",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_smart_warning_get(self) -> dict:
        """
        Get S.M.A.R.T. warning settings.

        Returns
        -------
        dict
            The S.M.A.R.T. warning settings.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "smart_warning_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_smart_warning_set(self) -> dict:
        """
        Configure S.M.A.R.T. warning settings.

        Returns
        -------
        dict
            The configure result for the S.M.A.R.T. warning settings.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "smart_warning_set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def smart_update_smartctl_db(self) -> dict:
        """
        Update the smartctl drive database.

        Returns
        -------
        dict
            The update result for the smartctl drive database.
        """
        api_name = "SYNO.Storage.CGI.Smart"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "update_smartctl_db",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def spare_conf_get(self) -> dict:
        """
        Get detailed information.

        Returns
        -------
        dict
            The detailed information.
        """
        api_name = "SYNO.Storage.CGI.Spare.Conf"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def spare_conf_set(self) -> dict:
        """
        Set spare disk configuration.

        Returns
        -------
        dict
            The save result for the spare disk configuration.
        """
        api_name = "SYNO.Storage.CGI.Spare.Conf"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def taipei_enclosure_load(self) -> dict:
        """
        Load/retrieve all entries.

        Returns
        -------
        dict
            The entries.
        """
        api_name = "SYNO.Storage.CGI.TaipeiEnclosure"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "load",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_cancel_data_scrubbing(self) -> dict:
        """
        Cancel volume data scrubbing.

        Returns
        -------
        dict
            The cancel result for the volume data scrubbing.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "cancel_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_cancel_defrag(self) -> dict:
        """
        Cancel an ongoing defragmentation operation.

        Returns
        -------
        dict
            The cancel result for the ongoing defragmentation operation.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "cancel_defrag",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_cancel_fs_scrubbing(self) -> dict:
        """
        Cancel an ongoing file-system scrubbing operation.

        Returns
        -------
        dict
            The cancel result for the ongoing file-system scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "cancel_fs_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_change_recovery_key(self) -> dict:
        """
        Change the encryption key vault recovery key.

        Returns
        -------
        dict
            The change result for the encryption key vault recovery key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "change_recovery_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_clean_dek(self) -> dict:
        """
        Clean DEK (Data Encryption Key) entries.

        Returns
        -------
        dict
            The clean result for the DEK (Data Encryption Key) entries.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "clean_dek",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_convert_shr_to_pool(self) -> dict:
        """
        Convert SHR to a storage pool.

        Returns
        -------
        dict
            The convert result for the SHR to a storage pool.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "convert_shr_to_pool",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_convert_shr_without_drive(self) -> dict:
        """
        Convert SHR to a pool without adding drives.

        Returns
        -------
        dict
            The convert result for the SHR to a pool without adding drives.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "convert_shr_without_drive",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_create(self) -> dict:
        """
        Create a new volume on the NAS.

        Returns
        -------
        dict
            The create result for the new volume on the NAS.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_create_on_existing_pool(self) -> dict:
        """
        Create a volume on an existing pool.

        Returns
        -------
        dict
            The create result for the volume on an existing pool.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "create_on_existing_pool",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_data_scrubbing(self) -> dict:
        """
        Get/set data scrubbing status for the volume.

        Returns
        -------
        dict
            The data scrubbing status for the volume.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_defrag(self) -> dict:
        """
        Start a defragmentation operation.

        Returns
        -------
        dict
            The start result for the defragmentation operation.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "defrag",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_delete(self) -> dict:
        """
        Delete an existing volume (destructive).

        Returns
        -------
        dict
            The delete result for the existing volume (destructive).
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "delete",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_deploy_unused(self) -> dict:
        """
        Deploy unused disk space to a volume.

        Returns
        -------
        dict
            The deploy result for the unused disk space to a volume.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "deploy_unused",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_disable_space_usage(self) -> dict:
        """
        Disable Btrfs space usage tracking.

        Returns
        -------
        dict
            The disable result for the Btrfs space usage tracking.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "disable_space_usage",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_enable_space_usage(self) -> dict:
        """
        Enable Btrfs space usage tracking.

        Returns
        -------
        dict
            The enable result for the Btrfs space usage tracking.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enable_space_usage",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_enum_resource(self) -> dict:
        """
        Enumerate resources in a volume.

        Returns
        -------
        dict
            The resources in a volume.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "enum_resource",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_estimate_size(self) -> dict:
        """
        Estimate volume size after changes.

        Returns
        -------
        dict
            The estimate result for the volume size after changes.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "estimate_size",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_expand_by_add_disk(self) -> dict:
        """
        Expand a volume by adding disks.

        Returns
        -------
        dict
            The expand result for the volume by adding disks.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_by_add_disk",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_expand_pool_child(self) -> dict:
        """
        Expand a child of the storage pool.

        Returns
        -------
        dict
            The expand result for the child of the storage pool.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_pool_child",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_expand_unallocated(self) -> dict:
        """
        Expand a volume using unallocated space.

        Returns
        -------
        dict
            The expand result for the volume using unallocated space.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_unallocated",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_expand_unfinished_shr(self) -> dict:
        """
        Resume interrupted SHR volume expansion.

        Returns
        -------
        dict
            The resume result for the interrupted SHR volume expansion.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "expand_unfinished_shr",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_export_recovery_key(self) -> dict:
        """
        Export the encryption vault recovery key.

        Returns
        -------
        dict
            The export result for the encryption vault recovery key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "export_recovery_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_failover_keep_rw(self) -> dict:
        """
        Fail over to secondary enclosure while keeping read-write.

        Returns
        -------
        dict
            The fail result for the over to secondary enclosure while keeping
            read-write.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "failover_keep_rw",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_fs_info_on_pool_meta_set(self) -> dict:
        """
        Set file-system info on pool metadata.

        Returns
        -------
        dict
            The save result for the file-system info on pool metadata.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "fs_info_on_pool_meta_set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_fs_info_on_pool_meta_update(self) -> dict:
        """
        Update file-system info on pool metadata.

        Returns
        -------
        dict
            The update result for the file-system info on pool metadata.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "fs_info_on_pool_meta_update",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_fs_scrubbing(self) -> dict:
        """
        Start a file-system scrubbing operation.

        Returns
        -------
        dict
            The start result for the file-system scrubbing operation.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "fs_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_get_dump_volumes(self) -> dict:
        """
        Get dump/backup volume information for flash cache.

        Returns
        -------
        dict
            The dump/backup volume information for flash cache.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_dump_volumes",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_get_recovery_key(self) -> dict:
        """
        Get the encryption key vault recovery key.

        Returns
        -------
        dict
            The encryption key vault recovery key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_recovery_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_get_recovery_key_info(self) -> dict:
        """
        Get information about the vault recovery key.

        Returns
        -------
        dict
            The information about the vault recovery key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_recovery_key_info",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_get_space_usage(self) -> dict:
        """
        Get Btrfs deduplication space usage statistics.

        Returns
        -------
        dict
            The Btrfs deduplication space usage statistics.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "get_space_usage",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_migrate(self) -> dict:
        """
        Migrate a volume to a different configuration.

        Returns
        -------
        dict
            The migrate result for the volume to a different configuration.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "migrate",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_next_trim_time_get(self) -> dict:
        """
        Get the next scheduled TRIM time for a volume.

        Returns
        -------
        dict
            The next scheduled TRIM time for a volume.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "next_trim_time_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_pause_data_scrubbing(self) -> dict:
        """
        Pause volume data scrubbing.

        Returns
        -------
        dict
            The pause result for the volume data scrubbing.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pause_data_scrubbing",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_pre_delete_check(self) -> dict:
        """
        Check if a volume can be safely deleted.

        Returns
        -------
        dict
            The check result for the if a volume can be safely deleted.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pre_delete_check",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_repair(self) -> dict:
        """
        Repair a degraded volume.

        Returns
        -------
        dict
            The repair result for the degraded volume.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "repair",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_set_dek(self) -> dict:
        """
        Set a DEK (Data Encryption Key) entry.

        Returns
        -------
        dict
            The save result for the DEK (Data Encryption Key) entry.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_dek",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_set_setting(self) -> dict:
        """
        Configure advanced volume settings.

        Returns
        -------
        dict
            The configure result for the advanced volume settings.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "set_setting",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_ssd_trim_get(self) -> dict:
        """
        Get SSD TRIM configuration for the pool.

        Returns
        -------
        dict
            The SSD TRIM configuration for the pool.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "ssd_trim_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_ssd_trim_save(self) -> dict:
        """
        Save SSD TRIM configuration for the pool.

        Returns
        -------
        dict
            The save result for the SSD TRIM configuration for the pool.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "ssd_trim_save",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_transfer_to_rw(self) -> dict:
        """
        Transfer volume to read-write mode.

        Returns
        -------
        dict
            The transfer result for the volume to read-write mode.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "transfer_to_rw",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_unlock_by_recovery_key(self) -> dict:
        """
        Unlock the encryption vault using the recovery key.

        Returns
        -------
        dict
            The unlock result for the encryption vault using the recovery key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "unlock_by_recovery_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_unlock_by_vault(self) -> dict:
        """
        Unlock the encryption vault using a vault key.

        Returns
        -------
        dict
            The unlock result for the encryption vault using a vault key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "unlock_by_vault",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_unlock_by_vault_password_key(self) -> dict:
        """
        Unlock the encryption vault using a vault password key.

        Returns
        -------
        dict
            The unlock result for the encryption vault using a vault password
            key.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "unlock_by_vault_password_key",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_vol_extent_size_get(self) -> dict:
        """
        Get volume extent size configuration.

        Returns
        -------
        dict
            The volume extent size configuration.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "vol_extent_size_get",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_vol_extent_size_set(self) -> dict:
        """
        Set volume extent size configuration.

        Returns
        -------
        dict
            The save result for the volume extent size configuration.
        """
        api_name = "SYNO.Storage.CGI.Volume"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "vol_extent_size_set",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_installer_quick_create(self) -> dict:
        """
        Quick create.

        Returns
        -------
        dict
            The quick result for the create.
        """
        api_name = "SYNO.Storage.CGI.Volume.Installer"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "quick_create",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_installer_quick_create_precheck(self) -> dict:
        """
        Quick create precheck.

        Returns
        -------
        dict
            The quick result for the create precheck.
        """
        api_name = "SYNO.Storage.CGI.Volume.Installer"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "quick_create_precheck",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_offline_execute(self) -> dict:
        """
        Execute the pending offline volume operation.

        Returns
        -------
        dict
            The execute result for the pending offline volume operation.
        """
        api_name = "SYNO.Storage.CGI.Volume.OfflineOp"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "execute",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_offline_pre_estimate(self) -> dict:
        """
        Pre estimate.

        Returns
        -------
        dict
            The pre result for the estimate.
        """
        api_name = "SYNO.Storage.CGI.Volume.OfflineOp"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "pre_estimate",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)

    def volume_offline_stop(self) -> dict:
        """
        Stop the current operation.

        Returns
        -------
        dict
            The stop result for the current operation.
        """
        api_name = "SYNO.Storage.CGI.Volume.OfflineOp"
        info = self.core_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "stop",
            "version": 1,
        }
        return self.request_data(api_name, api_path, req_param)


class StorageDiskExtras(base_api.BaseApi):
    """
    Storage: disks, SMART and performance tests, firmware, volume state and system repair.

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
            Namespace, for example ``SYNO.Core.Storage.Disk.FWUpgrade``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The call result for the package namespace, walking the versions
            down on error 103.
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

    def sd_disk_get_smart_info(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the SMART information of a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SMART information of a disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_smart_info',
                              post=False, **params)

    def sd_disk_do_smart_test(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Start a SMART test on a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the SMART test on a disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'do_smart_test',
                              post=True, **params)

    def sd_disk_get_smart_test_log(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the SMART test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SMART test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_smart_test_log',
                              post=False, **params)

    def sd_disk_do_performance_test(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Start a performance test on a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the performance test on a disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'do_performance_test',
                              post=True, **params)

    def sd_disk_stop_performance_test(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Stop the performance test.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for the performance test.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'stop_performance_test',
                              post=True, **params)

    def sd_disk_get_performance_test_status(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Get the status of the performance test.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the performance test.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_performance_test_status',
                              post=False, **params)

    def sd_disk_get_performance_test_log(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the performance test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The performance test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_performance_test_log',
                              post=False, **params)

    def sd_disk_get_performance_test_info(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the performance test information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The performance test information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_performance_test_info',
                              post=False, **params)

    def sd_disk_do_adv_test(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Start an advanced test on a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the advanced test on a disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'do_adv_test',
                              post=True, **params)

    def sd_disk_get_adv_test_log(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the advanced test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The advanced test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_adv_test_log',
                              post=False, **params)

    def sd_disk_export_test_log(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Export the test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'export_test_log',
                              post=True, **params)

    def sd_disk_export_test_log_content(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Export the content of the test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the content of the test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'export_test_log_content',
                              post=True, **params)

    def sd_disk_get_synoblock(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the SynoBlock information of the disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SynoBlock information of the disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_synoblock',
                              post=False, **params)

    def sd_disk_get_disk_led_status(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the disk LED status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk LED status.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_disk_led_status',
                              post=False, **params)

    def sd_disk_set_disk_led_status(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Set the disk LED status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the disk LED status.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'set_disk_led_status',
                              post=True, **params)

    def sd_disk_test_deactivate_disk(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Test the deactivation of a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the deactivation of a disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'test_deactivate_disk',
                              post=False, **params)

    def sd_disk_deactivate_disk(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Deactivate a disk.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The deactivate result for the disk.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'deactivate_disk',
                              post=False, **params)

    def sd_disk_wcache_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the write cache settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The write cache settings under ``data`` (``wcache_en``).
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'wcache_get',
                              post=False, **params)

    def sd_disk_wcache_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Set the write cache settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the write cache settings.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'wcache_set',
                              post=False, **params)

    def sd_disk_disk_test_log_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the disk test log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk test log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'disk_test_log_get',
                              post=False, **params)

    def sd_disk_disk_health_prediction_log_get(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Get the disk health prediction log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk health prediction log.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'disk_health_prediction_log_get',
                              post=False, **params)

    def sd_disk_get_wdda_test_result(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Get the result of the WDDA test.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the WDDA test.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_wdda_test_result',
                              post=False, **params)

    def sd_disk_disk_partition_rescan(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Rescan the disk partitions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the disk partitions are rescaned.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'disk_partition_rescan',
                              post=False, **params)

    def sd_disk_disks_info_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the disk information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'disks_info_get',
                              post=False, **params)

    def sd_disk_upload_offlinekit(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Upload the offline kit.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the offline kit.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'upload_offlinekit',
                              post=True, **params)

    def sd_disk_get_offlinekit_ver(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the offline kit version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The offline kit version under ``data`` (``ver``).
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'get_offlinekit_ver',
                              post=False, **params)

    def sd_disk_list_detail(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the disks in detail.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disks in detail under ``data`` (``disks``).
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'list_detail',
                              post=False, **params)

    def sd_disk_load_local_info(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Load the local disk information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The local disk information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'load_local_info',
                              post=True, **params)

    def sd_disk_load_info(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Load the disk information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'load_info',
                              post=True, **params)

    def sd_disk_emit_info(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Emit the disk information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The emit result for the disk information.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'emit_info',
                              post=False, **params)

    def sd_disk_control_local_sofs_daemon(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Control the local SoFS daemon.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The control result for the local SoFS daemon.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'control_local_sofs_daemon',
                              post=False, **params)

    def sd_disk_control_sofs_daemon(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Control the SoFS daemon.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The control result for the SoFS daemon.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'control_sofs_daemon',
                              post=False, **params)

    def sd_disk_health_report_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the disk health report.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The disk health report under ``data`` (``content``,
            ``err_disk_cnt``).
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'health_report_get',
                              post=False, **params)

    def sd_disk_health_record_update(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Update the disk health record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the disk health record is updated.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'health_record_update',
                              post=False, **params)

    def sd_disk_check_ui_open(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Check whether the disk UI is open.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the disk UI is open.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'check_ui_open',
                              post=False, **params)

    def sd_disk_reset_metadata(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Reset the disk metadata.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reset result for the disk metadata.
        """
        api_name = 'SYNO.Core.Storage.Disk'
        return self._pkg_call(api_name, 'reset_metadata',
                              post=True, **params)

    def sd_fw_list_drive(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the drives available for the firmware upgrade.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The drives available for the firmware upgrade under ``data``
            (``access_network``, ``drives``).
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'list_drive',
                              post=False, **params)

    def sd_fw_list_drive_group(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the drive groups.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The drive groups.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'list_drive_group',
                              post=False, **params)

    def sd_fw_prepare(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Prepare the firmware upgrade.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the firmware upgrade.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'prepare',
                              post=True, **params)

    def sd_fw_get_latest_auto_upgrade_result(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Get the latest automatic upgrade result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The latest automatic upgrade result.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'get_latest_auto_upgrade_result',
                              post=False, **params)

    def sd_fw_prepare_group(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Prepare the firmware upgrade of a group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the firmware upgrade of a group.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'prepare_group',
                              post=True, **params)

    def sd_fw_get_upgrade_method(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the upgrade method.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade method.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'get_upgrade_method',
                              post=False, **params)

    def sd_fw_start_upgrade(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Start the firmware upgrade.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the firmware upgrade is started.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'start_upgrade',
                              post=True, **params)

    def sd_fw_get_firm_path(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the firmware path.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The firmware path.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'get_firm_path',
                              post=False, **params)

    def sd_fw_upgrade(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Upgrade the firmware.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade result for the firmware.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'upgrade',
                              post=False, **params)

    def sd_fw_defer_upgrade(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Defer the firmware upgrade.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the firmware upgrade is defered.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'defer_upgrade',
                              post=False, **params)

    def sd_fw_poll(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Poll the firmware upgrade.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The poll result for the firmware upgrade.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'poll',
                              post=False, **params)

    def sd_fw_check_continue(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Check whether the upgrade can continue.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            Whether the upgrade can continue.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'check_continue',
                              post=False, **params)

    def sd_fw_get_summary(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the firmware upgrade summary.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The firmware upgrade summary.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'get_summary',
                              post=False, **params)

    def sd_fw_cancel_send_notification(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Cancel the upgrade notification.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the upgrade notification.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'cancel_send_notification',
                              post=True, **params)

    def sd_fw_cancel_auto_launch(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Cancel the automatic launch.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the automatic launch.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'cancel_auto_launch',
                              post=True, **params)

    def sd_fw_send_notification(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Send the upgrade notification.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result for the upgrade notification.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'send_notification',
                              post=True, **params)

    def sd_fw_send_notification_group(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Send the upgrade notification of a group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result for the upgrade notification of a group.
        """
        api_name = 'SYNO.Core.Storage.Disk.FWUpgrade'
        return self._pkg_call(api_name, 'send_notification_group',
                              post=True, **params)

    def sd_cgi_load_bad_disks(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Load the list of bad disks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The list of bad disks under ``data`` (``not_compatible``,
            ``unhealthy``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'load_bad_disks',
                              post=True, **params)

    def sd_cgi_login_check(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Check the storage login.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the storage login.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'login_check',
                              post=False, **params)

    def sd_cgi_repair_sys_partition(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Repair the system partition.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The repair result for the system partition.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'repair_sys_partition',
                              post=True, **params)

    def sd_cgi_repair_system_partition(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Repair a system partition.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The repair result for the system partition.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'repair_system_partition',
                              post=True, **params)

    def sd_cgi_repair_system_partition_list(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        List the system partitions to repair.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The system partitions to repair.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'repair_system_partition_list',
                              post=True, **params)

    def sd_cgi_repair_rootbackup(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Repair the root backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The repair result for the root backup.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'repair_rootbackup',
                              post=True, **params)

    def sd_cgi_set_schedule_plan(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Set the schedule plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the schedule plan.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_schedule_plan',
                              post=True, **params)

    def sd_cgi_get_schedule_plan(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the schedule plan.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The schedule plan under ``data`` (``schedule``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_schedule_plan',
                              post=False, **params)

    def sd_cgi_set_resync_speed(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Set the resync speed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the resync speed.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_resync_speed',
                              post=True, **params)

    def sd_cgi_get_resync_speed(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the resync speed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The resync speed under ``data`` (``speed_max``, ``speed_min``,
            ``speed_option``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_resync_speed',
                              post=False, **params)

    def sd_cgi_set_data_scrubbing_schedule(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Set the data scrubbing schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the data scrubbing schedule.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_data_scrubbing_schedule',
                              post=True, **params)

    def sd_cgi_set_data_scrubbing_schedule_status(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Set the status of the data scrubbing schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the status of the data scrubbing schedule.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_data_scrubbing_schedule_status',
                              post=True, **params)

    def sd_cgi_set_fast_repair_config(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Set the fast repair configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the fast repair configuration.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_fast_repair_config',
                              post=True, **params)

    def sd_cgi_get_fast_repair_config(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the fast repair configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The fast repair configuration under ``data``
            (``is_auto_scrubbing_enable``, ``is_fast_repair_enable``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_fast_repair_config',
                              post=False, **params)

    def sd_cgi_set_auto_repair_config(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Set the auto repair configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the auto repair configuration.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_auto_repair_config',
                              post=True, **params)

    def sd_cgi_get_auto_repair_config(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the auto repair configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The auto repair configuration under ``data`` (``enable``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_auto_repair_config',
                              post=False, **params)

    def sd_cgi_get_sche_task_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the scheduled task list.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The scheduled task list under ``data`` (``data_scrubbing``,
            ``iron_wolf``, ``smart``, ``ssd_trim``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_sche_task_list',
                              post=False, **params)

    def sd_cgi_reload_raid_config(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Reload the RAID configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the RAID configuration is reloaded.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'reload_raid_config',
                              post=False, **params)

    def sd_cgi_get_space_reclaim_status(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the space reclaim status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The space reclaim status under ``data`` (``delay_end_time``,
            ``force_enable``, ``num_subvolume_remain``, ``state``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_space_reclaim_status',
                              post=False, **params)

    def sd_cgi_get_space_reclaim_schedule(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the space reclaim schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The space reclaim schedule under ``data`` (``delay_end_time``,
            ``run_time_option``, ``schedule_table``).
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_space_reclaim_schedule',
                              post=False, **params)

    def sd_cgi_set_space_reclaim_schedule(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Set the space reclaim schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the space reclaim schedule.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'set_space_reclaim_schedule',
                              post=True, **params)

    def sd_cgi_delay_space_reclaim(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Delay the space reclaim.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delay result for the space reclaim.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'delay_space_reclaim',
                              post=False, **params)

    def sd_cgi_delete_space_reclaim_background_task(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Delete the space reclaim background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the space reclaim background task is deleted.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'delete_space_reclaim_background_task',
                              post=True, **params)

    def sd_cgi_get_mib_collector_result(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the result of the MIB collector.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of the MIB collector.
        """
        api_name = 'SYNO.Storage.CGI.Storage'
        return self._pkg_call(api_name, 'get_mib_collector_result',
                              post=False, **params)
