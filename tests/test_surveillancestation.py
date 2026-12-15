"""Request contract tests for the Surveillance Station module.

Each test pins the version the call asks for and the parameters it sends. The
namespace maximum is set higher than the version in use, so a change that goes
back to asking for `maxVersion` fails here instead of shipping a call that
answers 103.

The classes at the end cover the calls that were already in the wrapper and
were asking for the namespace maximum, or sending parameters that did not
exist. Two of the calls are sent as POST: they carry a JSON block in the body,
and as a query string the server answers 502.
"""

import json
import unittest
from unittest.mock import MagicMock, patch

from synology_api.surveillancestation import SurveillanceStation


API_LIST = {
    'SYNO.SurveillanceStation.AddOns': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Alert.Setting': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.AppCenter': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.AudioPattern': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Camera': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Camera.Schedule.CustomDetection': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Camera.Wizard': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.CameraCap': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.DetectionEvent': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.EventCenter.Event': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Fisheye': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Hybrid': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.IOModule': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.IPSpeaker': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.IPSpeaker.Broadcast': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.IPSpeaker.Group': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.IVA.CountingTaskGroup': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Info': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Layout': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.License': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Log': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.PersonalSettings.Image': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.PersonalSettings.Layout': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Preload': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Recording': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Recording.Bookmark': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.RecordingPicker': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Share': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.SnapShot': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Sort': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.System': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.TaskQueue': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Transactions.Device': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.Transactions.Transaction': {'path': 'entry.cgi', 'maxVersion': 20},
    'SYNO.SurveillanceStation.YoutubeLive': {'path': 'entry.cgi', 'maxVersion': 20},
}


def _make_instance():
    """Create a SurveillanceStation instance with mocked auth and session."""
    with patch('synology_api.surveillancestation.base_api.BaseApi.__init__',
               return_value=None):
        instance = SurveillanceStation.__new__(SurveillanceStation)

    instance.gen_list = API_LIST
    instance.request_data = MagicMock(
        return_value={'success': True, 'data': {}})
    return instance


class TestRecoveredCalls(unittest.TestCase):
    """Contract tests for the calls added from the browser session."""

    def setUp(self):
        self.instance = _make_instance()

    def assert_call(self, api_name, params):
        self.instance.request_data.assert_called_with(
            api_name,
            API_LIST[api_name]['path'],
            params,
        )

    def test_get_apps_status(self):
        self.instance.get_apps_status(lang='x')
        self.assert_call(
            'SYNO.SurveillanceStation.AddOns',
            {
                'version': 1,
                'method': 'GetAppsStatus',
                'lang': 'x',
            },
        )

    def test_list_app_center_apps(self):
        self.instance.list_app_center_apps(includeCMSSync=True)
        self.assert_call(
            'SYNO.SurveillanceStation.AppCenter',
            {
                'version': 1,
                'method': 'List',
                'includeCMSSync': True,
            },
        )

    def test_app_center_operation(self):
        self.instance.app_center_operation(id=1, operation='x')
        self.assert_call(
            'SYNO.SurveillanceStation.AppCenter',
            {
                'version': 1,
                'method': 'Operation',
                'id': 1,
                'operation': 'x',
            },
        )

    def test_list_audio_patterns(self):
        self.instance.list_audio_patterns(blGetSortInfo=True, blReset=True)
        self.assert_call(
            'SYNO.SurveillanceStation.AudioPattern',
            {
                'version': 1,
                'method': 'List',
                'blGetSortInfo': True,
                'blReset': True,
            },
        )

    def test_delete_camera(self):
        self.instance.delete_camera(
            idList=['x'], keepRecording=True, blIncludeDeletedCam=True)
        self.assert_call(
            'SYNO.SurveillanceStation.Camera',
            {
                'version': 9,
                'method': 'Delete',
                'idList': json.dumps(['x']),
                'keepRecording': True,
                'blIncludeDeletedCam': True,
            },
        )

    def test_enum_filter_data(self):
        self.instance.enum_filter_data()
        self.assert_call(
            'SYNO.SurveillanceStation.Camera',
            {
                'version': 8,
                'method': 'EnumFilterData',
            },
        )

    def test_custom_detection_ext_device_enum(self):
        self.instance.custom_detection_ext_device_enum(ds_id=1, camera_id=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Camera.Schedule.CustomDetection',
            {
                'version': 1,
                'method': 'ExtDeviceEnum',
                'ds_id': 1,
                'camera_id': 1,
            },
        )

    def test_batch_add_progress_done(self):
        self.instance.batch_add_progress_done(pid=1, camIdList=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Camera.Wizard',
            {
                'version': 1,
                'method': 'BatAddProgressDone',
                'pid': 1,
                'camIdList': json.dumps(['x']),
            },
        )

    def test_batch_add_check(self):
        self.instance.batch_add_check(camDSList=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Camera.Wizard',
            {
                'version': 3,
                'method': 'CamBatAddCheck',
                'camDSList': json.dumps(['x']),
            },
        )

    def test_batch_add_save_easy(self):
        self.instance.batch_add_save_easy(camGeneralParams=['x'], camDevDependentParamsList=[
                                          'x'], SkipStoragePathExistCheck=True)
        self.assert_call(
            'SYNO.SurveillanceStation.Camera.Wizard',
            {
                'version': 1,
                'method': 'CamBatAddSaveEasy',
                'camGeneralParams': json.dumps(['x']),
                'camDevDependentParamsList': json.dumps(['x']),
                'SkipStoragePathExistCheck': True,
            },
        )

    def test_get_batch_save_progress(self):
        self.instance.get_batch_save_progress(pid=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Camera.Wizard',
            {
                'version': 1,
                'method': 'GetBatSaveProgress',
                'pid': 1,
            },
        )

    def test_get_batch_verify_info(self):
        self.instance.get_batch_verify_info(pid=1, offset=1)
        self.assert_call(
            'SYNO.SurveillanceStation.CameraCap',
            {
                'version': 1,
                'method': 'CamBatAddVerifyGetInfo',
                'pid': 1,
                'offset': 1,
            },
        )

    def test_start_batch_verify(self):
        self.instance.start_batch_verify(
            blAuthByDefUserPass=True, blGetSnapShot=True)
        self.assert_call(
            'SYNO.SurveillanceStation.CameraCap',
            {
                'version': 1,
                'method': 'CamBatAddVerifyStart',
                'blAuthByDefUserPass': True,
                'blGetSnapShot': True,
            },
        )

    def test_get_camera_capabilities(self):
        self.instance.get_camera_capabilities(
            vendor='x', model='x', channel=1, firmware='x', camId=1, blAppendCamId=True)
        self.assert_call(
            'SYNO.SurveillanceStation.CameraCap',
            {
                'version': 1,
                'method': 'CamCap',
                'vendor': 'x',
                'model': 'x',
                'channel': 1,
                'firmware': 'x',
                'camId': 1,
                'blAppendCamId': True,
            },
        )

    def test_list_camera_capabilities(self):
        self.instance.list_camera_capabilities(camList=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.CameraCap',
            {
                'version': 1,
                'method': 'CamCapList',
                'camList': json.dumps(['x']),
            },
        )

    def test_get_detection_event_setting(self):
        self.instance.get_detection_event_setting()
        self.assert_call(
            'SYNO.SurveillanceStation.DetectionEvent',
            {
                'version': 1,
                'method': 'GetSetting',
            },
        )

    def test_detection_event_migrating_status(self):
        self.instance.detection_event_migrating_status()
        self.assert_call(
            'SYNO.SurveillanceStation.DetectionEvent',
            {
                'version': 1,
                'method': 'MigratingStatus',
            },
        )

    def test_set_detection_event_setting(self):
        self.instance.set_detection_event_setting(log_archive_cfg=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.DetectionEvent',
            {
                'version': 1,
                'method': 'SetSetting',
                'log_archive_cfg': json.dumps(['x']),
            },
        )

    def test_event_center_capability(self):
        self.instance.event_center_capability()
        self.assert_call(
            'SYNO.SurveillanceStation.EventCenter.Event',
            {
                'version': 1,
                'method': 'Capability',
            },
        )

    def test_list_event_center_events(self):
        self.instance.list_event_center_events(camera_ids=[
                                               'x'], start_time=1, end_time=1, event_type=1, locked_only=True, order_by_start_time=1, limit=1)
        self.assert_call(
            'SYNO.SurveillanceStation.EventCenter.Event',
            {
                'version': 1,
                'method': 'List',
                'camera_ids': ['x'],
                'start_time': 1,
                'end_time': 1,
                'event_type': 1,
                'locked_only': True,
                'order_by_start_time': 1,
                'limit': 1,
            },
        )

    def test_load_fisheye(self):
        self.instance.load_fisheye(camIdList=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Fisheye',
            {
                'version': 1,
                'method': 'Load',
                'camIdList': json.dumps(['x']),
            },
        )

    def test_enum_ip_speakers(self):
        self.instance.enum_ip_speakers()
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'Enum',
            },
        )

    def test_enum_ip_speaker_groups(self):
        self.instance.enum_ip_speaker_groups()
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Group',
            {
                'version': 1,
                'method': 'Enum',
            },
        )

    def test_list_counting_task_groups(self):
        self.instance.list_counting_task_groups()
        self.assert_call(
            'SYNO.SurveillanceStation.IVA.CountingTaskGroup',
            {
                'version': 1,
                'method': 'List',
            },
        )

    def test_get_login_info(self):
        self.instance.get_login_info()
        self.assert_call(
            'SYNO.SurveillanceStation.Info',
            {
                'version': 1,
                'method': 'GetLoginInfo',
            },
        )

    def test_list_layouts(self):
        self.instance.list_layouts(appType=1, blIncludePlaybackPriv=True)
        self.assert_call(
            'SYNO.SurveillanceStation.Layout',
            {
                'version': 2,
                'method': 'List',
                'appType': 1,
                'blIncludePlaybackPriv': True,
            },
        )

    def test_batch_check_license_quota(self):
        self.instance.batch_check_license_quota(camList=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.License',
            {
                'version': 1,
                'method': 'BatCheckQuota',
                'camList': json.dumps(['x']),
            },
        )

    def test_add_log_from_plugin(self):
        self.instance.add_log_from_plugin(
            itemId=1, logType=1, param1='x', param2='x', param3='x', param4='x')
        self.assert_call(
            'SYNO.SurveillanceStation.Log',
            {
                'version': 2,
                'method': 'AddLogFromPlugin',
                'itemId': 1,
                'logType': 1,
                'param1': 'x',
                'param2': 'x',
                'param3': 'x',
                'param4': 'x',
            },
        )

    def test_save_personal_image(self):
        self.instance.save_personal_image(clientType=1, data=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.PersonalSettings.Image',
            {
                'version': 1,
                'method': 'Save',
                'clientType': 1,
                'data': json.dumps(['x']),
            },
        )

    def test_preload_camera_model_capabilities(self):
        self.instance.preload_camera_model_capabilities(blAppendCamId=True)
        self.assert_call(
            'SYNO.SurveillanceStation.Preload',
            {
                'version': 1,
                'method': 'CamModelCapPreload',
                'blAppendCamId': True,
            },
        )

    def test_list_bookmarks(self):
        self.instance.list_bookmarks(content=['x'], limit=1, start=1, timestamp=1, endtime=1, lock=1, dayRangeFrom=1,
                                     dayRangeTo=1, archId=1, blOverLapped=True, mergelist=True, keyword='x', startIdMap=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Recording.Bookmark',
            {
                'version': 2,
                'method': 'ListBookmark',
                'content': json.dumps(['x']),
                'limit': 1,
                'start': 1,
                'timestamp': 1,
                'endtime': 1,
                'lock': 1,
                'dayRangeFrom': 1,
                'dayRangeTo': 1,
                'archId': 1,
                'blOverLapped': True,
                'mergelist': True,
                'keyword': 'x',
                'startIdMap': json.dumps(['x']),
            },
        )

    def test_list_shares(self):
        self.instance.list_shares(sharePriv=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Share',
            {
                'version': 1,
                'method': 'List',
                'sharePriv': 1,
            },
        )

    def test_list_recording_shares(self):
        self.instance.list_recording_shares(
            dsId=1, blIncldMigrating=True, blIncldEncUnmount=True, blIncldRemoteAbnormal=True)
        self.assert_call(
            'SYNO.SurveillanceStation.Share',
            {
                'version': 1,
                'method': 'ListRecShare',
                'dsId': 1,
                'blIncldMigrating': True,
                'blIncldEncUnmount': True,
                'blIncldRemoteAbnormal': True,
            },
        )

    def test_get_firmware_info(self):
        self.instance.get_firmware_info()
        self.assert_call(
            'SYNO.SurveillanceStation.System',
            {
                'version': 1,
                'method': 'GetFirmwareInfo',
            },
        )

    def test_get_system_info(self):
        self.instance.get_system_info()
        self.assert_call(
            'SYNO.SurveillanceStation.System',
            {
                'version': 1,
                'method': 'Info',
            },
        )

    def test_get_system_time(self):
        self.instance.get_system_time()
        self.assert_call(
            'SYNO.SurveillanceStation.System',
            {
                'version': 1,
                'method': 'TimeGet',
            },
        )


class TestLaterSessionCalls(unittest.TestCase):
    """Contract tests for the calls added from the later session capture."""

    def setUp(self):
        self.instance = _make_instance()

    def assert_call(self, api_name, params, **kwargs):
        self.instance.request_data.assert_called_with(
            api_name,
            API_LIST[api_name]['path'],
            params,
            **kwargs,
        )

    def test_get_alert_advanced_setting(self):
        self.instance.get_alert_advanced_setting()
        self.assert_call(
            'SYNO.SurveillanceStation.Alert.Setting',
            {
                'version': 1,
                'method': 'GetAdvSetting',
            },
        )

    def test_set_camera_parameter(self):
        self.instance.set_camera_parameter(camId=1, volume=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Camera',
            {
                'version': 8,
                'method': 'SetParameter',
                'camId': 1,
                'volume': 1,
            },
        )

    def test_get_hybrid_login_info(self):
        self.instance.get_hybrid_login_info()
        self.assert_call(
            'SYNO.SurveillanceStation.Hybrid',
            {
                'version': 1,
                'method': 'GetLoginInfo',
            },
        )

    def test_enum_io_module_log(self):
        self.instance.enum_io_module_log(
            offset=1,
            limit=1,
            dsId=1,
            srcType=1,
            ioModuleIds='x',
            port='x',
            from_time=1,
            to=1,
            eventType='x',
            keyword='x',
            blTotalCntOnly=True,
        )
        self.assert_call(
            'SYNO.SurveillanceStation.IOModule',
            {
                'version': 1,
                'method': 'EnumLog',
                'offset': 1,
                'limit': 1,
                'dsId': 1,
                'srcType': 1,
                'ioModuleIds': 'x',
                'port': 'x',
                'from': 1,
                'to': 1,
                'eventType': 'x',
                'keyword': 'x',
                'blTotalCntOnly': True,
            },
        )

    def test_get_io_module_archive_setting(self):
        self.instance.get_io_module_archive_setting()
        self.assert_call(
            'SYNO.SurveillanceStation.IOModule',
            {
                'version': 1,
                'method': 'GetArchiveSetting',
            },
        )

    def test_count_io_module_log_by_category(self):
        self.instance.count_io_module_log_by_category(
            blTotalCntOnly=True,
            dateFmt='x',
            dsId=1,
            srcType=1,
            ioModuleIds='x',
            port='x',
            from_time=1,
            to=1,
            eventType='x',
            keyword='x',
            limit=1,
            timezoneOffset=1,
        )
        self.assert_call(
            'SYNO.SurveillanceStation.IOModule',
            {
                'version': 1,
                'method': 'LogCountByCategory',
                'blTotalCntOnly': True,
                'dateFmt': 'x',
                'dsId': 1,
                'srcType': 1,
                'ioModuleIds': 'x',
                'port': 'x',
                'from': 1,
                'to': 1,
                'eventType': 'x',
                'keyword': 'x',
                'limit': 1,
                'timezoneOffset': 1,
            },
        )

    def test_set_io_module_archive_setting(self):
        self.instance.set_io_module_archive_setting(log_archive_cfg=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.IOModule',
            {
                'version': 1,
                'method': 'SetArchiveSetting',
                'log_archive_cfg': json.dumps(['x']),
            },
        )

    def test_count_ip_speaker_by_category(self):
        self.instance.count_ip_speaker_by_category(
            start=1,
            limit=1,
            blIncludeDeleted=True,
            needMask=True,
            dateFmt='x',
        )
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'CountByCategory',
                'start': 1,
                'limit': 1,
                'blIncludeDeleted': True,
                'needMask': True,
                'dateFmt': 'x',
            },
        )

    def test_delete_ip_speaker(self):
        self.instance.delete_ip_speaker(ipSpeakerIds='x')
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'Delete',
                'ipSpeakerIds': 'x',
            },
        )

    def test_disable_ip_speaker(self):
        self.instance.disable_ip_speaker(ipSpeakerIds='x')
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'Disable',
                'ipSpeakerIds': 'x',
            },
        )

    def test_enum_ip_speaker_vendor_model(self):
        self.instance.enum_ip_speaker_vendor_model()
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'EnumVendorModel',
            },
        )

    def test_get_ip_speaker_capabilities(self):
        self.instance.get_ip_speaker_capabilities(vendor='x', model='x')
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'GetCap',
                'vendor': 'x',
                'model': 'x',
            },
        )

    def test_save_ip_speaker(self):
        self.instance.save_ip_speaker(
            id=1,
            dsId=1,
            actFromHost=True,
            name='x',
            ip='x',
            port=1,
            vendor='x',
            model='x',
            audioCodec=1,
            userName='x',
            sipId='x',
            isKeepOutputSetting=True,
            audioOutGain=1,
            isPairedCamEnabled=True,
            pairedCamId=1,
            liveviewAudioSource='x',
            timeServer='x',
        )
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker',
            {
                'version': 1,
                'method': 'Save',
                'id': 1,
                'dsId': 1,
                'actFromHost': True,
                'name': 'x',
                'ip': 'x',
                'port': 1,
                'vendor': 'x',
                'model': 'x',
                'audioCodec': 1,
                'userName': 'x',
                'sipId': 'x',
                'isKeepOutputSetting': True,
                'audioOutGain': 1,
                'isPairedCamEnabled': True,
                'pairedCamId': 1,
                'liveviewAudioSource': 'x',
                'timeServer': 'x',
            },
        )

    def test_delete_ip_speaker_broadcast(self):
        self.instance.delete_ip_speaker_broadcast(ids='x')
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Broadcast',
            {
                'version': 1,
                'method': 'Delete',
                'ids': 'x',
            },
        )

    def test_enum_ip_speaker_broadcasts(self):
        self.instance.enum_ip_speaker_broadcasts()
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Broadcast',
            {
                'version': 1,
                'method': 'Enum',
            },
        )

    def test_save_ip_speaker_broadcast(self):
        self.instance.save_ip_speaker_broadcast(ipSpeakerBroadcast=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Broadcast',
            {
                'version': 1,
                'method': 'Save',
                'ipSpeakerBroadcast': json.dumps(['x']),
            },
        )

    def test_update_ip_speaker_broadcast_status(self):
        self.instance.update_ip_speaker_broadcast_status(ids='x', status=1)
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Broadcast',
            {
                'version': 1,
                'method': 'UpdateStatus',
                'ids': 'x',
                'status': 1,
            },
        )

    def test_delete_ip_speaker_group(self):
        self.instance.delete_ip_speaker_group(grpIds='x')
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Group',
            {
                'version': 1,
                'method': 'Delete',
                'grpIds': 'x',
            },
        )

    def test_save_ip_speaker_group(self):
        self.instance.save_ip_speaker_group(
            id=1,
            name='x',
            description='x',
            pairedCamId=1,
            grpIpSpeakers=['x'],
        )
        self.assert_call(
            'SYNO.SurveillanceStation.IPSpeaker.Group',
            {
                'version': 1,
                'method': 'Save',
                'id': 1,
                'name': 'x',
                'description': 'x',
                'pairedCamId': 1,
                'grpIpSpeakers': json.dumps(['x']),
            },
        )

    def test_load_personal_layout_setting(self):
        self.instance.load_personal_layout_setting(client_type=1)
        self.assert_call(
            'SYNO.SurveillanceStation.PersonalSettings.Layout',
            {
                'version': 1,
                'method': 'LoadSetting',
                'client_type': 1,
            },
        )

    def test_save_personal_layout_setting(self):
        self.instance.save_personal_layout_setting(
            lastLayoutId=1,
            client_type=1,
        )
        self.assert_call(
            'SYNO.SurveillanceStation.PersonalSettings.Layout',
            {
                'version': 1,
                'method': 'SaveSetting',
                'lastLayoutId': 1,
                'client_type': 1,
            },
        )

    def test_get_recording_label_setting(self):
        self.instance.get_recording_label_setting(eventType=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Recording',
            {
                'version': 5,
                'method': 'GetLabelSetting',
                'eventType': 1,
            },
        )

    def test_get_recording_thumbnail(self):
        self.instance.get_recording_thumbnail(eventInfo=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Recording',
            {
                'version': 5,
                'method': 'GetThumbnail',
                'eventInfo': json.dumps(['x']),
            },
            method='post',
        )

    def test_search_available_dates(self):
        self.instance.search_available_dates(
            start=1,
            day_count=1,
            timezoneOffset=1,
            dstInfo='x',
            UserId=1,
            content='x',
        )
        self.assert_call(
            'SYNO.SurveillanceStation.RecordingPicker',
            {
                'version': 1,
                'method': 'SearchAvaiDate',
                'start': 1,
                'day_count': 1,
                'timezoneOffset': 1,
                'dstInfo': 'x',
                'UserId': 1,
                'content': 'x',
            },
            method='post',
        )

    def test_check_share_privilege(self):
        self.instance.check_share_privilege(shareName='x')
        self.assert_call(
            'SYNO.SurveillanceStation.Share',
            {
                'version': 1,
                'method': 'CheckSharePriv',
                'shareName': 'x',
            },
        )

    def test_list_share_usage(self):
        self.instance.list_share_usage(ShareId=1)
        self.assert_call(
            'SYNO.SurveillanceStation.Share',
            {
                'version': 1,
                'method': 'ListShareUsage',
                'ShareId': 1,
            },
        )

    def test_snapshot_migrating_status(self):
        self.instance.snapshot_migrating_status()
        self.assert_call(
            'SYNO.SurveillanceStation.SnapShot',
            {
                'version': 1,
                'method': 'MigratingStatus',
            },
        )

    def test_set_sort_order(self):
        self.instance.set_sort_order(moduleName='x', sortInfo='x')
        self.assert_call(
            'SYNO.SurveillanceStation.Sort',
            {
                'version': 1,
                'method': 'Set',
                'moduleName': 'x',
                'sortInfo': 'x',
            },
        )

    def test_list_task_queue(self):
        self.instance.list_task_queue(isReading=True, nonRecMode=True)
        self.assert_call(
            'SYNO.SurveillanceStation.TaskQueue',
            {
                'version': 1,
                'method': 'List',
                'isReading': True,
                'nonRecMode': True,
            },
        )

    def test_clear_task_queue(self):
        self.instance.clear_task_queue()
        self.assert_call(
            'SYNO.SurveillanceStation.TaskQueue',
            {
                'version': 1,
                'method': 'Clear',
            },
        )

    def test_count_transaction_devices_by_category(self):
        self.instance.count_transaction_devices_by_category(
            start=1,
            limit=1,
            needMask=True,
            dateFmt='x',
        )
        self.assert_call(
            'SYNO.SurveillanceStation.Transactions.Device',
            {
                'version': 1,
                'method': 'CountByCategory',
                'start': 1,
                'limit': 1,
                'needMask': True,
                'dateFmt': 'x',
            },
        )

    def test_count_transactions_by_category(self):
        self.instance.count_transactions_by_category(
            blTotalCntOnly=True,
            dateFmt='x',
            start=1,
            limit=1,
            filterDev=True,
            timezoneOffset=1,
            needMask=True,
        )
        self.assert_call(
            'SYNO.SurveillanceStation.Transactions.Transaction',
            {
                'version': 1,
                'method': 'CountByCategory',
                'blTotalCntOnly': True,
                'dateFmt': 'x',
                'start': 1,
                'limit': 1,
                'filterDev': True,
                'timezoneOffset': 1,
                'needMask': True,
            },
        )

    def test_get_transaction_advanced_conf(self):
        self.instance.get_transaction_advanced_conf()
        self.assert_call(
            'SYNO.SurveillanceStation.Transactions.Transaction',
            {
                'version': 1,
                'method': 'GetAdvancedConf',
            },
        )

    def test_get_transaction_archive_conf(self):
        self.instance.get_transaction_archive_conf()
        self.assert_call(
            'SYNO.SurveillanceStation.Transactions.Transaction',
            {
                'version': 1,
                'method': 'GetArchiveConf',
            },
        )

    def test_set_transaction_advanced_conf(self):
        self.instance.set_transaction_advanced_conf(pos_advanced_cfg=['x'])
        self.assert_call(
            'SYNO.SurveillanceStation.Transactions.Transaction',
            {
                'version': 1,
                'method': 'SetAdvancedConf',
                'pos_advanced_cfg': json.dumps(['x']),
            },
        )

    def test_get_youtube_live_status(self):
        self.instance.get_youtube_live_status()
        self.assert_call(
            'SYNO.SurveillanceStation.YoutubeLive',
            {
                'version': 1,
                'method': 'GetConnectStatus',
            },
        )


class TestSurveillanceStationVersions(unittest.TestCase):
    """Tests for the version each method sends.

    DSM advertises the newest version of a namespace, not of its methods, so a
    method that only exists at an older version answers 103 when asked for the
    namespace maximum. These tests pin the version that answers.
    """

    def setUp(self):
        self.instance = _make_instance()

    def assert_request(self, api_name, params):
        self.instance.request_data.assert_called_with(
            api_name,
            API_LIST[api_name]['path'],
            params,
        )

    def test_check_addon_status_uses_version_1(self):
        self.instance.check_addon_status(service=1)
        self.assert_request(
            'SYNO.SurveillanceStation.AddOns',
            {'version': 1, 'method': 'CheckEnableDone', 'service': 1},
        )

    def test_keep_event_play_alive_uses_version_5(self):
        self.instance.keep_event_play_alive()
        self.assert_request(
            'SYNO.SurveillanceStation.Recording',
            {'version': 5, 'method': 'Keepalive'},
        )

    def test_load_settings_in_advanced_tab_uses_version_4(self):
        self.instance.load_settings_in_advanced_tab()
        self.assert_request(
            'SYNO.SurveillanceStation.Recording',
            {'version': 4, 'method': 'LoadAdvanced'},
        )

    def test_apply_settings_advance_tab_uses_version_4(self):
        self.instance.apply_settings_advance_tab(rotateUnrecogCam=True)
        self.assert_request(
            'SYNO.SurveillanceStation.Recording',
            {'version': 4, 'method': 'ApplyAdvanced',
             'rotateUnrecogCam': True},
        )

    def test_count_by_number_of_event_uses_version_4(self):
        self.instance.count_by_number_of_event(cameraIds='2')
        self.assert_request(
            'SYNO.SurveillanceStation.Recording',
            {'version': 4, 'method': 'CountByCategory', 'cameraIds': '2'},
        )

    def test_apply_settings_advance_tab_sends_the_bookmark_block(self):
        self.instance.apply_settings_advance_tab(bookmark={'num_limit': 30})
        self.assert_request(
            'SYNO.SurveillanceStation.Recording',
            {'version': 4, 'method': 'ApplyAdvanced',
             'bookmark': '{"num_limit": 30}'},
        )

    def test_add_new_bookmark_quotes_name_and_comment(self):
        self.instance.add_new_bookmark(
            ids=0, cameraIds=2, name='Add bookmark', timestamp=10,
            endtime=20, comment='')
        self.assert_request(
            'SYNO.SurveillanceStation.Recording.Bookmark',
            {'version': 1, 'method': 'SaveBookmark', 'ids': '0',
             'cameraIds': '2', 'name': '"Add bookmark"',
             'timestamp': 10, 'endtime': 20, 'comment': '""'},
        )


if __name__ == '__main__':
    unittest.main()
