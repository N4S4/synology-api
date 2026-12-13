"""Synology Core hardware/media/package service API (SYNO.Core.*)."""

from __future__ import annotations
import json
from typing import Optional
from . import base_api


def hw_request_params(info: dict[str, object], method: str,
                      **params: object) -> dict[str, object]:
    """
    Build the parameters of a `SYNO.Core.Hardware.*` call.

    Two classes build hardware payloads (`SysInfo` in core_sys_info and
    `CoreServiceHW` here) and one of them drifted: the LED brightness write
    lived in both, with a different namespace and a different payload. Keeping
    the envelope in one place stops that from happening again.

    Parameters
    ----------
    info : dict[str, object]
        The API entry from the wrapper's API list (`path`, `maxVersion`).
    method : str
        The method name to call.
    **params : object
        Method parameters, values already serialized as the API expects.

    Returns
    -------
    dict[str, object]
        The parameter dict to pass to `request_data`.
    """
    return {'version': info['maxVersion'], 'method': method, **params}


def led_brightness_set_params(send, api_name: str, info: dict[str, object],
                              brightness: int,
                              schedule: Optional[str] = None
                              ) -> dict[str, object]:
    """
    Build the parameters of `SYNO.Core.Hardware.Led.Brightness` `set`.

    The 168-character `schedule` has to travel as a JSON string: sent bare, a
    schedule made only of digits is parsed as a number and the NAS answers 3790
    (`fail to set led brightness config`). `led_brightness` is accepted bare or
    quoted.

    Parameters
    ----------
    send : callable
        `request_data` bound to the calling instance, used to read the current
        schedule when none is given.
    api_name : str
        The namespace name.
    info : dict[str, object]
        The API entry (`path`, `maxVersion`).
    brightness : int
        LED brightness level, one of the values the namespace reports in
        `get_static_data`.
    schedule : str, optional
        The 168-character schedule. When omitted the current one is re-applied,
        so a brightness change keeps the existing timetable.

    Returns
    -------
    dict[str, object]
        The parameter dict for the `set` call.

    Raises
    ------
    ValueError
        If the read-back carries no schedule, or the schedule is not 168
        characters long.
    """
    if schedule is None:
        current = send(api_name, info['path'], hw_request_params(info, 'get'))
        data = current.get('data') if isinstance(current, dict) else None
        if not isinstance(data, dict) or 'schedule' not in data:
            raise ValueError(
                'cannot read the current LED schedule from the NAS')
        schedule = str(data['schedule'])
    if len(schedule) != 168:
        raise ValueError('schedule must be 168 characters '
                         f'(7 days x 24 hours), got {len(schedule)}')
    return hw_request_params(info, 'set', led_brightness=brightness,
                             schedule=json.dumps(schedule))


class CoreServiceHW(base_api.BaseApi):
    """Core hardware/media/package: Group, Hardware, ISCSI, Media, OAuth, Package, PortFwd."""

    # SYNO.Core.Group extras
    # ------------------------------------------------------------------

    def group_extra_admin_get(self) -> dict[str, object] | str:
        """
        Get extra admin group settings.

        Returns
        -------
        dict[str, object] or str
            Result of the group extra admin get operation.
        """
        api_name = 'SYNO.Core.Group.ExtraAdmin'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def group_member_list(self, group: str) -> dict[str, object] | str:
        """
        List members of a group.

        Parameters
        ----------
        group : str
            The group value.

        Returns
        -------
        dict[str, object] or str
            Result of the group member list operation.
        """
        api_name = 'SYNO.Core.Group.Member'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'list', 'group': group})

    def group_valid_local_admin_get(self) -> dict[str, object] | str:
        """
        Get valid local admin information.

        Returns
        -------
        dict[str, object] or str
            Result of the group valid local admin get operation.
        """
        api_name = 'SYNO.Core.Group.ValidLocalAdmin'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.Hardware extras
    # ------------------------------------------------------------------

    def hardware_lcm_get(self) -> dict[str, object] | str:
        """
        Get LCD monitor panel settings.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware lcm get operation.
        """
        api_name = 'SYNO.Core.Hardware.LCM'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_led_brightness_get(self) -> dict[str, object] | str:
        """
        Read the LED brightness and its schedule.

        The same setting the DSM Control Panel shows under Hardware and Power,
        LED brightness: the level, and the weekly timetable that decides when
        the LEDs shine. ``schedule`` is 168 characters, seven days of
        twenty-four hours, one character per hour, ``'1'`` meaning on, so the
        answer only reads if you know that layout.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``led_brightness`` is the stored
            level and ``schedule`` the 168-character timetable. The levels the
            model accepts come from
            :meth:`hardware_led_brightness_static_data`.
        """
        api_name = 'SYNO.Core.Hardware.Led.Brightness'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_led_brightness_set(self, brightness: int,
                                    schedule: Optional[str] = None
                                    ) -> dict[str, object] | str:
        """
        Set the LED brightness configuration.

        Writes the level and the weekly timetable together, so a level change
        has to carry a schedule with it: when ``schedule`` is omitted the
        current one is read first and sent back untouched, which is what the
        Control Panel slider does.

        The payload is ``led_brightness`` plus the 168-character ``schedule``
        (7 days x 24 hours, one character per hour, ``'1'`` = LED on). Both
        travel as JSON literals inside the form body, so ``schedule`` has to be
        a JSON string: sent bare, a schedule made only of digits is parsed as a
        number and the NAS refuses the write with error 3790.
        ``led_brightness`` is accepted bare or quoted.

        Parameters
        ----------
        brightness : int
            LED brightness level, one of the values
            :meth:`hardware_led_brightness_static_data` reports for this model.
        schedule : str, optional
            The 168-character schedule. When omitted the current configuration
            is read first and re-applied, so a brightness change keeps the
            existing schedule.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write and does not echo the new
            configuration: read it back with
            :meth:`hardware_led_brightness_get`.

        Raises
        ------
        ValueError
            If the schedule is not 168 characters long.
        """
        api_name = 'SYNO.Core.Hardware.Led.Brightness'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            led_brightness_set_params(self.request_data, api_name, info,
                                      brightness, schedule))

    def hardware_led_brightness_set_current(self, brightness: int
                                            ) -> dict[str, object] | str:
        """
        Change the LED brightness right now, without storing it.

        This is what the Control Panel slider calls while it is being dragged.
        It answers ``success`` and :meth:`hardware_led_brightness_get` keeps
        reporting the old level, so a read-back that has not moved proves
        nothing. Use :meth:`hardware_led_brightness_set` for a change meant to
        survive a reboot.

        Parameters
        ----------
        brightness : int
            LED brightness level for this moment, one of the values
            :meth:`hardware_led_brightness_static_data` reports.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the change and does not echo the level.
        """
        api_name = 'SYNO.Core.Hardware.Led.Brightness'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'],
                                  'method': 'set_current_brightness',
                                  'led_brightness': brightness})

    def hardware_led_brightness_static_data(self) -> dict[str, object] | str:
        """
        Read the brightness range this model supports.

        The values the brightness writes accept, and the level the NAS falls
        back to when the setting is reset. Worth calling before a write: the
        range is not the same on every model.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``min``, ``max`` and ``default``,
            model dependent: 0 to 3 on the desktop models this was read from.
        """
        api_name = 'SYNO.Core.Hardware.Led.Brightness'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'],
                                  'method': 'get_static_data'})

    def hardware_beep_control_get(self) -> dict[str, object] | str:
        """
        Read the beep settings and what the model supports.

        Two kinds of key come back. The settings currently stored, such as
        ``fan_fail``, ``volume_crash``, ``poweron_beep`` and ``poweroff_beep``,
        together with the events this hardware also reports (module failure,
        SAS link failure, reset). And the ``support_*`` flags, which are the
        model's own statement of which beeps it can make: a setting can come
        back as ``true`` while its support flag is ``false``, and then there is
        nothing to turn on.

        Returns
        -------
        dict[str, object] or str
            The response, with the settings and the ``support_*`` flags under
            ``data``.
        """
        api_name = 'SYNO.Core.Hardware.BeepControl'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 hw_request_params(info, 'get'))

    def hardware_beep_control_set(self, fan_fail: bool = True,
                                  volume_crash: bool = True,
                                  poweron_beep: bool = True,
                                  poweroff_beep: bool = True
                                  ) -> dict[str, object] | str:
        """
        Set the four beep options the Control Panel exposes.

        Writes these four and nothing else: the other events a model reports,
        such as module failure, SAS link failure or the reset beep, are not
        part of this call. All four default to ``True``, so calling it with no
        argument turns them all on.

        Parameters
        ----------
        fan_fail : bool, optional
            Beep when a fan fails. Defaults to True.
        volume_crash : bool, optional
            Beep when a volume crashes. Defaults to True.
        poweron_beep : bool, optional
            Beep when the NAS starts. Defaults to True.
        poweroff_beep : bool, optional
            Beep when the NAS shuts down. Defaults to True.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the stored settings back
            with :meth:`hardware_beep_control_get`.
        """
        api_name = 'SYNO.Core.Hardware.BeepControl'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            hw_request_params(info, 'set',
                              fan_fail=str(fan_fail).lower(),
                              volume_crash=str(volume_crash).lower(),
                              poweron_beep=str(poweron_beep).lower(),
                              poweroff_beep=str(poweroff_beep).lower()))

    def hardware_fan_speed_get(self) -> dict[str, object] | str:
        """
        Read the fan mode and what this hardware reports about its cooling.

        The mode the NAS drives its fans with, plus the model's own notes: the
        fan type code, whether it is a cool fan model, and whether every disk
        has already reported a temperature failure.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``dual_fan_speed`` is the mode in use
            (``'coolfan'`` on the unit read), ``fan_type`` is a model code,
            ``fan_support_adjust_by_ext_nic`` says whether an expansion card can
            change the curve, and ``cool_fan`` with ``all_disk_temp_fail`` come
            back as ``'yes'`` or ``'no'`` strings rather than booleans.
        """
        api_name = 'SYNO.Core.Hardware.FanSpeed'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 hw_request_params(info, 'get'))

    def hardware_fan_speed_set(self, fan_speed: str = 'quietfan'
                               ) -> dict[str, object] | str:
        """
        Set the fan mode.

        Writes ``dual_fan_speed``, the same field :meth:`hardware_fan_speed_get`
        reports, so read the current mode before changing it.

        Parameters
        ----------
        fan_speed : str, optional
            Fan mode, using the strings the get reports for
            ``dual_fan_speed``, such as ``'coolfan'``. Defaults to 'quietfan'.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the mode back with
            :meth:`hardware_fan_speed_get`.
        """
        api_name = 'SYNO.Core.Hardware.FanSpeed'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            hw_request_params(info, 'set', dual_fan_speed=fan_speed))

    def hardware_zram_get(self) -> dict[str, object] | str:
        """
        Report whether memory compression is on.

        ZRAM keeps part of the swap compressed in RAM instead of writing it to a
        disk: it costs CPU and saves disk writes. The flag is the same switch the
        set writes.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``enable_zram`` is ``True`` when
            compression is on.
        """
        api_name = 'SYNO.Core.Hardware.ZRAM'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 hw_request_params(info, 'get'))

    def hardware_zram_set(self, enable_zram: bool = True
                          ) -> dict[str, object] | str:
        """
        Turn memory compression on or off.

        Parameters
        ----------
        enable_zram : bool, optional
            ``True`` to keep swap compressed in RAM, ``False`` to stop.
            Defaults to True.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the flag back with
            :meth:`hardware_zram_get`.
        """
        api_name = 'SYNO.Core.Hardware.ZRAM'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            hw_request_params(info, 'set',
                              enable_zram=str(enable_zram).lower()))

    def hardware_power_recovery_get(self) -> dict[str, object] | str:
        """
        Read the power recovery and Wake-on-LAN settings.

        What the NAS does once the power comes back, and which network
        interfaces answer a magic packet to wake it.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``rc_power_config`` is ``True`` when
            the NAS restarts by itself after a power failure, ``wol`` lists one
            entry per interface with an ``idx`` and an ``enable`` flag, ``wol1``
            repeats the first entry alone, and ``internal_lan_num`` is how many
            internal LAN ports the model has.
        """
        api_name = 'SYNO.Core.Hardware.PowerRecovery'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 hw_request_params(info, 'get'))

    def hardware_power_recovery_set(self,
                                    restart_auto_after_issue: bool = True,
                                    wake_on_lan: bool = False
                                    ) -> dict[str, object] | str:
        """
        Set when the NAS restarts by itself, and Wake-on-LAN.

        Sends ``rc_power_config`` and ``wol1`` only, so on a model with more than
        one internal port the others are not part of this call.

        Parameters
        ----------
        restart_auto_after_issue : bool, optional
            Restart by itself once the power comes back. Defaults to True.
        wake_on_lan : bool, optional
            Answer Wake-on-LAN on the first internal LAN port. Defaults to
            False.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the settings back with
            :meth:`hardware_power_recovery_get`.
        """
        api_name = 'SYNO.Core.Hardware.PowerRecovery'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            hw_request_params(
                info, 'set',
                rc_power_config=str(restart_auto_after_issue).lower(),
                wol1=str(wake_on_lan).lower()))

    def hardware_hibernation_get(self) -> dict[str, object] | str:
        """
        Read the hibernation timers and what is excluded from it.

        How long the drives have to stay idle before they spin down, how deep the
        sleep goes, and the blacklist of devices that must not be allowed to
        sleep.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``internal_hd_idletime`` and
            ``usb_idletime`` are minutes, with 0 meaning hibernation is off,
            ``hibernation_blacklist`` and ``sata_dsleep_blacklist`` name the
            excluded devices (``'none'`` when there are none),
            ``sata_deep_sleep`` and ``eunit_deep_sleep`` hold the deep sleep
            timers, and the ``support_*`` flags say which of these the model
            offers.
        """
        api_name = 'SYNO.Core.Hardware.Hibernation'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 hw_request_params(info, 'get'))

    def hardware_hibernation_set(self, internal_hd_idletime: int = 0,
                                 usb_idletime: int = 0
                                 ) -> dict[str, object] | str:
        """
        Set the hibernation idle timers.

        Both timers default to 0, which disables hibernation: calling this with
        no argument turns it off.

        Parameters
        ----------
        internal_hd_idletime : int, optional
            Idle minutes before the internal drives hibernate, 0 disables it.
            Defaults to 0.
        usb_idletime : int, optional
            Idle minutes before the USB drives hibernate, 0 disables it.
            Defaults to 0.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the timers back with
            :meth:`hardware_hibernation_get`.
        """
        api_name = 'SYNO.Core.Hardware.Hibernation'
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info['path'],
            hw_request_params(info, 'set',
                              internal_hd_idletime=internal_hd_idletime,
                              usb_idletime=usb_idletime))

    def hardware_memory_layout_get(self) -> dict[str, object] | str:
        """
        Get memory layout information.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware memory layout get operation.
        """
        api_name = 'SYNO.Core.Hardware.MemoryLayout'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_need_reboot_get(self) -> dict[str, object] | str:
        """
        Check if a reboot is required.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware need reboot get operation.
        """
        api_name = 'SYNO.Core.Hardware.NeedReboot'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_oob_management_get(self) -> dict[str, object] | str:
        """
        Get out-of-band management (IPMI/BMC) settings.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware oob management get operation.
        """
        api_name = 'SYNO.Core.Hardware.OOBManagement'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_remote_fan_status_get(self) -> dict[str, object] | str:
        """
        Get remote fan status.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware remote fan status get operation.
        """
        api_name = 'SYNO.Core.Hardware.RemoteFanStatus'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_spectre_meltdown_get(self) -> dict[str, object] | str:
        """
        Get Spectre/Meltdown mitigation status.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware spectre meltdown get operation.
        """
        api_name = 'SYNO.Core.Hardware.SpectreMeltdown'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def hardware_video_transcoding_get(self) -> dict[str, object] | str:
        """
        Get hardware video transcoding capability.

        Returns
        -------
        dict[str, object] or str
            Result of the hardware video transcoding get operation.
        """
        api_name = 'SYNO.Core.Hardware.VideoTranscoding'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.ISCSI extras
    # ------------------------------------------------------------------

    def iscsi_fc_target_get(self) -> dict[str, object] | str:
        """
        Get Fibre Channel target settings.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi fc target get operation.
        """
        api_name = 'SYNO.Core.ISCSI.FCTarget'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def iscsi_host_get(self) -> dict[str, object] | str:
        """
        Get iSCSI host settings.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi host get operation.
        """
        api_name = 'SYNO.Core.ISCSI.Host'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def iscsi_lunbkp_get(self) -> dict[str, object] | str:
        """
        Get iSCSI LUN backup settings.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi lunbkp get operation.
        """
        api_name = 'SYNO.Core.ISCSI.Lunbkp'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def iscsi_node_get(self) -> dict[str, object] | str:
        """
        Get iSCSI node information.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi node get operation.
        """
        api_name = 'SYNO.Core.ISCSI.Node'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def iscsi_replication_get(self) -> dict[str, object] | str:
        """
        Get iSCSI replication settings.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi replication get operation.
        """
        api_name = 'SYNO.Core.ISCSI.Replication'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def iscsi_vmware_get(self) -> dict[str, object] | str:
        """
        Get iSCSI VMware integration settings.

        Returns
        -------
        dict[str, object] or str
            Result of the iscsi vmware get operation.
        """
        api_name = 'SYNO.Core.ISCSI.VMware'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.MediaIndexing
    # ------------------------------------------------------------------

    def media_indexing_get(self) -> dict[str, object] | str:
        """
        Get media indexing settings.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing get operation.
        """
        api_name = 'SYNO.Core.MediaIndexing'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def media_indexing_set(self, **kwargs) -> dict[str, object] | str:
        """
        Set media indexing settings.

        Parameters
        ----------
        **kwargs : object
            Additional DSM API parameters for the set operation.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing set operation.
        """
        api_name = 'SYNO.Core.MediaIndexing'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        req_param.update(kwargs)
        return self.request_data(api_name, info['path'], req_param)

    def media_indexing_index_folder_get(self) -> dict[str, object] | str:
        """
        Get indexed folder list.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing index folder get operation.
        """
        api_name = 'SYNO.Core.MediaIndexing.IndexFolder'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def media_indexing_media_converter_get(self) -> dict[str, object] | str:
        """
        Get media converter settings.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing media converter get operation.
        """
        api_name = 'SYNO.Core.MediaIndexing.MediaConverter'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def media_indexing_scheduler_get(self) -> dict[str, object] | str:
        """
        Get media indexing scheduler settings.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing scheduler get operation.
        """
        api_name = 'SYNO.Core.MediaIndexing.Scheduler'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def media_indexing_thumbnail_quality_get(self) -> dict[str, object] | str:
        """
        Get thumbnail quality settings.

        Returns
        -------
        dict[str, object] or str
            Result of the media indexing thumbnail quality get operation.
        """
        api_name = 'SYNO.Core.MediaIndexing.ThumbnailQuality'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.MyDSCenter
    # ------------------------------------------------------------------

    def mydscenter_get(self) -> dict[str, object] | str:
        """
        Get MyDS Center settings.

        Returns
        -------
        dict[str, object] or str
            Result of the mydscenter get operation.
        """
        api_name = 'SYNO.Core.MyDSCenter'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def mydscenter_account_get(self) -> dict[str, object] | str:
        """
        Get MyDS Center account information.

        Returns
        -------
        dict[str, object] or str
            Result of the mydscenter account get operation.
        """
        api_name = 'SYNO.Core.MyDSCenter.Account'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def mydscenter_login(self, username: str, password: str) -> dict[str, object] | str:
        """
        Login to MyDS Center.

        Parameters
        ----------
        username : str
            The username value.
        password : str
            The password value.

        Returns
        -------
        dict[str, object] or str
            Result of the mydscenter login operation.
        """
        api_name = 'SYNO.Core.MyDSCenter.Login'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'login',
                                  'username': username, 'password': password}, method='post')

    def mydscenter_logout(self) -> dict[str, object] | str:
        """
        Logout from MyDS Center.

        Returns
        -------
        dict[str, object] or str
            Result of the mydscenter logout operation.
        """
        api_name = 'SYNO.Core.MyDSCenter.Logout'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'logout'})

    def mydscenter_purchase_get(self) -> dict[str, object] | str:
        """
        Get MyDS Center purchase information.

        Returns
        -------
        dict[str, object] or str
            Result of the mydscenter purchase get operation.
        """
        api_name = 'SYNO.Core.MyDSCenter.Purchase'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.NormalUser
    # ------------------------------------------------------------------

    def normal_user_get(self) -> dict[str, object] | str:
        """
        Get normal user settings.

        Returns
        -------
        dict[str, object] or str
            Result of the normal user get operation.
        """
        api_name = 'SYNO.Core.NormalUser'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def normal_user_login_notify_get(self) -> dict[str, object] | str:
        """
        Get normal user login notification settings.

        Returns
        -------
        dict[str, object] or str
            Result of the normal user login notify get operation.
        """
        api_name = 'SYNO.Core.NormalUser.LoginNotify'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.OAuth
    # ------------------------------------------------------------------

    def oauth_scope_get(self) -> dict[str, object] | str:
        """
        Get OAuth scope settings.

        Returns
        -------
        dict[str, object] or str
            Result of the oauth scope get operation.
        """
        api_name = 'SYNO.Core.OAuth.Scope'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def oauth_server_get(self) -> dict[str, object] | str:
        """
        Get OAuth server settings.

        Returns
        -------
        dict[str, object] or str
            Result of the oauth server get operation.
        """
        api_name = 'SYNO.Core.OAuth.Server'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def oauth_server_set(self, **kwargs) -> dict[str, object] | str:
        """
        Set OAuth server settings.

        Parameters
        ----------
        **kwargs : object
            Additional DSM API parameters for the set operation.

        Returns
        -------
        dict[str, object] or str
            Result of the oauth server set operation.
        """
        api_name = 'SYNO.Core.OAuth.Server'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        req_param.update(kwargs)
        return self.request_data(api_name, info['path'], req_param)

    # ------------------------------------------------------------------
    # SYNO.Core.Package extras
    # ------------------------------------------------------------------

    def package_auto_upgrade_progress_get(self) -> dict[str, object] | str:
        """
        Get package auto-upgrade progress.

        Returns
        -------
        dict[str, object] or str
            Result of the package auto upgrade progress get operation.
        """
        api_name = 'SYNO.Core.Package.AutoUpgrade.Progress'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_control(self, package_id: str, action: str) -> dict[str, object] | str:
        """
        Control a package (start/stop).

        Parameters
        ----------
        package_id : str
            The package id value.
        action : str
            The action value.

        Returns
        -------
        dict[str, object] or str
            Result of the package control operation.
        """
        api_name = 'SYNO.Core.Package.Control'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': action, 'id': package_id})

    def package_fake_iframe_get(self) -> dict[str, object] | str:
        """
        Get package fake iframe info.

        Returns
        -------
        dict[str, object] or str
            Result of the package fake iframe get operation.
        """
        api_name = 'SYNO.Core.Package.FakeIFrame'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_feed_list(self) -> dict[str, object] | str:
        """
        List package feeds.

        Returns
        -------
        dict[str, object] or str
            Result of the package feed list operation.
        """
        api_name = 'SYNO.Core.Package.Feed'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'list'})

    def package_feed_set(self, **kwargs) -> dict[str, object] | str:
        """
        Set package feed settings.

        Parameters
        ----------
        **kwargs : object
            Additional DSM API parameters for the set operation.

        Returns
        -------
        dict[str, object] or str
            Result of the package feed set operation.
        """
        api_name = 'SYNO.Core.Package.Feed'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        req_param.update(kwargs)
        return self.request_data(api_name, info['path'], req_param)

    def package_legal_prerelease_get(self) -> dict[str, object] | str:
        """
        Get package pre-release legal agreement status.

        Returns
        -------
        dict[str, object] or str
            Result of the package legal prerelease get operation.
        """
        api_name = 'SYNO.Core.Package.Legal.PreRelease'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_log_get(self, package_id: Optional[str] = None) -> dict[str, object] | str:
        """
        Get package log entries.

        Parameters
        ----------
        package_id : str, optional
            The package id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package log get operation.
        """
        api_name = 'SYNO.Core.Package.Log'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'get'}
        if package_id:
            req_param['id'] = package_id
        return self.request_data(api_name, info['path'], req_param)

    def package_myds_get(self) -> dict[str, object] | str:
        """
        Get MyDS package info.

        Returns
        -------
        dict[str, object] or str
            Result of the package myds get operation.
        """
        api_name = 'SYNO.Core.Package.MyDS'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_myds_purchase_get(self) -> dict[str, object] | str:
        """
        Get MyDS package purchase info.

        Returns
        -------
        dict[str, object] or str
            Result of the package myds purchase get operation.
        """
        api_name = 'SYNO.Core.Package.MyDS.Purchase'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_progress_get(self, task_id: Optional[str] = None) -> dict[str, object] | str:
        """
        Get package installation/upgrade progress.

        Parameters
        ----------
        task_id : str, optional
            The task id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package progress get operation.
        """
        api_name = 'SYNO.Core.Package.Progress'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'get'}
        if task_id:
            req_param['taskid'] = task_id
        return self.request_data(api_name, info['path'], req_param)

    def package_screenshot_get(self, package_id: str) -> dict[str, object] | str:
        """
        Get package screenshots.

        Parameters
        ----------
        package_id : str
            The package id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package screenshot get operation.
        """
        api_name = 'SYNO.Core.Package.Screenshot'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get', 'id': package_id})

    def package_screenshot_server_get(self, package_id: str) -> dict[str, object] | str:
        """
        Get package screenshot from server.

        Parameters
        ----------
        package_id : str
            The package id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package screenshot server get operation.
        """
        api_name = 'SYNO.Core.Package.Screenshot.Server'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get', 'id': package_id})

    def package_setting_update_get(self) -> dict[str, object] | str:
        """
        Get package update settings.

        Returns
        -------
        dict[str, object] or str
            Result of the package setting update get operation.
        """
        api_name = 'SYNO.Core.Package.Setting.Update'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def package_thumb_get(self, package_id: str) -> dict[str, object] | str:
        """
        Get package thumbnail.

        Parameters
        ----------
        package_id : str
            The package id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package thumb get operation.
        """
        api_name = 'SYNO.Core.Package.Thumb'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get', 'id': package_id})

    def package_thumb_server_get(self, package_id: str) -> dict[str, object] | str:
        """
        Get package thumbnail from server.

        Parameters
        ----------
        package_id : str
            The package id value.

        Returns
        -------
        dict[str, object] or str
            Result of the package thumb server get operation.
        """
        api_name = 'SYNO.Core.Package.Thumb.Server'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get', 'id': package_id})

    # ------------------------------------------------------------------
    # SYNO.Core.PersonalNotification
    # ------------------------------------------------------------------

    def personal_notification_device_get(self) -> dict[str, object] | str:
        """
        Get personal notification device settings.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification device get operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Device'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def personal_notification_event_get(self) -> dict[str, object] | str:
        """
        Get personal notification events.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification event get operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Event'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def personal_notification_filter_get(self) -> dict[str, object] | str:
        """
        Get personal notification filter settings.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification filter get operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Filter'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def personal_notification_filter_set(self, **kwargs) -> dict[str, object] | str:
        """
        Set personal notification filter settings.

        Parameters
        ----------
        **kwargs : object
            Additional DSM API parameters for the set operation.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification filter set operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Filter'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        req_param.update(kwargs)
        return self.request_data(api_name, info['path'], req_param)

    def personal_notification_mobile_get(self) -> dict[str, object] | str:
        """
        Get personal notification mobile settings.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification mobile get operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Mobile'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def personal_notification_settings_get(self) -> dict[str, object] | str:
        """
        Get personal notification settings.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification settings get operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Settings'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def personal_notification_settings_set(self, **kwargs) -> dict[str, object] | str:
        """
        Set personal notification settings.

        Parameters
        ----------
        **kwargs : object
            Additional DSM API parameters for the set operation.

        Returns
        -------
        dict[str, object] or str
            Result of the personal notification settings set operation.
        """
        api_name = 'SYNO.Core.PersonalNotification.Settings'
        info = self.gen_list[api_name]
        req_param = {'version': info['maxVersion'], 'method': 'set'}
        req_param.update(kwargs)
        return self.request_data(api_name, info['path'], req_param)

    # ------------------------------------------------------------------
    # SYNO.Core.PhotoViewer
    # ------------------------------------------------------------------

    def photo_viewer_get(self) -> dict[str, object] | str:
        """
        Get photo viewer settings.

        Returns
        -------
        dict[str, object] or str
            Result of the photo viewer get operation.
        """
        api_name = 'SYNO.Core.PhotoViewer'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
    # SYNO.Core.PortForwarding extras
    # ------------------------------------------------------------------

    def port_forwarding_get(self) -> dict[str, object] | str:
        """
        Get port forwarding settings.

        Returns
        -------
        dict[str, object] or str
            Result of the port forwarding get operation.
        """
        api_name = 'SYNO.Core.PortForwarding'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def port_forwarding_compatibility_get(self) -> dict[str, object] | str:
        """
        Get port forwarding compatibility status.

        Returns
        -------
        dict[str, object] or str
            Result of the port forwarding compatibility get operation.
        """
        api_name = 'SYNO.Core.PortForwarding.Compatibility'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def port_forwarding_router_info_get(self) -> dict[str, object] | str:
        """
        Get router information for port forwarding.

        Returns
        -------
        dict[str, object] or str
            Result of the port forwarding router info get operation.
        """
        api_name = 'SYNO.Core.PortForwarding.RouterInfo'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def port_forwarding_router_list(self) -> dict[str, object] | str:
        """
        List detected routers.

        Returns
        -------
        dict[str, object] or str
            Result of the port forwarding router list operation.
        """
        api_name = 'SYNO.Core.PortForwarding.RouterList'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    def port_forwarding_rules_serv_get(self) -> dict[str, object] | str:
        """
        Get service-based port forwarding rules.

        Returns
        -------
        dict[str, object] or str
            Result of the port forwarding rules serv get operation.
        """
        api_name = 'SYNO.Core.PortForwarding.Rules.Serv'
        info = self.gen_list[api_name]
        return self.request_data(api_name, info['path'],
                                 {'version': info['maxVersion'], 'method': 'get'})

    # ------------------------------------------------------------------
