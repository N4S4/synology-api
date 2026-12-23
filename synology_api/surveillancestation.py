"""Synology Surveillance Station API Wrapper."""
from __future__ import annotations
import json
from typing import Optional, Any
from . import base_api
from .surveillance_versions import METHOD_MAX_VERSION


class SurveillanceStation(base_api.BaseApi):
    """
    API wrapper for Synology Surveillance Station.

    Provides methods to interact with Surveillance Station features such as retrieving
    station information and saving camera configurations.
    """

    @staticmethod
    def _json_param(value: Any) -> Any:
        """
        Return the JSON text DSM expects for a structured parameter.

        Parameters
        ----------
        value : Any
            The value as the caller passed it. A string is left alone, so a
            caller that already has the JSON text pays nothing.

        Returns
        -------
        Any
            The JSON text, or the value untouched when it is ``None`` or
            already a string.
        """
        if value is None or isinstance(value, str):
            return value
        return json.dumps(value)

    def surveillance_station_info(self) -> dict[str, object] | str:
        """
        Retrieve information about the Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing Surveillance Station information.
        """
        api_name = 'SYNO.SurveillanceStation.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        return self.request_data(api_name, api_path, req_param)

    def camera_save(self, id: str = None,
                    name: str = None,
                    dsld: int = None,
                    newName: str = None,
                    ip: str = None,
                    port: int = None,
                    vendor: str = None,
                    model: str = None,
                    userName: str = None,
                    password: str = None,
                    videoCodec: int = None,
                    audioCodec: int = None,
                    tvStandard: int = None,
                    channel: str = None,
                    userDefinePath: str = None,
                    fov: str = None,
                    streamXX: Any = None,
                    recordTime: int = None,
                    preRecordTime: int = None,
                    postRecordTime: int = None,
                    enableRecordingKeepDays: bool = None,
                    recordingKeepDays: int = None,
                    enableRecordingKeepSize: bool = None,
                    recordingKeepSize: int = None,
                    enableLowProfile: bool = None,
                    recordSchedule: list[int] = None,
                    rtspPathTimeout: int = None) -> dict[str, object] | str:
        """
        Save or update camera configuration.

        Parameters
        ----------
        id : str, optional
            Camera ID.
        name : str, optional
            Camera name.
        dsld : int, optional
            Device slot ID.
        newName : str, optional
            New camera name.
        ip : str, optional
            Camera IP address.
        port : int, optional
            Camera port.
        vendor : str, optional
            Camera vendor.
        model : str, optional
            Camera model.
        userName : str, optional
            Username for camera authentication.
        password : str, optional
            Password for camera authentication.
        videoCodec : int, optional
            Video codec type.
        audioCodec : int, optional
            Audio codec type.
        tvStandard : int, optional
            TV standard.
        channel : str, optional
            Channel identifier.
        userDefinePath : str, optional
            User-defined path.
        fov : str, optional
            Field of view.
        streamXX : Any, optional
            Stream configuration.
        recordTime : int, optional
            Recording time.
        preRecordTime : int, optional
            Pre-recording time.
        postRecordTime : int, optional
            Post-recording time.
        enableRecordingKeepDays : bool, optional
            Enable recording retention by days.
        recordingKeepDays : int, optional
            Number of days to keep recordings.
        enableRecordingKeepSize : bool, optional
            Enable recording retention by size.
        recordingKeepSize : int, optional
            Maximum size for recordings.
        enableLowProfile : bool, optional
            Enable low profile recording.
        recordSchedule : list of int, optional
            Recording schedule.
        rtspPathTimeout : int, optional
            RTSP path timeout.

        Returns
        -------
        dict[str, object] or str
            The saved camera details under ``data`` (``cameras``, ``id``,
            ``name``).
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def camera_list(self, idList: str = None,
                    offset: int = None,
                    limit: int = None,
                    blFromCamList: bool = None,
                    blIncludeDeletedCam: bool = None,
                    privCamType: str = None,
                    basic: bool = None,
                    streamInfo: bool = None,
                    blPrivilege: bool = None,
                    camStm: int = None) -> dict[str, object] | str:
        """
        Retrieve a list of cameras from Surveillance Station.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of camera IDs to filter.
        offset : int, optional
            The starting index for the camera list.
        limit : int, optional
            The maximum number of cameras to return.
        blFromCamList : bool, optional
            Whether to retrieve from the camera list.
        blIncludeDeletedCam : bool, optional
            Whether to include deleted cameras.
        privCamType : str, optional
            Filter by camera privilege type.
        basic : bool, optional
            Whether to return only basic information.
        streamInfo : bool, optional
            Whether to include stream information.
        blPrivilege : bool, optional
            Whether to include privilege information.
        camStm : int, optional
            Camera stream type.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing camera list information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_info(self,
                        cameraIds: int = None,
                        privCamType: int = 1,
                        blIncludeDeletedCam: bool = True,
                        basic: bool = True,
                        streamInfo: bool = True,
                        optimize: bool = True,
                        ptz: bool = True,
                        eventDetection: bool = True,
                        deviceOutCap: bool = True,
                        fisheye: bool = True,
                        camAppInfo: bool = True) -> dict[str, object] | str:
        """
        Return information about a camera.

        Parameters
        ----------
        cameraIds : int, optional
            Camera ID. Although named cameraIds in the API, it refers to a single camera ID.
        privCamType : int, default=1
            Camera privilege type. Possible values:
                1: LIVEVIEW
                2: PLAYBACK
                4: LENS
                8: AUDIO
                16: DIGIOUT
        blIncludeDeletedCam : bool, default=True
            Whether to include deleted cameras.
        basic : bool, default=True
            Whether to return only basic information.
        streamInfo : bool, default=True
            Whether to include stream information.
        optimize : bool, default=True
            Whether to optimize the returned data.
        ptz : bool, default=True
            Whether to include PTZ (Pan-Tilt-Zoom) information.
        eventDetection : bool, default=True
            Whether to include event detection information.
        deviceOutCap : bool, default=True
            Whether to include device output capabilities.
        fisheye : bool, default=True
            Whether to include fisheye camera information.
        camAppInfo : bool, default=True
            Whether to include camera application information.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing camera information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['minVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def camera_list_group(self,
                          offset: int = None,
                          limit: int = None) -> dict[str, object] | str:
        """
        Retrieve a list of camera groups from Surveillance Station.

        Parameters
        ----------
        offset : int, optional
            The starting index for the camera group list.
        limit : int, optional
            The maximum number of camera groups to return.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing camera group information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_snapshot(self,
                     id: Any = None,
                     name: str = None,
                     dsld: int = None,
                     profileType: int = 1) -> str:
        """
        Retrieve a snapshot image from a camera.

        Parameters
        ----------
        id : Any, optional
            Camera identifier.
        name : str, optional
            Camera name.
        dsld : int, optional
            Device slot ID.
        profileType : int, default=1
            Profile type for the snapshot (1 is the default profile).

        Returns
        -------
        str
            Binary data of the snapshot image. The response is not a JSON object.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetSnapshot'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val
        # Make sure to disable json response, as the response is a binary file
        # Return only the content of the response where binary data is stored
        return self.request_data(api_name, api_path, req_param, response_json=False).content

    def enable_camera(self,
                      idList: str = None,
                      blIncludeDeletedCam: bool = False) -> dict[str, object] | str:
        """
        Enable one or more cameras by their IDs.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of camera IDs to enable.
        blIncludeDeletedCam : bool, optional
            Whether to include deleted cameras in the operation. Default is False.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the cameras are enabled.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_camera(self,
                       idList: str = None,
                       blIncludeDeletedCam: bool = False) -> dict[str, object] | str:
        """
        Disable one or more cameras by their IDs.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of camera IDs to disable.
        blIncludeDeletedCam : bool, optional
            Whether to include deleted cameras in the operation. Default is False.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the cameras are disabled.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_capability_by_cam_id(self, cameraId: Any = None) -> dict[str, object] | str:
        """
        Retrieve the capability information for a specific camera by its ID.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera for which to retrieve capability information.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the camera's capability information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetCapabilityByCamId', 'cameraId': cameraId}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def count_occupied_size(self, camId: int = None) -> dict[str, object] | str:
        """
        Retrieve the occupied storage size for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to retrieve the occupied size.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the occupied size information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetOccupiedSize', 'camId': camId}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def is_shortcut_valid(self, cameraId: int = None) -> dict[str, object] | str:
        """
        Check if a camera shortcut is valid.

        Parameters
        ----------
        cameraId : int, optional
            The ID of the camera to validate the shortcut for.

        Returns
        -------
        dict[str, object] or str
            A dictionary with the validation result.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CheckCamValid', 'cameraId': cameraId}

        return self.request_data(api_name, api_path, req_param)

    def get_live_path(self, idList: int = None) -> dict[str, object] | str:
        """
        Retrieve the live view path for one or more cameras.

        Parameters
        ----------
        idList : int, optional
            Camera ID or comma-separated list of camera IDs for which to retrieve the live view path.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing the live view path information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetLiveViewPath', 'idList': idList}

        return self.request_data(api_name, api_path, req_param)

    def audio_event_enum(self, camId: int = None) -> dict[str, object] | str:
        """
        Enumerate audio events for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to enumerate audio events.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing audio event enumeration.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'AudioEnum', 'camId': camId}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def alarm_event_enum(self, camId: int = None) -> dict[str, object] | str:
        """
        Enumerate alarm events for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to enumerate alarm events.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing alarm event enumeration.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'AlarmEnum', 'camId': camId}

        return self.request_data(api_name, api_path, req_param)

    def md_parameter_save(self, camId: int = None,
                          source: int = None,
                          mode: int = None,
                          sensitivity: int = None,
                          threshold: int = None,
                          objectSize: int = None,
                          percentage: int = None) -> dict[str, object] | str:
        """
        Save motion detection parameters for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to save motion detection parameters.
        source : int, optional
            The source channel or stream index.
        mode : int, optional
            The motion detection mode.
        sensitivity : int, optional
            Sensitivity level for motion detection.
        threshold : int, optional
            Threshold value for motion detection.
        objectSize : int, optional
            Minimum object size to trigger detection.
        percentage : int, optional
            Minimum percentage of the detection area to trigger detection.

        Returns
        -------
        dict[str, object] or str
            The save result for the motion detection parameters.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'MDParamSave'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def motion_event_enum(self, camId: int = None) -> dict[str, object] | str:
        """
        Enumerate motion events for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to enumerate motion events.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing motion event enumeration.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'MotionEnum', 'camId': camId}

        return self.request_data(api_name, api_path, req_param)

    def motion_parameter_save(self,
                              camId: int = None,
                              source: int = None,
                              mode: int = None,
                              keep: bool = None,
                              level: int = None) -> dict[str, object] | str:
        """
        Save advanced motion detection parameters for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to save motion detection parameters.
        source : int, optional
            The source channel or stream index.
        mode : int, optional
            The motion detection mode.
        keep : bool, optional
            Whether to keep the current settings.
        level : int, optional
            Sensitivity level for advanced motion detection.

        Returns
        -------
        dict[str, object] or str
            The save result for the advanced motion detection parameters.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ADParamSave'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def di_parameter_save(self,
                          camId: int = None,
                          idx: int = None,
                          keep: bool = None,
                          normal: int = None) -> dict[str, object] | str:
        """
        Save digital input (DI) parameters for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to save DI parameters.
        idx : int, optional
            The index of the DI channel.
        keep : bool, optional
            Whether to keep the current DI settings.
        normal : int, optional
            The normal state value for the DI channel.

        Returns
        -------
        dict[str, object] or str
            The save result for the digital input parameters.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DIParamSave'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def alarm_sts_polling(self,
                          camId: int = None,
                          timeOut: int = None,
                          # TODO not working
                          keep: Any = None) -> dict[str, object] | str:
        """
        Poll the alarm status for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to poll alarm status.
        timeOut : int, optional
            Timeout value for the polling operation.
        keep : Any, optional
            Reserved for future use or additional options (currently not working).

        Returns
        -------
        dict[str, object] or str
            Dictionary containing alarm status polling result.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'AlarmStsPolling'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def td_parameter_save(self,
                          camId: int = None,
                          source: int = None,
                          keep: Any = None,
                          duration: int = None) -> dict[str, object] | str:
        """
        Save tamper detection (TD) parameters for a specific camera.

        Parameters
        ----------
        camId : int, optional
            The ID of the camera for which to save tamper detection parameters.
        source : int, optional
            The source channel or stream index.
        keep : Any, optional
            Whether to keep the current settings (reserved for future use).
        duration : int, optional
            Duration for the tamper detection event.

        Returns
        -------
        dict[str, object] or str
            The save result for the tamper detection parameters.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'TDParamSave'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_camera_group(self, privCamType: int = None) -> dict[str, object] | str:
        """
        Enumerate camera groups in Surveillance Station.

        Parameters
        ----------
        privCamType : int, optional
            Camera privilege type to filter groups.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing camera group enumeration.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Enum', 'privCamType': privCamType}

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def save_specific_group(self, groupList: Any = None) -> dict[str, object] | str:
        """
        Save or update a specific camera group in Surveillance Station.

        Parameters
        ----------
        groupList : Any, optional
            The list of groups to be saved or updated.

        Returns
        -------
        dict[str, object] or str
            The saved camera group.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Save', 'groupList': groupList}

        return self.request_data(api_name, api_path, req_param)

    def delete_specific_groups(self, Id: int = None) -> dict[str, object] | str:
        """
        Delete specific camera groups in Surveillance Station.

        Parameters
        ----------
        Id : int, optional
            The ID of the camera group to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the camera groups.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Delete', 'id': Id}

        return self.request_data(api_name, api_path, req_param)

    def enumerate_group_information(self, camServerId: int = None,
                                    shareName: str = None,
                                    archiveName: str = None,
                                    camlist: Any = None,
                                    # TODO not working
                                    actFromHost: bool = None) -> dict[str, object] | str:
        """
        Enumerate group information for camera import in Surveillance Station.

        Parameters
        ----------
        camServerId : int, optional
            The ID of the camera server.
        shareName : str, optional
            The name of the shared folder.
        archiveName : str, optional
            The name of the archive.
        camlist : Any, optional
            List of cameras to include.
        actFromHost : bool, optional
            Whether the action is performed from the host. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The group information for the camera import.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Import'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_camera_from_archive(self,
                                      shareName: str = None,
                                      archiveName: str = None,
                                      serverId: int = None) -> dict[str, object] | str:
        """
        Enumerate cameras from a specified archive in Surveillance Station.

        Parameters
        ----------
        shareName : str, optional
            The name of the shared folder containing the archive.
        archiveName : str, optional
            The name of the archive to enumerate cameras from.
        serverId : int, optional
            The ID of the server associated with the archive.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing camera enumeration details.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Import'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ArchiveCamEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_archive_from_folder(self,
                                      # TODO not working
                                      shareName: str = None) -> dict[str, object] | str:
        """
        Enumerate archives from a specified folder in Surveillance Station.

        Parameters
        ----------
        shareName : str, optional
            The name of the shared folder containing the archives.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing archive enumeration details.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Import'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ArchiveEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_available_size_of_sdcard(self,
                                       camId: Any = None,
                                       host: str = None,
                                       port: str = None,
                                       user: str = None,
                                       passw: str = None,
                                       vendor: str = None,
                                       model: str = None,
                                       # TODO not working
                                       ch: str = None) -> dict[str, object] | str:
        """
        Check the available size of the SD card for a specific camera.

        Parameters
        ----------
        camId : Any, optional
            The ID of the camera.
        host : str, optional
            The host address of the camera.
        port : str, optional
            The port number for the camera connection.
        user : str, optional
            The username for authentication.
        passw : str, optional
            The password for authentication.
        vendor : str, optional
            The vendor of the camera.
        model : str, optional
            The model of the camera.
        ch : str, optional
            The channel identifier. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the available size information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ArchiveEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key is passw:
                        req_param[str('pass')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def check_licence_quota(self) -> dict[str, object] | str:
        """
        Check the license quota for Surveillance Station cameras.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing license quota information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CheckQuota'}

        return self.request_data(api_name, api_path, req_param)

    def format_specific_sd_card(self,
                                camId: Any = None,
                                host: str = None,
                                port: str = None,
                                user: str = None,
                                passw: str = None,
                                vendor: str = None,
                                model: str = None,
                                ch: str = None,
                                # TODO not working
                                timeout: int = None) -> dict[str, object] | str:
        """
        Format the SD card of a specific camera.

        Parameters
        ----------
        camId : Any, optional
            The ID of the camera whose SD card is to be formatted.
        host : str, optional
            The host address of the camera.
        port : str, optional
            The port number for the camera connection.
        user : str, optional
            The username for authentication.
        passw : str, optional
            The password for authentication.
        vendor : str, optional
            The vendor of the camera.
        model : str, optional
            The model of the camera.
        ch : str, optional
            The channel identifier.
        timeout : int, optional
            Timeout value for the formatting operation. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the result of the format operation.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'FormatSDCard'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key is passw:
                        req_param[str('pass')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def quick_create_single_camera(self,
                                   camServerId: Any = None,
                                   actFromHost: bool = None,
                                   camStreamingType: str = None,
                                   camName: str = None,
                                   camIP: str = None,
                                   camPort: str = None,
                                   camVendor: str = None,
                                   camModel: str = None,
                                   camMountType: int = None,
                                   camChannel: str = None,
                                   camVideoType: str = None,
                                   camAudioType: str = None,
                                   camSourcePath: str = None,
                                   camUserName: str = None,
                                   # TODO to check
                                   camPassWord: str = None) -> dict[str, object] | str:
        """
        Quickly create a single camera in Surveillance Station.

        Parameters
        ----------
        camServerId : Any, optional
            The ID of the camera server.
        actFromHost : bool, optional
            Whether the action is performed from the host.
        camStreamingType : str, optional
            The streaming type of the camera.
        camName : str, optional
            The name of the camera.
        camIP : str, optional
            The IP address of the camera.
        camPort : str, optional
            The port number of the camera.
        camVendor : str, optional
            The vendor of the camera.
        camModel : str, optional
            The model of the camera.
        camMountType : int, optional
            The mount type of the camera.
        camChannel : str, optional
            The channel of the camera.
        camVideoType : str, optional
            The video type of the camera.
        camAudioType : str, optional
            The audio type of the camera.
        camSourcePath : str, optional
            The source path for the camera stream.
        camUserName : str, optional
            The username for camera authentication.
        camPassWord : str, optional
            The password for camera authentication. (To be checked).

        Returns
        -------
        dict[str, object] or str
            The new camera details.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'QuickCreate'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def move_camera_lens(self,
                         cameraId: Any = None,
                         direction: str = None,
                         speed: int = None,
                         # TODO not working
                         moveType: str = None) -> dict[str, object] | str:
        """
        Move the camera lens in a specified direction with an optional speed and move type.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control.
        direction : str, optional
            The direction to move the lens (e.g., 'up', 'down', 'left', 'right').
        speed : int, optional
            The speed at which to move the lens.
        moveType : str, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The send result for the lens move command.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Move'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def camera_lens_zoom(self,
                         cameraId: Any = None,
                         control: Any = None,
                         # TODO not working
                         moveType: str = None) -> dict[str, object] | str:
        """
        Control the zoom function of a camera lens.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control.
        control : Any, optional
            The zoom control command or value.
        moveType : str, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The send result for the zoom command.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Zoom'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_preset_ptz_camera(self,
                               cameraId: Any = None,
                               offset: int = None,
                               # TODO not working
                               limit: int = None) -> dict[str, object] | str:
        """
        List preset positions for a PTZ (Pan-Tilt-Zoom) camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the PTZ camera to list presets for.
        offset : int, optional
            The starting index for the preset list.
        limit : int, optional
            The maximum number of presets to return. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Dictionary containing the list of PTZ presets.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def move_camera_lens_to_preset_position(self,
                                            cameraId: Any = None,
                                            presetId: Any = None,
                                            position: Any = None,
                                            speed: Any = None,
                                            type: Any = None,
                                            # TODO not working
                                            isPatrol: bool = None) -> dict[str, object] | str:
        """
        Move the camera lens to a specified preset position.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control.
        presetId : Any, optional
            The ID of the preset position to move to.
        position : Any, optional
            The position value for the preset.
        speed : Any, optional
            The speed at which to move the lens.
        type : Any, optional
            The type of movement or preset.
        isPatrol : bool, optional
            Whether the movement is part of a patrol operation. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The move result for the lens to the preset position.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GoPreset'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_patrol_cameras(self,
                            cameraId: Any = None,
                            offset: int = None,
                            # TODO not working
                            limit: int = None) -> dict[str, object] | str:
        """
        List patrols for a PTZ (Pan-Tilt-Zoom) camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the PTZ camera to list patrols for.
        offset : int, optional
            The starting index for the patrol list.
        limit : int, optional
            The maximum number of patrols to return. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Dictionary containing the list of PTZ patrols.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListPatrol'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def force_cam_to_execute_patrol(self,
                                    cameraId: Any = None,
                                    # TODO not working
                                    patrolId: Any = None) -> dict[str, object] | str:
        """
        Force a camera to execute a specified patrol.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to execute the patrol.
        patrolId : Any, optional
            The ID of the patrol to execute. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The start result for the patrol.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'RunPatrol'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def focus_camera(self,
                     cameraId: Any = None,
                     control: Any = None,
                     # TODO not working
                     moveType: Any = None) -> dict[str, object] | str:
        """
        Control the focus function of a camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control.
        control : Any, optional
            The focus control command or value.
        moveType : Any, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The send result for the focus command.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Focus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def control_camera_iris_in_out(self,
                                   cameraId: Any = None,
                                   control: Any = None,
                                   # TODO not working
                                   moveType: Any = None) -> dict[str, object] | str:
        """
        Control the iris (in/out) function of a camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control.
        control : Any, optional
            The iris control command or value.
        moveType : Any, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The send result for the iris command.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Iris'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def auto_focus(self, cameraId: Any = None) -> dict[str, object] | str:
        """
        Perform an auto-focus operation on a specified camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to auto-focus.

        Returns
        -------
        dict[str, object] or str
            The run result for auto-focus.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'AutoFocus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def move_cam_lens_to_absolute_position(self,
                                           posX: int = None,
                                           # TODO not working
                                           posY: int = None) -> dict[str, object] | str:
        """
        Move the camera lens to an absolute position.

        Parameters
        ----------
        posX : int, optional
            The X coordinate for the absolute position.
        posY : int, optional
            The Y coordinate for the absolute position. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The move result for the lens to the position.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'AbsPtz'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def move_cam_to_home_position(self,
                                  # TODO not working
                                  cameraId: Any = None) -> dict[str, object] | str:
        """
        Move the camera to its home position.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to move to the home position. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The move result for the camera to its home position.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Home'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def auto_pan_camera(self,
                        cameraId: Any = None,
                        # TODO not working
                        moveType: str = None) -> dict[str, object] | str:
        """
        Automatically pan the camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to auto-pan.
        moveType : str, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The start result for auto pan.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'AutoPan'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_stop_object_tracking(self,
                                   cameraId: Any = None,
                                   # TODO not working
                                   moveType: str = None) -> dict[str, object] | str:
        """
        Start or stop object tracking for a specified camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control object tracking.
        moveType : str, optional
            The type of movement (reserved for future use, currently not working).

        Returns
        -------
        dict[str, object] or str
            The start or stop result for object tracking.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ObjTracking'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_stop_external_recording(self,
                                      cameraId: Any = None,
                                      # TODO not working
                                      action: str = None) -> dict[str, object] | str:
        """
        Start or stop external recording for a specified camera.

        Parameters
        ----------
        cameraId : Any, optional
            The ID of the camera to control external recording.
        action : str, optional
            The action to perform (e.g., 'start' or 'stop'). (Currently not working).

        Returns
        -------
        dict[str, object] or str
            ``success`` true when external recording starts or stops.
        """
        api_name = 'SYNO.SurveillanceStation.ExternalRecording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Record'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def query_event_list_by_filter(self,
                                   offset: int = None,
                                   limit: int = None,
                                   cameraIds: str = None,
                                   fromTime: int = None,
                                   toTime: int = None,
                                   dsld: int = None,
                                   mountId: int = None) -> dict[str, object] | str:
        """
        Query the event list by applying various filters.

        Parameters
        ----------
        offset : int, optional
            The starting index for the event list.
        limit : int, optional
            The maximum number of events to return.
        cameraIds : str, optional
            Comma-separated list of camera IDs to filter events.
        fromTime : int, optional
            Start time (timestamp) for filtering events.
        toTime : int, optional
            End time (timestamp) for filtering events.
        dsld : int, optional
            Device slot ID to filter events.
        mountId : int, optional
            Mount ID to filter events.

        Returns
        -------
        dict[str, object] or str
            Dictionary containing the filtered event list.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_recordings(self,
                          idList: int = None,
                          dsld: int = None) -> dict[str, object] | str:
        """
        Delete specific recordings from Surveillance Station.

        Parameters
        ----------
        idList : int, optional
            The ID or comma-separated list of IDs of the recordings to delete.
        dsld : int, optional
            Device slot ID associated with the recordings.

        Returns
        -------
        dict[str, object] or str
            The delete result for the recordings.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_events_by_filter(self,
                                reason: str = None,
                                cameraIds: str = None,
                                fromTime: Any = None,
                                toTime: Any = None,
                                locked: int = None,
                                evtSrcType: int = None,
                                evtSrcId: int = None,
                                blIncludeSnapshot: bool = None,
                                includeAllCam: bool = None,
                                from_end: int = None,
                                # TODO not working
                                from_start: int = None) -> dict[str, object] | str:
        """
        Delete events from Surveillance Station by applying various filters.

        Parameters
        ----------
        reason : str, optional
            The reason for deleting the events.
        cameraIds : str, optional
            Comma-separated list of camera IDs to filter events.
        fromTime : Any, optional
            Start time (timestamp) for filtering events.
        toTime : Any, optional
            End time (timestamp) for filtering events.
        locked : int, optional
            Whether to include locked events.
        evtSrcType : int, optional
            Event source type.
        evtSrcId : int, optional
            Event source ID.
        blIncludeSnapshot : bool, optional
            Whether to include snapshots in the deletion.
        includeAllCam : bool, optional
            Whether to include all cameras.
        from_end : int, optional
            End index for the filter range.
        from_start : int, optional
            Start index for the filter range. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The delete result for the matching events.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteFilter'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def delete_all_recordings(self) -> dict[str, object] | str:
        """
        Delete all recordings from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            The delete result for all recordings.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteAll'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def apply_settings_advance_tab(self,
                                   bookmark: Any = None,
                                   rotateUnrecogCam: bool = None
                                   ) -> dict[str, object] | str:
        """
        Write the recording policy of the advanced tab.

        The counterpart of :meth:`load_settings_in_advanced_tab`: what that call
        reads, this one sends. It writes the recording policy, not the settings
        of a single camera.

        Parameters
        ----------
        bookmark : Any, optional
            The retention block, as :meth:`load_settings_in_advanced_tab`
            returns it: ``num_limit``, ``kept_days``, ``limit_by_size`` and the
            archive path. This is the field the UI sends.
        rotateUnrecogCam : bool, optional
            Kept from the first version of this method, which had no other
            field. The session never showed the UI sending it, so it is only
            passed when a caller sets it.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the write: read the policy back with
            :meth:`load_settings_in_advanced_tab`.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        # Same cap as LoadAdvanced: the pair works at version 4, which is what
        # the DSM client sends, while version 6 answers 103.
        req_param = {'version': min(info['maxVersion'], 4),
                     'method': 'ApplyAdvanced'}

        bookmark = self._json_param(bookmark)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_by_number_of_event(self,
                                 blTotalCntOnly: bool = None,
                                 dateFmt: str = None,
                                 cameraIds: str = None,
                                 triggerLabel: str = None,
                                 fromTime: int = None,
                                 toTime: int = None,
                                 dayRangeFrom: int = None,
                                 dayRangeTo: int = None,
                                 frequency: int = None,
                                 locked: int = None) -> dict[str, object] | str:
        """
        Count the recordings of each event type.

        Parameters
        ----------
        blTotalCntOnly : bool, optional
            Count everything, without the per type table.
        dateFmt : str, optional
            Format the dates are keyed by, for example ``d/m/Y``.
        cameraIds : str, optional
            Comma separated identifiers of the cameras to count.
        triggerLabel : str, optional
            Event type to keep, as the UI names them.
        fromTime : int, optional
            Start of the interval, as a Unix timestamp.
        toTime : int, optional
            End of the interval, as a Unix timestamp.
        dayRangeFrom : int, optional
            First day of the range, counted back from today.
        dayRangeTo : int, optional
            Last day of the range, counted back from today.
        frequency : int, optional
            How the days are grouped, as the UI numbers them.
        locked : int, optional
            Only the recordings that are locked, when set.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, the count for each event type and
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        # The UI asks for 4, while the namespace advertises 6: asking for 6
        # answers 103.
        req_param = {'version': min(info['maxVersion'], 4),
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def keep_event_play_alive(self) -> dict[str, object] | str:
        """
        Keep the event play session alive.

        The playback session lives in the DSM session, so the call carries no
        identifier: it refreshes whichever playback is open.

        Returns
        -------
        dict[str, object] or str
            The response, with no data of its own beyond ``success``.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        # Recording serves up to version 6 and answers 103 to Keepalive at 6.
        # Version 5 is the one the DSM client sends and the one that answers.
        req_param = {'version': min(
            info['maxVersion'], 5), 'method': 'Keepalive'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def stop_recording_event(self,
                             # TODO not working
                             idList: Any = None) -> dict[str, object] | str:
        """
        Stop a recording event for the specified event IDs.

        Parameters
        ----------
        idList : Any, optional
            The ID or list of IDs of the events to stop recording. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The stop result for the recording events.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Trunc'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_settings_in_advanced_tab(self) -> dict[str, object] | str:
        """
        Read the recording policy shown in the advanced tab.

        Returns the retention rules the recording tab uses: the size and count
        limits, whether the NAS rotates recordings on its own, the format used
        for downloads, and the progress of a running reindex.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``bookmark`` holds the retention block
            (``num_limit``, ``kept_days``, ``limit_by_size``, the archive path and
            its validity), ``allowForceRotateBySize``, ``enableForceRotate``,
            ``forceRotateSize`` and ``forceRotatePercent`` drive the rotation,
            ``downloadFormat`` is the container used for exports, and
            ``reindexTaskInfo.progress`` is -1 when no reindex is running.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        # Recording serves up to 6, but LoadAdvanced stops at 4: version 6
        # answers 103 and version 4 returns the block described above.
        req_param = {'version': min(
            info['maxVersion'], 4), 'method': 'LoadAdvanced'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_selected_event(self,
                            reason: str = None,
                            cameraIds: str = None,
                            fromTime: int = None,
                            toTime: int = None,
                            locked: int = None,
                            evtSrcType: int = None,
                            evtSrcId: int = None,
                            blIncludeSnapshot: bool = None,
                            includeAllCam: bool = None,
                            from_end: int = None,
                            # TODO not working
                            from_start: int = None) -> dict[str, object] | str:
        """
        Lock selected events by applying various filters.

        Parameters
        ----------
        reason : str, optional
            The reason for locking the events.
        cameraIds : str, optional
            Comma-separated list of camera IDs to filter events.
        fromTime : int, optional
            Start time (timestamp) for filtering events.
        toTime : int, optional
            End time (timestamp) for filtering events.
        locked : int, optional
            Whether to lock the events.
        evtSrcType : int, optional
            Event source type.
        evtSrcId : int, optional
            Event source ID.
        blIncludeSnapshot : bool, optional
            Whether to include snapshots in the lock operation.
        includeAllCam : bool, optional
            Whether to include all cameras.
        from_end : int, optional
            End index for the filter range.
        from_start : int, optional
            Start index for the filter range. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The lock result for the selected events.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'LockFilter'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_selected_event(self,
                              idList: str = None,
                              # TODO not working
                              dsld: int = None) -> dict[str, object] | str:
        """
        Unlock selected events by their IDs.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of event IDs to unlock.
        dsld : int, optional
            Device slot ID associated with the events. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the selected events.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_selected_filter_event(self,
                                     reason: str = None,
                                     cameraIds: str = None,
                                     fromTime: int = None,
                                     toTime: int = None,
                                     locked: int = None,
                                     evtSrcType: int = None,
                                     # TODO not working
                                     evtSrcId: int = None) -> dict[str, object] | str:
        """
        Unlock events by applying various filters.

        Parameters
        ----------
        reason : str, optional
            The reason for unlocking the events.
        cameraIds : str, optional
            Comma-separated list of camera IDs to filter events.
        fromTime : int, optional
            Start time (timestamp) for filtering events.
        toTime : int, optional
            End time (timestamp) for filtering events.
        locked : int, optional
            Whether to unlock only locked events.
        evtSrcType : int, optional
            Event source type.
        evtSrcId : int, optional
            Event source ID. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the matching events.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'UnlockFilter'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_selected_recordings(self,
                                 idList: str = None,
                                 dsld: int = None) -> dict[str, object] | str:
        """
        Lock selected recordings by their IDs.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of recording IDs to lock.
        dsld : int, optional
            Device slot ID associated with the recordings.

        Returns
        -------
        dict[str, object] or str
            The lock result for the selected recordings.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def download_recordings(self,
                            id: int = None,
                            mountId: int = None,
                            offsetTimeMs: int = None,
                            playTimeMs: int = None) -> dict[str, object] | str:
        """
        Download recordings by specifying recording ID and optional parameters.

        Parameters
        ----------
        id : int, optional
            The ID of the recording to download.
        mountId : int, optional
            The mount ID associated with the recording.
        offsetTimeMs : int, optional
            Offset time in milliseconds for the download.
        playTimeMs : int, optional
            Playback time in milliseconds for the download.

        Returns
        -------
        dict[str, object] or str
            The downloaded recording as a binary response.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Download'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param, response_json=False)

    def check_if_recording_playable(self,
                                    eventId: int = None,
                                    chkDetail: bool = None,
                                    mountId: int = None,
                                    # TODO not working
                                    dsld: int = None) -> dict[str, object] | str:
        """
        Check if a recording is playable by event ID and optional parameters.

        Parameters
        ----------
        eventId : int, optional
            The event ID of the recording to check.
        chkDetail : bool, optional
            Whether to check detailed information.
        mountId : int, optional
            The mount ID associated with the recording.
        dsld : int, optional
            Device slot ID. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Whether the recording is playable.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CheckEventValid'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def play_specific_recording(self,
                                recordingId: int = None,
                                alertRecording: bool = None,
                                mountId: int = None,
                                dsld: int = None,
                                # TODO not working
                                videoCodec: int = None) -> dict[str, object] | str:
        """
        Stream a specific recording from Surveillance Station.

        Parameters
        ----------
        recordingId : int, optional
            The ID of the recording to play.
        alertRecording : bool, optional
            Whether the recording is an alert recording.
        mountId : int, optional
            The mount ID associated with the recording.
        dsld : int, optional
            Device slot ID.
        videoCodec : int, optional
            Video codec to use for streaming. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Streaming information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Stream'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def download_merged_recording_files(self,
                                        camId: int = None,
                                        fromTime: int = None,
                                        toTime: int = None,
                                        # TODO not working
                                        fileName: str = None) -> dict[str, object] | str:
        """
        Download merged files of recordings within a UTC time range for a target camera.

        If there are different resolutions or codecs within the time range, recordings will be merged as much as possible,
        and the download file will be a zip file.

        This method starts a task with a keep-alive mechanism.
        Use GetRangeExportProgress to get the latest progress and keep-alive.
        After receiving progress 100, use OnRangeExportDone to download the exported recording within 1 minute.
        To cancel the export task, do not send GetRangeExportProgress or OnRangeExportDone; the system will clean up processed files.

        Parameters
        ----------
        camId : int, optional
            The camera ID to export recordings from.
        fromTime : int, optional
            Start UTC timestamp for the export range.
        toTime : int, optional
            End UTC timestamp for the export range.
        fileName : str, optional
            Name of the output file. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Task information for the export.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'RangeExport'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_newest_progress_keep_alive(self, dlid: int = None) -> dict[str, object] | str:
        """
        Get the latest progress of a range export task and keep the task alive.

        Parameters
        ----------
        dlid : int, optional
            The download task ID.

        Returns
        -------
        dict[str, object] or str
            Progress information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetRangeExportProgress'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def download_recording_from_target(self,
                                       dlid: int = None,
                                       # TODO not working
                                       fileName: str = None) -> dict[str, object] | str:
        """
        Download the exported recording file from a completed range export task.

        Parameters
        ----------
        dlid : int, optional
            The download task ID.
        fileName : str, optional
            Name of the file to download. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Downloaded file data.

        Notes
        -----
        GetRangeExportProgress must be called within 1 minute after the corresponding RangeExport task is completed,
        otherwise the exported recordings will be cleared.

        Response: Returns MP4 or zip file data. The response type can be found in the fileExt field of the GetRangeExportProgress
        response when progress is 100.

        API Error Codes:
        400 : Execution failed.
        401 : Parameter invalid.
        405 : CMS server connection failed.
        414 : Some events do not exist.
        439 : Too many items selected.
        """

        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'OnRangeExportDone'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def handle_load_event_export(self,
                                 start: int = None,
                                 limit: bool = None) -> dict[str, object] | str:
        """
        Load exported event recordings with optional pagination.

        Parameters
        ----------
        start : int, optional
            The starting index for loading events.
        limit : bool, optional
            The maximum number of events to load.

        Returns
        -------
        dict[str, object] or str
            Exported event information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_name_export_event(self,
                                dsId: int = None,
                                name: int = None,
                                share: str = None) -> dict[str, object] | str:
        """
        Check if an export event name is valid or already exists.

        Parameters
        ----------
        dsId : int, optional
            The data source ID.
        name : int, optional
            The name to check for the export event.
        share : str, optional
            The share name associated with the export event.

        Returns
        -------
        dict[str, object] or str
            The name check result under ``data`` (``conflict``,
            ``permission_denied``).
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CheckName'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_information_list(self,
                                    dslld: int = None) -> dict[str, object] | str:
        """
        Retrieve the list of camera information for event export.

        Parameters
        ----------
        dslld : int, optional
            The ID of the data source (recording server) to query cameras from.

        Returns
        -------
        dict[str, object] or str
            Camera information list.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CamEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_destination_folder_availability(self,
                                              freeSize: int = None,
                                              startTime: int = None,
                                              stopTime: int = None,
                                              camIdList: str = None) -> dict[str, object] | str:
        """
        Check if the destination folder has enough available space for export.

        Parameters
        ----------
        freeSize : int, optional
            Required free size in bytes.
        startTime : int, optional
            Start time of the export range (UTC timestamp).
        stopTime : int, optional
            End time of the export range (UTC timestamp).
        camIdList : str, optional
            Comma-separated list of camera IDs to check.

        Returns
        -------
        dict[str, object] or str
            Availability information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CheckAvailableExport'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def handle_save_event_export(self,
                                 name: str = None,
                                 srcDsId: int = None,
                                 dstDsId: int = None,
                                 dstdir: str = None,
                                 freesize: int = None,
                                 start_time: int = None,
                                 stop_time: int = None,
                                 isoverwrite: int = None,
                                 camlistid: str = None) -> dict[str, object] | str:
        """
        Save an event export task with the specified parameters.

        Parameters
        ----------
        name : str, optional
            Name of the export task.
        srcDsId : int, optional
            Source data source ID.
        dstDsId : int, optional
            Destination data source ID.
        dstdir : str, optional
            Destination directory for export.
        freesize : int, optional
            Required free size in bytes.
        start_time : int, optional
            Start time of the export range (UTC timestamp).
        stop_time : int, optional
            End time of the export range (UTC timestamp).
        isoverwrite : int, optional
            Whether to overwrite existing files (1 for true, 0 for false).
        camlistid : str, optional
            Comma-separated list of camera IDs to export.

        Returns
        -------
        dict[str, object] or str
            The saved event export task.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_event_export_info_from_recording_server(self,
                                                    start_time: int = None,
                                                    stop_time: int = None,
                                                    camlistid: str = None) -> dict[str, object] | str:
        """
        Retrieve event export information from the recording server.

        Parameters
        ----------
        start_time : int, optional
            Start time of the export range (UTC timestamp).
        stop_time : int, optional
            End time of the export range (UTC timestamp).
        camlistid : str, optional
            Comma-separated list of camera IDs.

        Returns
        -------
        dict[str, object] or str
            Export information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Export'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetEvtExpInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_event_mount(self) -> dict[str, object] | str:
        """
        Load event mount information for export.

        Returns
        -------
        dict[str, object] or str
            Mount information.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Mount'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def redirect_webapi_to_target_ds(self,
                                     dsId: int = None,
                                     # TODO not working
                                     webAPI: Any = None) -> dict[str, object] | str:
        """
        Redirect a WebAPI request to a target DiskStation.

        Parameters
        ----------
        dsId : int, optional
            Target DiskStation ID.
        webAPI : Any, optional
            WebAPI information to redirect (array of webAPI_info).

        Returns
        -------
        dict[str, object] or str
            The answer from the target DiskStation.

        Examples
        --------
        webAPI={"api": "SYNO.SurveillanceStation.AddOns", "version": 1, "method": "List"}
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Redirect'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def modify_share_privilege(self,
                               privSet: int = None,
                               # TODO not working
                               shareName: str = None) -> dict[str, object] | str:
        """
        Modify the share privilege settings in Surveillance Station CMS.

        Parameters
        ----------
        privSet : int, optional
            Privilege set value.
        shareName : str, optional
            Name of the share to modify.

        Returns
        -------
        dict[str, object] or str
            The save result for the share privileges.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def apply_option_settings(self,
                              central_auto_video_relay: bool = None,
                              central_enable: bool = None,
                              central_mode: str = None,
                              central_rec_mask_mode: bool = None,
                              central_rec_sync_time: bool = None,
                              nvr_enable: bool = None,
                              # TODO not working
                              nvr_lang: str = None) -> dict[str, object] | str:
        """
        Apply option settings for Surveillance Station CMS.

        Parameters
        ----------
        central_auto_video_relay : bool, optional
            Enable or disable central auto video relay.
        central_enable : bool, optional
            Enable or disable central management.
        central_mode : str, optional
            Set the central management mode.
        central_rec_mask_mode : bool, optional
            Enable or disable central recording mask mode.
        central_rec_sync_time : bool, optional
            Enable or disable central recording time synchronization.
        nvr_enable : bool, optional
            Enable or disable NVR.
        nvr_lang : str, optional
            Set the NVR language. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The apply result for the CMS option settings.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ApplyOption'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_cms_info(self,
                     # TODO not working
                     isPolling: bool = None) -> dict[str, object] | str:
        """
        Retrieve CMS (Central Management System) information.

        Parameters
        ----------
        isPolling : bool, optional
            Whether to poll for CMS information. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            CMS information.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_log_recording_data_from_target_ds(self,
                                              syncType: int = None,
                                              syncTargetId: int = None,
                                              # TODO not working
                                              limit: int = None) -> dict[str, object] | str:
        """
        Retrieve log recording data from a target DiskStation.

        Parameters
        ----------
        syncType : int, optional
            Type of synchronization.
        syncTargetId : int, optional
            ID of the target DiskStation for synchronization.
        limit : int, optional
            Limit the number of records returned. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            Log recording data.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DoSyncData'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_samba_service(self) -> dict[str, object] | str:  # TODO not working
        """
        Check if the Samba service is enabled on the CMS.

        Returns
        -------
        dict[str, object] or str
            Samba service status.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CheckSambaEnabled'}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def check_if_samba_on_and_rec_enabled(self) -> dict[str, object] | str:
        """
        Check if Samba is enabled and recording is enabled on the CMS.

        Returns
        -------
        dict[str, object] or str
            Status of Samba and recording.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'BatCheckSambaService'}

        return self.request_data(api_name, api_path, req_param)

    def get_encoded_single_image_of_camera(self,
                                           camId: int = None) -> dict[str, object] | str:
        """
        Retrieve an encoded single image (snapshot) from a specified camera.

        Parameters
        ----------
        camId : int, optional
            ID of the camera to get the snapshot from.

        Returns
        -------
        dict[str, object] or str
            Encoded image data.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetMDSnapshot'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_cms_status(self,
                       # TODO not working
                       camId: int = None) -> dict[str, object] | str:
        """
        Retrieve the status of the CMS.

        Parameters
        ----------
        camId : int, optional
            ID of the camera to check status for. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            CMS status.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetCMSStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def enable_smb_service(self) -> dict[str, object] | str:
        """
        Enable the Samba service on the CMS.

        Returns
        -------
        dict[str, object] or str
            The enable result for the Samba service.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnableSamba'}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def notify_slave_ds_to_disconnect(self) -> dict[str, object] | str:
        """
        Notify a slave DiskStation to disconnect from the CMS.

        Returns
        -------
        dict[str, object] or str
            The disconnect result for the slave DiskStation.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'NotifyCMSBreak'}

        return self.request_data(api_name, api_path, req_param)

    def lock_recording_server_prevent_setting_change(self,
                                                     # TODO not working
                                                     locked: bool = None) -> dict[str, object] | str:
        """
        Lock the recording server to prevent setting changes.

        Parameters
        ----------
        locked : bool, optional
            Whether to lock the server. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The lock result for the recording server.
        """
        api_name = 'SYNO.SurveillanceStation.CMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'LockSelf'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_ds_into_recording_server(self,
                                        adminUsername: str = None,
                                        adminPasswd: str = None,
                                        central_rec_mask_mode: str = None,
                                        central_rec_sync_time: str = None) -> dict[str, object] | str:
        """
        Enable a DiskStation as a recording server in the CMS.

        Parameters
        ----------
        adminUsername : str, optional
            Administrator username.
        adminPasswd : str, optional
            Administrator password.
        central_rec_mask_mode : str, optional
            Central recording mask mode.
        central_rec_sync_time : str, optional
            Central recording synchronization time.

        Returns
        -------
        dict[str, object] or str
            The join result for the DiskStation as recording server.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnableCMS'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unpair_recording_servers(self,
                                 adminUsername: str = None,
                                 key: str = None,
                                 mac: str = None,
                                 cmsMode: int = None) -> dict[str, object] | str:
        """
        Unpair recording servers from the CMS.

        Parameters
        ----------
        adminUsername : str, optional
            Administrator username.
        key : str, optional
            Key for unpairing.
        mac : str, optional
            MAC address of the server.
        cmsMode : int, optional
            CMS mode.

        Returns
        -------
        dict[str, object] or str
            The unpair result for the recording servers.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'UnPair'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_free_memory_size(self) -> dict[str, object] | str:
        """
        Retrieve the free memory size from the target DiskStation.

        Returns
        -------
        dict[str, object] or str
            Free memory size information.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetFreeSpace'}

        return self.request_data(api_name, api_path, req_param)

    def handle_slave_ds(self,
                        lock: bool = None,
                        adminUsername: str = None,
                        key: str = None,
                        mac: str = None,
                        # TODO to check
                        masterAuthKey: str = None) -> dict[str, object] | str:
        """
        Handle slave DiskStation operations such as locking or authentication.

        Parameters
        ----------
        lock : bool, optional
            Whether to lock the slave DiskStation.
        adminUsername : str, optional
            Administrator username.
        key : str, optional
            Authentication key.
        mac : str, optional
            MAC address of the slave DiskStation.
        masterAuthKey : str, optional
            Master authentication key. (To check).

        Returns
        -------
        dict[str, object] or str
            The slave DiskStation answer.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_target_ds_info(self,
                           slaveDslp: str = None) -> dict[str, object] | str:
        """
        Retrieve information about the target slave DiskStation.

        Parameters
        ----------
        slaveDslp : str, optional
            Slave DiskStation IP or identifier.

        Returns
        -------
        dict[str, object] or str
            Target DiskStation information.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Test'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def logout_slave_ds(self,
                        adminUsername: str = None,
                        key: str = None,
                        mac: str = None) -> dict[str, object] | str:
        """
        Log out a slave DiskStation from the CMS.

        Parameters
        ----------
        adminUsername : str, optional
            Administrator username.
        key : str, optional
            Authentication key.
        mac : str, optional
            MAC address of the slave DiskStation.

        Returns
        -------
        dict[str, object] or str
            The logout result for the slave DiskStation.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Logout'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def pair_slave_ds(self,
                      dsname: str = None,
                      slaveDslp: str = None,
                      port: int = None,
                      masterAuthKey: str = None,
                      model: str = None,
                      mac: str = None,
                      cms_locked: bool = None,
                      cms_masked: bool = None,
                      # TODO not working
                      cms_sync_time: bool = None) -> dict[str, object] | str:
        """
        Pair a slave DiskStation with the CMS.

        Parameters
        ----------
        dsname : str, optional
            Name of the slave DiskStation.
        slaveDslp : str, optional
            Slave DiskStation IP or identifier.
        port : int, optional
            Port number for connection.
        masterAuthKey : str, optional
            Master authentication key.
        model : str, optional
            Model of the slave DiskStation.
        mac : str, optional
            MAC address of the slave DiskStation.
        cms_locked : bool, optional
            Whether the CMS is locked.
        cms_masked : bool, optional
            Whether the CMS is masked.
        cms_sync_time : bool, optional
            Synchronize time with CMS. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The pairing result.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Pair'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def login_slave_ds(self,
                       adminUsername: str = None,
                       key: str = None,
                       mac: str = None,
                       masterAuthKey: str = None,
                       hostName: str = None,
                       hostPort: int = None,
                       ignoreAuthError: str = None,
                       hostDisconnect: bool = None,
                       blUpdateVolSpace: bool = None,
                       enable_rec: bool = None,
                       cms_locked: bool = None,
                       cms_masked: bool = None,
                       # TODO not working
                       cms_sync_time: bool = None) -> dict[str, object] | str:
        """
        Log in a slave DiskStation to the CMS.

        Parameters
        ----------
        adminUsername : str, optional
            Administrator username.
        key : str, optional
            Authentication key.
        mac : str, optional
            MAC address of the slave DiskStation.
        masterAuthKey : str, optional
            Master authentication key.
        hostName : str, optional
            Hostname of the slave DiskStation.
        hostPort : int, optional
            Port number for connection.
        ignoreAuthError : str, optional
            Ignore authentication errors.
        hostDisconnect : bool, optional
            Whether to disconnect the host.
        blUpdateVolSpace : bool, optional
            Update volume space information.
        enable_rec : bool, optional
            Enable recording.
        cms_locked : bool, optional
            Whether the CMS is locked.
        cms_masked : bool, optional
            Whether the CMS is masked.
        cms_sync_time : bool, optional
            Synchronize time with CMS. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The login result from the slave DiskStation.

        Notes
        -----
        2.3.15.9 API Error Code
            Code Description
            400 Execution failed.
            401 Invalid parameter.
            415 message connect failed.
        """

        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Login'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_slave_ds(self,
                      slavedsName: str = None,
                      slavedsModel: str = None,
                      slavedsPort: int = None,
                      slavedsVersion: str = None,
                      slavedsMaxCamNum: int = None,
                      slavedsId: str = None,
                      slavedsIP: str = None,
                      slavedsEnable: int = None,
                      slavedsCamCnt: bool = None,
                      adminUsername: str = None,
                      adminPasswd: str = None,
                      cms_locked: bool = None,
                      cms_masked: bool = None,
                      # TODO not working
                      cms_sync_time: bool = None) -> dict[str, object] | str:
        """
        Save or update a slave DiskStation's configuration in the CMS.

        Parameters
        ----------
        slavedsName : str, optional
            Name of the slave DiskStation.
        slavedsModel : str, optional
            Model of the slave DiskStation.
        slavedsPort : int, optional
            Port number used by the slave DiskStation.
        slavedsVersion : str, optional
            Version of the slave DiskStation.
        slavedsMaxCamNum : int, optional
            Maximum number of cameras supported by the slave DiskStation.
        slavedsId : str, optional
            Identifier for the slave DiskStation.
        slavedsIP : str, optional
            IP address of the slave DiskStation.
        slavedsEnable : int, optional
            Enable status of the slave DiskStation.
        slavedsCamCnt : bool, optional
            Number of cameras currently connected to the slave DiskStation.
        adminUsername : str, optional
            Administrator username for authentication.
        adminPasswd : str, optional
            Administrator password for authentication.
        cms_locked : bool, optional
            Whether the CMS is locked.
        cms_masked : bool, optional
            Whether the CMS is masked.
        cms_sync_time : bool, optional
            Synchronize time with CMS. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            The save result for the slave DiskStation configuration.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.GetDsStatus'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_slave_ds_list(self,
                           blNeedStatus: bool = None,
                           blGetSortInfo: bool = None,
                           blRuntimeInfo: bool = None,
                           dslds: str = None,
                           sortInfo: int = None) -> dict[str, object] | str:
        """
        Load the list of slave DiskStations from the CMS.

        Parameters
        ----------
        blNeedStatus : bool, optional
            Whether to include status information.
        blGetSortInfo : bool, optional
            Whether to include sorting information.
        blRuntimeInfo : bool, optional
            Whether to include runtime information.
        dslds : str, optional
            Comma-separated list of DiskStation IDs to load.
        sortInfo : int, optional
            Sorting information.

        Returns
        -------
        dict[str, object] or str
            List of slave DiskStations.
        """
        api_name = 'SYNO.SurveillanceStation.CMS.SlavedsList'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_number_of_logs(self,
                             slavedsName: str = None,
                             start: int = None,
                             limit: int = None,
                             level: str = None,
                             filterCamera: str = None,
                             cameraIds: str = None,
                             dsfrom: int = None,
                             to: int = None,
                             keyword: str = None,
                             keywordDsId: str = None,
                             time2String: str = None,
                             dsId: str = None,
                             srcType: int = None,
                             timezoneOffset: int = None) -> dict[str, object] | str:
        """
        Count the number of logs in Surveillance Station based on various filters.

        Parameters
        ----------
        slavedsName : str, optional
            Name of the slave DiskStation.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of logs to count.
        level : str, optional
            Log level filter.
        filterCamera : str, optional
            Filter by camera.
        cameraIds : str, optional
            Comma-separated list of camera IDs.
        dsfrom : int, optional
            Start time (timestamp).
        to : int, optional
            End time (timestamp).
        keyword : str, optional
            Keyword to search in logs.
        keywordDsId : str, optional
            DiskStation ID for keyword search.
        time2String : str, optional
            Time string for filtering.
        dsId : str, optional
            DiskStation ID.
        srcType : int, optional
            Source type filter.
        timezoneOffset : int, optional
            Timezone offset.

        Returns
        -------
        dict[str, object] or str
            Count of logs.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def clear_selected_logs(self,
                            blClearAll: bool = None,
                            level: int = None,
                            dsId: int = None,
                            filterCamera: str = None,
                            cameraIds: str = None,
                            dsfrom: int = None,
                            to: int = None,
                            keyword: str = None,
                            keywordDsId: str = None,
                            srcType: int = None,
                            timezoneOffset: int = None) -> dict[str, object] | str:
        """
        Clear selected logs from Surveillance Station based on various filters.

        Parameters
        ----------
        blClearAll : bool, optional
            Whether to clear all logs.
        level : int, optional
            Log level filter.
        dsId : int, optional
            DiskStation ID.
        filterCamera : str, optional
            Filter by camera.
        cameraIds : str, optional
            Comma-separated list of camera IDs.
        dsfrom : int, optional
            Start time (timestamp).
        to : int, optional
            End time (timestamp).
        keyword : str, optional
            Keyword to search in logs.
        keywordDsId : str, optional
            DiskStation ID for keyword search.
        srcType : int, optional
            Source type filter.
        timezoneOffset : int, optional
            Timezone offset.

        Returns
        -------
        dict[str, object] or str
            The clear result for the matching logs.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Clear'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_information_log(self,
                            start: int = None,
                            limit: int = None,
                            level: str = None,
                            filterCamera: str = None,
                            cameraIds: str = None,
                            dsfrom: int = None,
                            to: int = None,
                            keyword: str = None,
                            keywordDsId: str = None,
                            time2String: str = None,
                            dsId: int = None,
                            srcType: int = None,
                            all: bool = None,
                            blIncludeRecCnt: str = None,
                            blIncludeAuInfo: str = None) -> dict[str, object] | str:
        """
        Retrieve information logs from Surveillance Station based on various filters.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of logs to retrieve.
        level : str, optional
            Log level filter.
        filterCamera : str, optional
            Filter by camera.
        cameraIds : str, optional
            Comma-separated list of camera IDs.
        dsfrom : int, optional
            Start time (timestamp).
        to : int, optional
            End time (timestamp).
        keyword : str, optional
            Keyword to search in logs.
        keywordDsId : str, optional
            DiskStation ID for keyword search.
        time2String : str, optional
            Time string for filtering.
        dsId : int, optional
            DiskStation ID.
        srcType : int, optional
            Source type filter.
        all : bool, optional
            Whether to retrieve all logs.
        blIncludeRecCnt : str, optional
            Include recording count information.
        blIncludeAuInfo : str, optional
            Include additional information.

        Returns
        -------
        dict[str, object] or str
            List of information logs.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_advanced_settings_logs(self) -> dict[str, object] | str:
        """
        Retrieve advanced log settings from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            Advanced log settings.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetSetting'}

        return self.request_data(api_name, api_path, req_param)

    def set_advanced_setting_logs(self,
                                  data: Any = None) -> dict[str, object] | str:
        r"""
        Set advanced log settings in Surveillance Station.

        Parameters
        ----------
        data : Any, optional
            List of log type settings to apply.
            Example:
                data=\[\{"SSLogType":321912835,"enable":1\},\{"SSLogType":321912836,"enable":0\}\]

        Returns
        -------
        dict[str, object] or str
            The save result for the advanced log settings.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetSetting', 'data': data}

        """data example:

           data=[{"SSLogType":321912835,"enable":1},{"SSLogType":321912836,"enable":0}]"""

        return self.request_data(api_name, api_path, req_param)

    def load_license_data(self) -> dict[str, object] | str:
        """
        Read the licences of the server.

        The call takes no parameters: the UI asks once and gets the whole
        licence block back.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``key_total``, ``key_used`` and
            ``key_max`` count the licences, ``keyPostponedCnt`` counts the
            expired ones still running and ``license`` holds the entries.
        """
        api_name = 'SYNO.SurveillanceStation.License'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1), 'method': 'Load'}

        return self.request_data(api_name, api_path, req_param)

    def check_license_quota(self,
                            camList: Any = None,
                            # TODO not working
                            camServerId: int = None) -> dict[str, object] | str:
        r"""
        Check the license quota for cameras in Surveillance Station.

        Parameters
        ----------
        camList : Any, optional
            List of camera information dictionaries.
            Example:
                camList = \[\{"ip": "10.13.22.141", "model": "DCS-3110", "vendor": "DLink", "port": 80\}\]
        camServerId : int, optional
            Camera server ID.

        Returns
        -------
        dict[str, object] or str
            License quota information.
        """
        api_name = 'SYNO.SurveillanceStation.License'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CheckQuota'}

        """camList example:

            camList = [{"ip": "10.13.22.141", "model": "DCS-3110", "vendor": "DLink", "port": 80}]"""

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_http_video_stream(self,
                              writeHeader: bool = None,
                              analyevent: bool = None,
                              mountId: int = None) -> dict[str, object] | str:
        """
        Retrieve an HTTP video event stream from Surveillance Station.

        Parameters
        ----------
        writeHeader : bool, optional
            Whether to include headers in the stream.
        analyevent : bool, optional
            Whether to analyze events in the stream.
        mountId : int, optional
            Mount ID for the stream.

        Returns
        -------
        dict[str, object] or str
            Video stream data.
        """
        api_name = 'SYNO.SurveillanceStation.Stream'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EventStream'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_action_rule(self,
                         id: int = None,
                         name: str = None,
                         ruleType: int = None,
                         actType: int = None,
                         evtSrc: int = None,
                         evtDsId: int = None,
                         evtDevId: int = None,
                         evtId: int = None,
                         evtItem: int = None,
                         evtMinIntvl: int = None,
                         actions: Any = None,
                         events: Any = None,
                         multiEvtSetting: Any = None,
                         multiRuleId: int = None,
                         actSchedule: str = None,
                         Id: int = None,
                         actSrc: int = None,
                         actDsId: int = None,
                         actDevId: int = None,
                         actId: int = None,
                         actTimes: int = None,
                         actTimeUnit: int = None,
                         actTimeDur: int = None,
                         actItemId: int = None,
                         actRetPos: int = None,
                         extUrl: str = None,
                         userName: str = None,
                         # TODO not working
                         password: str = None) -> dict[str, object] | str:
        """
        Save or update an action rule in Surveillance Station.

        Parameters
        ----------
        id : int, optional
            Action rule ID.
        name : str, optional
            Name of the action rule.
        ruleType : int, optional
            Type of the rule.
        actType : int, optional
            Action type.
        evtSrc : int, optional
            Event source.
        evtDsId : int, optional
            Event DiskStation ID.
        evtDevId : int, optional
            Event device ID.
        evtId : int, optional
            Event ID.
        evtItem : int, optional
            Event item.
        evtMinIntvl : int, optional
            Minimum interval between events.
        actions : Any, optional
            What the rule does, as the list of objects the UI sends.
        events : Any, optional
            What triggers the rule, as the list of objects the UI sends.
        multiEvtSetting : Any, optional
            How several events combine before the rule fires.
        multiRuleId : int, optional
            Identifier the UI groups several rules under.
        actSchedule : str, optional
            Action schedule.
        Id : int, optional
            Alternative action rule ID.
        actSrc : int, optional
            Action source.
        actDsId : int, optional
            Action DiskStation ID.
        actDevId : int, optional
            Action device ID.
        actId : int, optional
            Action ID.
        actTimes : int, optional
            Number of times to perform the action.
        actTimeUnit : int, optional
            Time unit for the action.
        actTimeDur : int, optional
            Duration for the action.
        actItemId : int, optional
            Action item ID.
        actRetPos : int, optional
            Action return position.
        extUrl : str, optional
            External URL for the action.
        userName : str, optional
            Username for authentication.
        password : str, optional
            Password for authentication. (Currently not working).

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the action rule is saved.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 3), 'method': 'Save'}

        actions = self._json_param(actions)
        events = self._json_param(events)
        multiEvtSetting = self._json_param(multiEvtSetting)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def download_action_rule(self) -> dict[str, object] | str:
        """
        Download the history of action rules from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            Downloaded action rule history.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'DownloadHistory'}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def send_data_2_player(self) -> dict[str, object] | str:
        """
        Send data to the Surveillance Station player.

        Returns
        -------
        dict[str, object] or str
            The player answer.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SendData2Player'}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def delete_all_histories_of_action_rule(self, idList: str = None) -> dict[str, object] | str:
        """
        Delete all histories of specified action rules.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of action rule IDs to delete histories for.

        Returns
        -------
        dict[str, object] or str
            The delete result for the rule histories.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'DeleteHistory', 'idList': idList}

        return self.request_data(api_name, api_path, req_param)

    def list_action_rules(self, start: str = None, limit: int = None) -> dict[str, object] | str:
        """
        List action rules in Surveillance Station.

        Parameters
        ----------
        start : str, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of action rules to return.

        Returns
        -------
        dict[str, object] or str
            List of action rules.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'List', 'Start': start, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def disable_action_rules(self, idList: str = None) -> dict[str, object] | str:
        """
        Disable specified action rules in Surveillance Station.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of action rule IDs to disable.

        Returns
        -------
        dict[str, object] or str
            The disable result for the action rules.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Disable', 'idList': idList}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def enable_action_rules(self, idList: str = None) -> dict[str, object] | str:
        """
        Enable specified action rules in Surveillance Station.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of action rule IDs to enable.

        Returns
        -------
        dict[str, object] or str
            The enable result for the action rules.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Enable', 'idList': idList}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def list_history_action_rules(self, start: int = None, limit: int = None) -> dict[str, object] | str:
        """
        List the history of action rules in Surveillance Station.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of history records to return.

        Returns
        -------
        dict[str, object] or str
            List of action rule histories.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ListHistory', 'start': start, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def delete_action_rule(self, idList: str = None) -> dict[str, object] | str:
        """
        Delete specified action rules from Surveillance Station.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of action rule IDs to delete.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the action rules are deleted.
        """
        api_name = 'SYNO.SurveillanceStation.ActionRule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'Delete', 'idList': idList}

        return self.request_data(api_name, api_path, req_param)

    def get_list_of_emaps(self,
                          start: int = None,
                          limit: str = None,
                          emapIds: int = None,
                          includeItems: int = None) -> dict[str, object] | str:
        """
        Retrieve a list of eMaps from Surveillance Station.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : str, optional
            Maximum number of eMaps to return.
        emapIds : int, optional
            Specific eMap IDs to retrieve.
        includeItems : int, optional
            Whether to include items in the eMap.

        Returns
        -------
        dict[str, object] or str
            List of eMaps.
        """
        api_name = 'SYNO.SurveillanceStation.Emap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_specific_emaps_setting(self,
                                   emapIds: int = None,
                                   # TODO to check
                                   includeImage: int = None) -> dict[str, object] | str:
        """
        Retrieve specific eMap settings from Surveillance Station.

        Parameters
        ----------
        emapIds : int, optional
            The ID(s) of the eMap(s) to retrieve settings for.
        includeImage : int, optional
            Whether to include the eMap image in the response.

        Returns
        -------
        dict[str, object] or str
            The eMap settings.
        """
        api_name = 'SYNO.SurveillanceStation.Emap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_emap_image(self,
                       # TODO to check
                       filename: str = None) -> dict[str, object] | str:
        """
        Retrieve an eMap image from Surveillance Station.

        Parameters
        ----------
        filename : str, optional
            The filename of the eMap image to retrieve.

        Returns
        -------
        dict[str, object] or str
            The eMap image data.
        """
        api_name = 'SYNO.SurveillanceStation.Emap.Image'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def get_autorized_ds_token(self) -> dict[str, object] | str:
        """
        Retrieve an authorized DiskStation token for notifications.

        Returns
        -------
        dict[str, object] or str
            The authorized token.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetRegisterToken'}

        return self.request_data(api_name, api_path, req_param)

    def set_message_event(self,
                          eventTypes: str = None,
                          subject: str = None,
                          # TODO not working
                          content: str = None) -> dict[str, object] | str:
        """
        Set a customized message event in Surveillance Station.

        Parameters
        ----------
        eventTypes : str, optional
            The type(s) of event(s) to set the message for.
        subject : str, optional
            The subject of the message.
        content : str, optional
            The content of the message.

        Returns
        -------
        dict[str, object] or str
            The save result for the custom message event.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetCustomizedMessage'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_message_event(self,
                          # TODO not working
                          eventTypes: int = None) -> dict[str, object] | str:
        """
        Retrieve a customized message event from Surveillance Station.

        Parameters
        ----------
        eventTypes : int, optional
            The type(s) of event(s) to retrieve the message for.

        Returns
        -------
        dict[str, object] or str
            The message event data.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        version = min(6, int(info['maxVersion']))
        req_param = {'version': version,
                     'method': 'GetCustomizedMessage'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_notification_sender_name(self,
                                     # TODO not working
                                     ss_pkg_name: str = None) -> dict[str, object] | str:
        """
        Set the sender name for Surveillance Station notifications.

        Parameters
        ----------
        ss_pkg_name : str, optional
            The sender name to set.

        Returns
        -------
        dict[str, object] or str
            The save result for the notification sender name.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetVariables'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_notification_sender_name(self) -> dict[str, object] | str:
        """
        Retrieve the sender name for Surveillance Station notifications.

        Returns
        -------
        dict[str, object] or str
            The sender name.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetVariables'}

        return self.request_data(api_name, api_path, req_param)

    def set_advanced_notification_setting(self,
                                          blSyncDSMNotify: bool = None,
                                          # TODO to check
                                          blCompactMsg: bool = None) -> dict[str, object] | str:
        """
        Set advanced notification settings in Surveillance Station.

        Parameters
        ----------
        blSyncDSMNotify : bool, optional
            Whether to synchronize DSM notifications.
        blCompactMsg : bool, optional
            Whether to enable compact message format.

        Returns
        -------
        dict[str, object] or str
            The save result for the advanced notification settings.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetAdvSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_advanced_notification_setting(self) -> dict[str, object] | str:
        """
        Retrieve advanced notification settings from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            The advanced notification settings.
        """
        api_name = 'SYNO.SurveillanceStation.Notification'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetAdvSetting'}

        return self.request_data(api_name, api_path, req_param)

    def send_test_mesg_to_primary_secondary_phone(self,
                                                  smsEnable: bool = None,
                                                  smsMethod: int = None,
                                                  smsProvider: str = None,
                                                  userName: str = None,
                                                  password: str = None,
                                                  confirmPassword: str = None,
                                                  primaryPhoneCode: str = None,
                                                  primaryPhonePrefix: str = None,
                                                  secondaryPhoneCode: str = None,
                                                  secondaryPhonePrefix: str = None,
                                                  secondaryPhoneNumber: str = None,
                                                  setMinMessageInterval: bool = None,
                                                  minMessageInterval: int = None,
                                                  hasSysSms: bool = None,
                                                  # TODO to check
                                                  apiId: str = None) -> dict[str, object] | str:
        """
        Send a test message to the primary and secondary phone numbers via SMS.

        Parameters
        ----------
        smsEnable : bool, optional
            Whether SMS notifications are enabled.
        smsMethod : int, optional
            The SMS sending method.
        smsProvider : str, optional
            The SMS provider name.
        userName : str, optional
            Username for SMS provider authentication.
        password : str, optional
            Password for SMS provider authentication.
        confirmPassword : str, optional
            Confirmation of the password.
        primaryPhoneCode : str, optional
            Country code for the primary phone.
        primaryPhonePrefix : str, optional
            Prefix for the primary phone.
        secondaryPhoneCode : str, optional
            Country code for the secondary phone.
        secondaryPhonePrefix : str, optional
            Prefix for the secondary phone.
        secondaryPhoneNumber : str, optional
            The secondary phone number.
        setMinMessageInterval : bool, optional
            Whether to set a minimum message interval.
        minMessageInterval : int, optional
            The minimum interval between messages.
        hasSysSms : bool, optional
            Whether system SMS is enabled.
        apiId : str, optional
            The API ID for the SMS provider.

        Returns
        -------
        dict[str, object] or str
            The send result for the test SMS.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SendTestMessage'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_setting_notification_sms(self) -> dict[str, object] | str:
        """
        Retrieve the SMS notification settings from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            The SMS notification settings.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetSetting'}

        return self.request_data(api_name, api_path, req_param)

    def set_sms_service_setting(self,
                                smsEnable: bool = None,
                                smsMethod: int = None,
                                smsProvider: str = None,
                                userName: str = None,
                                password: str = None,
                                confirmPassword: str = None,
                                primaryPhoneCode: str = None,
                                primaryPhonePrefix: str = None,
                                secondaryPhoneCode: str = None,
                                secondaryPhonePrefix: str = None,
                                secondaryPhoneNumber: str = None,
                                setMinMessageInterval: bool = None,
                                minMessageInterval: int = None,
                                hasSysSms: bool = None,
                                apiId: str = None) -> dict[str, object] | str:
        """
        Set the SMS service settings for Surveillance Station notifications.

        Parameters
        ----------
        smsEnable : bool, optional
            Whether SMS notifications are enabled.
        smsMethod : int, optional
            The SMS sending method.
        smsProvider : str, optional
            The SMS provider name.
        userName : str, optional
            Username for SMS provider authentication.
        password : str, optional
            Password for SMS provider authentication.
        confirmPassword : str, optional
            Confirmation of the password.
        primaryPhoneCode : str, optional
            Country code for the primary phone.
        primaryPhonePrefix : str, optional
            Prefix for the primary phone.
        secondaryPhoneCode : str, optional
            Country code for the secondary phone.
        secondaryPhonePrefix : str, optional
            Prefix for the secondary phone.
        secondaryPhoneNumber : str, optional
            The secondary phone number.
        setMinMessageInterval : bool, optional
            Whether to set a minimum message interval.
        minMessageInterval : int, optional
            The minimum interval between messages.
        hasSysSms : bool, optional
            Whether system SMS is enabled.
        apiId : str, optional
            The API ID for the SMS provider.

        Returns
        -------
        dict[str, object] or str
            The save result for the SMS service settings.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def send_test_sms(self,
                      attachSnapshot: bool = None,
                      enableInterval: bool = None,
                      mobileEnable: bool = None,
                      msgInterval: str = None,
                      primaryEmail: str = None,
                      secondaryEmail: str = None,
                      synoMailEnable: bool = None,
                      # TODO to check
                      mail_recipient: str = None) -> dict[str, object] | str:
        """
        Send a test SMS notification from Surveillance Station.

        Parameters
        ----------
        attachSnapshot : bool, optional
            Whether to attach a snapshot to the SMS.
        enableInterval : bool, optional
            Whether to enable message interval.
        mobileEnable : bool, optional
            Whether to enable mobile notifications.
        msgInterval : str, optional
            The interval between messages.
        primaryEmail : str, optional
            The primary email address for notifications.
        secondaryEmail : str, optional
            The secondary email address for notifications.
        synoMailEnable : bool, optional
            Whether to enable Synology Mail notifications.
        mail_recipient : str, optional
            The recipient of the test mail.

        Returns
        -------
        dict[str, object] or str
            The send result for the test SMS.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.PushService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SendTestMessage'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def send_test_mail(self,
                       attachSnapshot: bool = None,
                       enableInterval: bool = None,
                       mobileEnable: bool = None,
                       msgInterval: str = None,
                       primaryEmail: str = None,
                       secondaryEmail: str = None,
                       synoMailEnable: bool = None,
                       # TODO to check
                       mail_recipient: str = None) -> dict[str, object] | str:
        """
        Send a test verification mail for Surveillance Station notifications.

        Parameters
        ----------
        attachSnapshot : bool, optional
            Whether to attach a snapshot to the email.
        enableInterval : bool, optional
            Whether to enable message interval.
        mobileEnable : bool, optional
            Whether to enable mobile notifications.
        msgInterval : str, optional
            The interval between messages.
        primaryEmail : str, optional
            The primary email address for notifications.
        secondaryEmail : str, optional
            The secondary email address for notifications.
        synoMailEnable : bool, optional
            Whether to enable Synology Mail notifications.
        mail_recipient : str, optional
            The recipient of the test mail.

        Returns
        -------
        dict[str, object] or str
            The send result for the test mail.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.PushService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SendVerificationMail'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_mobile_paired_devices(self,
                                   attachSnapshot: bool = None,
                                   enableInterval: bool = None,
                                   mobileEnable: bool = None,
                                   msgInterval: str = None,
                                   primaryEmail: str = None,
                                   secondaryEmail: str = None,
                                   synoMailEnable: bool = None,
                                   mail_recipient: str = None) -> dict[str, object] | str:
        """
        List mobile devices paired with Surveillance Station for push notifications.

        Parameters
        ----------
        attachSnapshot : bool, optional
            Whether to attach a snapshot to the notification.
        enableInterval : bool, optional
            Whether to enable message interval.
        mobileEnable : bool, optional
            Whether to enable mobile notifications.
        msgInterval : str, optional
            The interval between messages.
        primaryEmail : str, optional
            The primary email address for notifications.
        secondaryEmail : str, optional
            The secondary email address for notifications.
        synoMailEnable : bool, optional
            Whether to enable Synology Mail notifications.
        mail_recipient : str, optional
            The recipient of the notification.

        Returns
        -------
        dict[str, object] or str
            List of paired mobile devices.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.PushService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ListMobileDevice'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unpair_device(self,
                      targetIds: str = None) -> dict[str, object] | str:
        """
        Unpair a mobile device from Surveillance Station notifications.

        Parameters
        ----------
        targetIds : str, optional
            The ID(s) of the device(s) to unpair.

        Returns
        -------
        dict[str, object] or str
            The unpair result for the mobile device.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.PushService'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_controller_access_schedule(self,
                                       # TODO to check
                                       targetIds: str = None) -> dict[str, object] | str:
        """
        Retrieve the access control controller schedule from Surveillance Station.

        Parameters
        ----------
        targetIds : str, optional
            The ID(s) of the controllers to retrieve the schedule for.

        Returns
        -------
        dict[str, object] or str
            The controller access schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetAccessControlControllerSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_alarm_schedule(self,
                                  cameraId: int = None,
                                  # TODO to check
                                  alarmdx: int = None) -> dict[str, object] | str:
        """
        Retrieve the alarm schedule for a specific camera.

        Parameters
        ----------
        cameraId : int, optional
            The ID of the camera.
        alarmdx : int, optional
            Additional alarm parameter (to check).

        Returns
        -------
        dict[str, object] or str
            The camera alarm schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetCameraAlarmSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_sys_dependent_schedule(self,
                                   # TODO to check
                                   eventGroupTypes: int = None) -> dict[str, object] | str:
        """
        Retrieve the system dependent schedule for Surveillance Station events.

        Parameters
        ----------
        eventGroupTypes : int, optional
            The type(s) of event groups to retrieve the schedule for.

        Returns
        -------
        dict[str, object] or str
            The system dependent schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetSystemDependentSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_batch_schedule(self,
                           eventTypes: str = None,
                           schedule: Any = None,
                           cameraIds: str = None,
                           cameraGroupIds: str = None,
                           # TODO to check
                           filter: int = None) -> dict[str, object] | str:
        """
        Set batch schedules for events, cameras, or camera groups.

        Parameters
        ----------
        eventTypes : str, optional
            The type(s) of events to schedule.
        schedule : Any, optional
            The schedule data to apply.
        cameraIds : str, optional
            The IDs of cameras to apply the schedule to.
        cameraGroupIds : str, optional
            The IDs of camera groups to apply the schedule to.
        filter : int, optional
            Additional filter parameter (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the batch schedules.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetBatchSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_access_ctrl_door_schedule(self,
                                      # TODO to check
                                      doorId: str = None) -> dict[str, object] | str:
        """
        Retrieve the access control door schedule from Surveillance Station.

        Parameters
        ----------
        doorId : str, optional
            The ID of the door to retrieve the schedule for.

        Returns
        -------
        dict[str, object] or str
            The door schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetAccessControlDoorSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_schedule(self,
                            # TODO to check
                            cameraId: str = None) -> dict[str, object] | str:
        """
        Retrieve the schedule for a specific camera.

        Parameters
        ----------
        cameraId : str, optional
            The ID of the camera to retrieve the schedule for.

        Returns
        -------
        dict[str, object] or str
            The camera schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetCameraSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_sys_dependent_schedule(self,
                                   eventType: int = None,
                                   # TODO to check
                                   schedule: Any = None) -> dict[str, object] | str:
        """
        Set the system dependent schedule for Surveillance Station events.

        Parameters
        ----------
        eventType : int, optional
            The type of event to set the schedule for.
        schedule : Any, optional
            The schedule data to apply.

        Returns
        -------
        dict[str, object] or str
            The save result for the system dependent schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetSystemDependentSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_controller_access_schedule(self,
                                       eventType: int = None,
                                       schedule: Any = None,
                                       # TODO to check
                                       doorId: int = None) -> dict[str, object] | str:
        """
        Set the access control schedule for a controller or door.

        Parameters
        ----------
        eventType : int, optional
            The type of event to set the schedule for.
        schedule : Any, optional
            The schedule data to apply.
        doorId : int, optional
            The ID of the door to set the schedule for.

        Returns
        -------
        dict[str, object] or str
            The save result for the access control schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetAccessControlSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_camera_schedule(self,
                            eventType: int = None,
                            schedule: Any = None,
                            # TODO to check
                            cameraId: Any = None) -> dict[str, object] | str:
        """
        Set the schedule for a specific camera in Surveillance Station.

        Parameters
        ----------
        eventType : int, optional
            The type of event to set the schedule for.
        schedule : Any, optional
            The schedule data to apply.
        cameraId : Any, optional
            The ID of the camera to set the schedule for.

        Returns
        -------
        dict[str, object] or str
            The save result for the camera schedule.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Schedule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SetCameraSchedule'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_notification_email_string(self) -> dict[str, object] | str:
        """
        Retrieve the notification email settings string from Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            The notification email settings.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Email'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetSetting'}

        return self.request_data(api_name, api_path, req_param)

    def set_adv_tab_info_filter(self,
                                # TODO to check
                                X: int = None) -> dict[str, object] | str:
        """
        Set the advanced tab information filter for notification emails.

        Parameters
        ----------
        X : int, optional
            The filter value to set (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the advanced tab filter.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.Email'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Set'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def create_sms_service_provider(self,
                                    providerName: str = None,
                                    providerPort: int = None,
                                    providerUrl: str = None,
                                    providerTemplate: str = None,
                                    providerSepChar: str = None,
                                    providerNeedSSL: bool = None) -> dict[str, object] | str:
        """
        Create a new SMS service provider for Surveillance Station notifications.

        Parameters
        ----------
        providerName : str, optional
            The name of the SMS provider.
        providerPort : int, optional
            The port used by the provider.
        providerUrl : str, optional
            The URL of the provider.
        providerTemplate : str, optional
            The message template for the provider.
        providerSepChar : str, optional
            The separator character used by the provider.
        providerNeedSSL : bool, optional
            Whether SSL is required for the provider.

        Returns
        -------
        dict[str, object] or str
            The new SMS service provider.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS.ServiceProvider'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Create'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_sms_provider(self) -> dict[str, object] | str:
        """
        List all SMS service providers configured in Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            List of SMS providers.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS.ServiceProvider'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        return self.request_data(api_name, api_path, req_param)

    def delete_sms_service_provider(self,
                                    # TODO to check
                                    providerName: str = None) -> dict[str, object] | str:
        """
        Delete an SMS service provider from Surveillance Station.

        Parameters
        ----------
        providerName : str, optional
            The name of the SMS provider to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the SMS service provider.
        """
        api_name = 'SYNO.SurveillanceStation.Notification.SMS.ServiceProvider'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_addson_to_update(self) -> dict[str, object] | str:
        """
        Retrieve information about add-ons that require updates in Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            Add-on update information.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetUpdateInfo'}

        return self.request_data(api_name, api_path, req_param)

    def enable_specific_addon(self,
                              service: int = None,
                              # TODO to check
                              servicename: str = None) -> dict[str, object] | str:
        """
        Enable a specific add-on in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to enable.
        servicename : str, optional
            The name of the add-on service to enable.

        Returns
        -------
        dict[str, object] or str
            The enable result for the add-on.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_specific_addon_update_info(self,
                                       # TODO to check
                                       service: int = None) -> dict[str, object] | str:
        """
        Retrieve update information for a specific add-on in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to check for updates.

        Returns
        -------
        dict[str, object] or str
            Update information.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CheckUpdateInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_specific_addon_info(self,
                                # TODO to check
                                service: int = None) -> dict[str, object] | str:
        """
        Retrieve information for a specific add-on in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to retrieve information for.

        Returns
        -------
        dict[str, object] or str
            Add-on information.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_total_addon_info(self) -> dict[str, object] | str:  # TODO to check
        """
        Retrieve information about all add-ons in Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            List of all add-ons.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        return self.request_data(api_name, api_path, req_param)

    def update_addon_package(self,
                             service: int = None,
                             # TODO to check
                             filePath: str = None) -> dict[str, object] | str:
        """
        Update an add-on package in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to update.
        filePath : str, optional
            The file path to the add-on package (to check).

        Returns
        -------
        dict[str, object] or str
            The update result for the add-on package.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Update'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_addon_status(self,
                           service: int = None) -> dict[str, object] | str:
        """
        Ask whether an add-on finished enabling.

        Parameters
        ----------
        service : int, optional
            The add-on service to ask about, by number. The UI polls service 9
            after enabling an add-on.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``blDone`` is ``True`` once the
            service reached the enabled state, which is what the UI waits for.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        # AddOns serves up to version 2, but CheckEnableDone only exists at 1:
        # version 2 answers 103.
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CheckEnableDone'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_addon(self,
                      service: int = None,
                      # TODO to check
                      serviceName: str = None) -> dict[str, object] | str:
        """
        Disable a specific add-on in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to disable.
        serviceName : str, optional
            The name of the add-on service to disable (to check).

        Returns
        -------
        dict[str, object] or str
            The disable result for the add-on.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_addon_autoupdate(self,
                             service: int = None,
                             # TODO to check
                             BlEnabled: Any = None) -> dict[str, object] | str:
        """
        Set the auto-update setting for a specific add-on in Surveillance Station.

        Parameters
        ----------
        service : int, optional
            The ID of the add-on service to configure.
        BlEnabled : Any, optional
            Whether auto-update is enabled (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the add-on auto-update setting.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetAutoUpdate'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_specific_camera_recording_server(self,
                                                # TODO to check
                                                camIdList: str = None) -> dict[str, object] | str:
        """
        Delete a specific camera recording server in Surveillance Station.

        Parameters
        ----------
        camIdList : str, optional
            List of camera IDs to delete from the recording server (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the camera recording server.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'RecServClear'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_event_analytic(self,
                                  # TODO to check
                                  camIdList: str = None) -> dict[str, object] | str:
        """
        Retrieve camera event analytics from Surveillance Station.

        Parameters
        ----------
        camIdList : str, optional
            List of camera IDs to retrieve analytics for (to check).

        Returns
        -------
        dict[str, object] or str
            Analytics data.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EventCount'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_selected_events(self,
                               dsIdList: str = None,
                               # TODO to check
                               idList: str = None) -> dict[str, object] | str:
        """
        Delete selected events from Surveillance Station.

        Parameters
        ----------
        dsIdList : str, optional
            List of DS IDs for which to delete events.
        idList : str, optional
            List of event IDs to delete (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the selected events.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ClearSelected'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_specific_camera_events(self,
                                      # TODO to check
                                      camIdList: str = None) -> dict[str, object] | str:
        """
        Delete events for specific cameras in Surveillance Station.

        Parameters
        ----------
        camIdList : str, optional
            List of camera IDs for which to delete events (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the camera events.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Clear'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_analytic_history(self,
                             deviceList: Any = None,
                             type: int = None,
                             subType: int = None,
                             fromTime: int = None,
                             toTime: int = None,
                             limit: int = None,
                             start: int = None,
                             lock: int = None,
                             specified_type: int = None,
                             specifiedIntersectType: int = None,
                             startIdMap: Any = None,
                             srcId: int = None,
                             attributes: Any = None,
                             dayRangeFrom: int = None,
                             dayRangeTo: int = None
                             ) -> dict[str, object] | str:
        """
        Read the alerts the analytics have raised.

        Parameters
        ----------
        deviceList : Any, optional
            The devices to read, as the UI sends them.
        type : int, optional
            Only this kind of alert.
        subType : int, optional
            Only this sub kind, when ``type`` is given.
        fromTime : int, optional
            Start of the window, as a Unix timestamp.
        toTime : int, optional
            End of the window, as a Unix timestamp.
        limit : int, optional
            How many alerts to return.
        start : int, optional
            Where to start in the list.
        lock : int, optional
            Filter by lock state: 0 for all, 1 for locked, 2 for unlocked.
        specified_type : int, optional
            The alert type the UI filters on by name.
        specifiedIntersectType : int, optional
            How the filters combine.
        startIdMap : Any, optional
            Resume a paginated read from the previous answer.
        srcId : int, optional
            The source the alerts come from.
        attributes : Any, optional
            Additional attributes to filter on.
        dayRangeFrom : int, optional
            First day of the window, as days before today.
        dayRangeTo : int, optional
            Last day of the window, as days before today.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``history`` holds the alerts,
            ``total`` counts them and ``auInfo`` describes the sources.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1), 'method': 'Enum'}

        deviceList = self._json_param(deviceList)
        startIdMap = self._json_param(startIdMap)
        attributes = self._json_param(attributes)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_analytic_history_by_filter(self,
                                       camIdList: str = None,
                                       dsId: int = None,
                                       lock: int = None,
                                       # TODO to check
                                       typeList: str = None) -> dict[str, object] | str:
        """
        Retrieve analytic history for cameras by filter in Surveillance Station.

        Parameters
        ----------
        camIdList : str, optional
            List of camera IDs to filter.
        dsId : int, optional
            The DS ID to filter.
        lock : int, optional
            Lock status to filter.
        typeList : str, optional
            List of analytic types as a string (to check).

        Returns
        -------
        dict[str, object] or str
            Filtered analytic history data.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'RecServerEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unklock_selected_events(self,
                                dsId: int = None,
                                # TODO to check
                                idList: str = None) -> dict[str, object] | str:
        """
        Unlock selected events in Surveillance Station.

        Parameters
        ----------
        dsId : int, optional
            The DS ID for which to unlock events.
        idList : str, optional
            List of event IDs to unlock (to check).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the selected events.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_camera_analytic_trigger(self,
                                    # TODO to check
                                    trigCamIdList: str = None) -> dict[str, object] | str:
        """
        Trigger camera analytics for specified cameras in Surveillance Station.

        Parameters
        ----------
        trigCamIdList : str, optional
            List of camera IDs to trigger analytics for (to check).

        Returns
        -------
        dict[str, object] or str
            The send result for the analytic trigger.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Trigger'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def flush_event_header(self,
                           # TODO to check
                           eventId: str = None) -> dict[str, object] | str:
        """
        Flush the header of a specific event in Surveillance Station.

        Parameters
        ----------
        eventId : str, optional
            The ID of the event to flush the header for (to check).

        Returns
        -------
        dict[str, object] or str
            The flush result for the event header.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'EventFlushHeader'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_selected_events(self,
                             dsId: int = None,
                             # TODO to check
                             idList: str = None) -> dict[str, object] | str:
        """
        Lock selected events in Surveillance Station.

        Parameters
        ----------
        dsId : int, optional
            The DS ID for which to lock events.
        idList : str, optional
            List of event IDs to lock (to check).

        Returns
        -------
        dict[str, object] or str
            The lock result for the selected events.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_analytic_event_from_rec_server(self,
                                           camIdList: str = None,
                                           # TODO to check
                                           idList: int = None) -> dict[str, object] | str:
        """
        Retrieve analytic event counts from the recording server for specified cameras.

        Parameters
        ----------
        camIdList : str, optional
            Comma-separated list of camera IDs to query.
        idList : int, optional
            Additional ID list parameter (to check).

        Returns
        -------
        dict[str, object] or str
            Analytic event count data.
        """
        api_name = 'SYNO.SurveillanceStation.Alert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'RecServerEventCount'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_analytic_settings(self,
                               camId: int = None,
                               type: int = None,
                               showFrame: bool = None,
                               showLine: bool = None,
                               showVirtualFence: bool = None,
                               beep: bool = None,
                               sens: int = None,
                               dwellTime: int = None,
                               direction: int = None,
                               objSize: int = None,
                               # TODO to check
                               region: str = None) -> dict[str, object] | str:
        """
        Save analytic settings for a specific camera.

        Parameters
        ----------
        camId : int, optional
            Camera ID to apply settings to.
        type : int, optional
            Type of analytic.
        showFrame : bool, optional
            Whether to display the frame.
        showLine : bool, optional
            Whether to display lines.
        showVirtualFence : bool, optional
            Whether to display virtual fences.
        beep : bool, optional
            Whether to enable beep on event.
        sens : int, optional
            Sensitivity setting.
        dwellTime : int, optional
            Dwell time setting.
        direction : int, optional
            Direction setting.
        objSize : int, optional
            Object size setting.
        region : str, optional
            Region definition (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the analytic settings.
        """
        api_name = 'SYNO.SurveillanceStation.Alert.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_if_snapshot_exist(self,
                                # TODO to check
                                id: int = None) -> dict[str, object] | str:
        """
        Check if a snapshot exists for a given ID.

        Parameters
        ----------
        id : int, optional
            Snapshot ID to check (to check).

        Returns
        -------
        dict[str, object] or str
            Existence status.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ChkFileExist'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_snapshot_modification(self,
                                   id: int = None,
                                   createCopy: bool = None,
                                   width: int = None,
                                   height: int = None,
                                   byteSize: int = None,
                                   # TODO to check
                                   imageData: str = None) -> dict[str, object] | str:
        """
        Save modifications to a snapshot.

        Parameters
        ----------
        id : int, optional
            Snapshot ID to modify.
        createCopy : bool, optional
            Whether to create a copy of the snapshot.
        width : int, optional
            Width of the snapshot.
        height : int, optional
            Height of the snapshot.
        byteSize : int, optional
            Size of the snapshot in bytes.
        imageData : str, optional
            Image data (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the snapshot changes.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Edit'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_snapshot_by_category(self,
                                   keyword: str = None,
                                   dsfrom: int = None,
                                   to: int = None,
                                   timezoneOffset: int = None,
                                   byteSize: int = None,
                                   # TODO to check
                                   imageData: str = None) -> dict[str, object] | str:
        """
        Count snapshots by category within a specified range.

        Parameters
        ----------
        keyword : str, optional
            Keyword to filter snapshots.
        dsfrom : int, optional
            Start timestamp.
        to : int, optional
            End timestamp.
        timezoneOffset : int, optional
            Timezone offset.
        byteSize : int, optional
            Size of the snapshot in bytes.
        imageData : str, optional
            Image data (to check).

        Returns
        -------
        dict[str, object] or str
            Count data.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_any_locked_snapshot(self,
                                  id: str = None,
                                  dsfrom: int = None,
                                  to: int = None,
                                  # TODO to check
                                  keyword: str = None) -> dict[str, object] | str:
        """
        Check if any locked snapshots exist within a specified range.

        Parameters
        ----------
        id : str, optional
            Snapshot ID(s) to check.
        dsfrom : int, optional
            Start timestamp.
        to : int, optional
            End timestamp.
        keyword : str, optional
            Keyword to filter snapshots (to check).

        Returns
        -------
        dict[str, object] or str
            Lock status.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ChkContainLocked'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_snapshot_by_filter(self,
                                  dsfrom: int = None,
                                  to: int = None,
                                  # TODO to check
                                  keyword: str = None) -> dict[str, object] | str:
        """
        Unlock snapshots by filter within a specified range.

        Parameters
        ----------
        dsfrom : int, optional
            Start timestamp.
        to : int, optional
            End timestamp.
        keyword : str, optional
            Keyword to filter snapshots (to check).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the matching snapshots.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'UnlockFiltered'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_snapshot_information(self,
                                  idList: str = None,
                                  start: int = None,
                                  limit: int = None,
                                  dsfrom: int = None,
                                  to: int = None,
                                  keyword: str = None,
                                  imgSize: int = None,
                                  blIncludeAuInfo: bool = None,
                                  blIncludeRecCnt: bool = None,
                                  # TODO to check
                                  camId: int = None) -> dict[str, object] | str:
        """
        List snapshot information with optional filters.

        Parameters
        ----------
        idList : str, optional
            Comma-separated list of snapshot IDs.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        dsfrom : int, optional
            Start timestamp.
        to : int, optional
            End timestamp.
        keyword : str, optional
            Keyword to filter snapshots.
        imgSize : int, optional
            Image size filter.
        blIncludeAuInfo : bool, optional
            Whether to include additional info.
        blIncludeRecCnt : bool, optional
            Whether to include recording count.
        camId : int, optional
            Camera ID filter (to check).

        Returns
        -------
        dict[str, object] or str
            List of snapshot information.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_snapshot(self,
                        # TODO to check
                        objList: Any = None) -> dict[str, object] | str:
        """
        Unlock specific snapshots.

        Parameters
        ----------
        objList : Any, optional
            List of snapshot objects to unlock (to check).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the snapshots.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def take_snapshot(self,
                      dsId: int = None,
                      camId: int = None,
                      # TODO to check
                      blSave: bool = None) -> dict[str, object] | str:
        """
        Take a snapshot for a specific camera and DS.

        Parameters
        ----------
        dsId : int, optional
            DS ID for the snapshot.
        camId : int, optional
            Camera ID for the snapshot.
        blSave : bool, optional
            Whether to save the snapshot (to check).

        Returns
        -------
        dict[str, object] or str
            The take result for the snapshot.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'TakeSnapshot'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def get_snapshot_setting_function(self) -> dict[str, object] | str:
        """
        Retrieve the snapshot setting function.

        Returns
        -------
        dict[str, object] or str
            Snapshot setting information.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetSetting'}

        return self.request_data(api_name, api_path, req_param)

    def delete_snapshot_by_filter(self,
                                  deleteAllCommand: bool = None,
                                  dsfrom: int = None,
                                  to: int = None,
                                  # TODO to check
                                  keyword: str = None) -> dict[str, object] | str:
        """
        Delete snapshots by filter within a specified range.

        Parameters
        ----------
        deleteAllCommand : bool, optional
            Whether to delete all snapshots.
        dsfrom : int, optional
            Start timestamp.
        to : int, optional
            End timestamp.
        keyword : str, optional
            Keyword to filter snapshots (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the matching snapshots.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteFiltered'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    if key == 'dsfrom':
                        req_param[str('from')] = val
                    else:
                        req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_snapshot_image(self,
                           id: int = None,
                           # TODO to modify for download?
                           imgSize: int = None) -> dict[str, object] | str:
        """
        Retrieve a snapshot image by ID.

        Parameters
        ----------
        id : int, optional
            Snapshot ID to retrieve.
        imgSize : int, optional
            Image size (to modify for download?).

        Returns
        -------
        dict[str, object] or str
            Snapshot image data.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'LoadSnapshot'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_snapshot_image(self,
                            objList: Any = None) -> dict[str, object] | str:
        """
        Lock specific snapshot images.

        Parameters
        ----------
        objList : Any, optional
            List of snapshot objects to lock.

        Returns
        -------
        dict[str, object] or str
            The lock result for the snapshot images.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO: fix typo
    def downld_single_snapshot(self,
                               # TODO not working
                               id: int = None) -> dict[str, object] | str:
        """
        Download a single snapshot by ID.

        Parameters
        ----------
        id : int, optional
            Snapshot ID to download (not working).

        Returns
        -------
        dict[str, object] or str
            Download result.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Download'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_new_snapshot_setting(self,
                                  dispSnapshot: bool = None,
                                  dispDuration: int = None,
                                  limitTotalSize: bool = None,
                                  limitSizeInGb: int = None,
                                  addTimestamp: bool = None,
                                  timestampPosition: int = None) -> dict[str, object] | str:
        """
        Save new snapshot settings.

        Parameters
        ----------
        dispSnapshot : bool, optional
            Whether to display snapshots.
        dispDuration : int, optional
            Display duration for snapshots.
        limitTotalSize : bool, optional
            Whether to limit total snapshot size.
        limitSizeInGb : int, optional
            Limit size in GB.
        addTimestamp : bool, optional
            Whether to add a timestamp to snapshots.
        timestampPosition : int, optional
            Position of the timestamp.

        Returns
        -------
        dict[str, object] or str
            The snapshot settings under ``data['setting']``.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_snapshot(self,
                      camName: str = None,
                      createdTm: int = None,
                      width: int = None,
                      height: int = None,
                      byteSize: int = None,
                      # TODO to check
                      imageData: str = None) -> dict[str, object] | str:
        """
        Save a new snapshot.

        Parameters
        ----------
        camName : str, optional
            Name of the camera.
        createdTm : int, optional
            Creation timestamp.
        width : int, optional
            Width of the snapshot.
        height : int, optional
            Height of the snapshot.
        byteSize : int, optional
            Size of the snapshot in bytes.
        imageData : str, optional
            Image data (to check).

        Returns
        -------
        dict[str, object] or str
            The new snapshot details under ``data`` (``snapshotId``,
            ``createTime``, ``blShareAvail``).
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def check_snapshot_status(self,
                              dispSnapshot: bool = None) -> dict[str, object] | str:
        """
        Check the status of snapshot display.

        Parameters
        ----------
        dispSnapshot : bool, optional
            Whether to display snapshots.

        Returns
        -------
        dict[str, object] or str
            Status information.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ChkSnapshotValid'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_visualstation(self,
                             # TODO to check
                             vslist: str = None) -> dict[str, object] | str:
        """
        Enable VisualStation devices.

        Parameters
        ----------
        vslist : str, optional
            Comma-separated list of VisualStation IDs to enable (to check).

        Returns
        -------
        dict[str, object] or str
            The enable result for the VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def update_vs_network_config(self,
                                 vsMAc: str = None,
                                 ip: str = None,
                                 mask: str = None,
                                 gateway: str = None,
                                 blDhcp: bool = None,
                                 # TODO to check
                                 name: str = None) -> dict[str, object] | str:
        """
        Update the network configuration for a VisualStation device.

        Parameters
        ----------
        vsMAc : str, optional
            MAC address of the VisualStation.
        ip : str, optional
            IP address to assign.
        mask : str, optional
            Subnet mask.
        gateway : str, optional
            Gateway address.
        blDhcp : bool, optional
            Whether to use DHCP.
        name : str, optional
            Name of the VisualStation (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the VisualStation network configuration.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ReqNetConfig'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_visualstation_by_id(self,
                                 # TODO to check
                                 vslist: str = None) -> dict[str, object] | str:
        """
        Lock VisualStation devices by ID.

        Parameters
        ----------
        vslist : str, optional
            Comma-separated list of VisualStation IDs to lock (to check).

        Returns
        -------
        dict[str, object] or str
            The lock result for the VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def enumerate_vs_owner_info(self) -> dict[str, object] | str:
        """
        Enumerate VisualStation owner information.

        Returns
        -------
        dict[str, object] or str
            Owner information.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        return self.request_data(api_name, api_path, req_param)

    def unlock_visualstation_by_id(self,
                                   # TODO to check
                                   vslist: str = None) -> dict[str, object] | str:
        """
        Unlock VisualStation devices by ID.

        Parameters
        ----------
        vslist : str, optional
            Comma-separated list of VisualStation IDs to unlock (to check).

        Returns
        -------
        dict[str, object] or str
            The unlock result for the VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_visualstation_by_id(self,
                                    # TODO to check
                                    vslist: str = None) -> dict[str, object] | str:
        """
        Disable VisualStation devices by ID.

        Parameters
        ----------
        vslist : str, optional
            Comma-separated list of VisualStation IDs to disable (to check).

        Returns
        -------
        dict[str, object] or str
            The disable result for the VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_specific_visualstation(self,
                                      # TODO to check
                                      vslist: str = None) -> dict[str, object] | str:
        """
        Delete specific VisualStation devices by ID.

        Parameters
        ----------
        vslist : str, optional
            Comma-separated list of VisualStation IDs to delete (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_layout_visualstation(self,
                                       # TODO to check
                                       vsId: int = None) -> dict[str, object] | str:
        """
        Enumerate VisualStation layouts.

        Parameters
        ----------
        vsId : int, optional
            VisualStation ID to filter layouts (to check).

        Returns
        -------
        dict[str, object] or str
            Layout information.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_layout_information(self,
                                id: int = None,
                                vsId: int = None,
                                name: str = None,
                                canGrpId: int = None,
                                isDefault: int = None,
                                isFixAspectRatio: int = None,
                                layoutType: int = None,
                                channelList: Any = None,
                                # TODO to check
                                customPosList: str = None) -> dict[str, object] | str:
        """
        Save layout information for a VisualStation.

        Parameters
        ----------
        id : int, optional
            Layout ID.
        vsId : int, optional
            VisualStation ID.
        name : str, optional
            Name of the layout.
        canGrpId : int, optional
            Camera group ID.
        isDefault : int, optional
            Whether this is the default layout.
        isFixAspectRatio : int, optional
            Whether to fix the aspect ratio.
        layoutType : int, optional
            Type of the layout.
        channelList : Any, optional
            List of channels in the layout.
        customPosList : str, optional
            Custom position list (to check).

        Returns
        -------
        dict[str, object] or str
            The save result for the VisualStation layout.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_layout_visualstation(self,
                                    id: int = None,
                                    # TODO to check
                                    vsId: int = None) -> dict[str, object] | str:
        """
        Delete a VisualStation layout.

        Parameters
        ----------
        id : int, optional
            Layout ID to delete.
        vsId : int, optional
            VisualStation ID (to check).

        Returns
        -------
        dict[str, object] or str
            The delete result for the VisualStation layout.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def clear_visualstation_search_result(self) -> dict[str, object] | str:
        """
        Clear VisualStation search results.

        Returns
        -------
        dict[str, object] or str
            The clear result for the search results.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Start'}

        return self.request_data(api_name, api_path, req_param)

    def get_visualstation_ip_info(self,
                                  # TODO to check
                                  ip: int = None) -> dict[str, object] | str:
        """
        Retrieve VisualStation IP information.

        Parameters
        ----------
        ip : int, optional
            IP address to search for (to check).

        Returns
        -------
        dict[str, object] or str
            IP information.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SearchIP'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def stop_previous_visualstation_search(self) -> dict[str, object] | str:
        """
        Stop the previous VisualStation search operation.

        Returns
        -------
        dict[str, object] or str
            The stop result for the previous search.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Stop'}

        return self.request_data(api_name, api_path, req_param)

    def get_visualstation_list(self,
                               # TODO to check
                               offset: int = None) -> dict[str, object] | str:
        """
        Retrieve the list of VisualStation devices.

        Parameters
        ----------
        offset : int, optional
            Offset for pagination (to check).

        Returns
        -------
        dict[str, object] or str
            List of VisualStation devices.
        """
        api_name = 'SYNO.SurveillanceStation.VisualStation.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'InfoGet'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_number_of_controller(self) -> dict[str, object] | str:
        """
        Get the number of controllers in the system.

        Returns
        -------
        dict[str, object] or str
            Number of controllers.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetUpdateInfo'}

        return self.request_data(api_name, api_path, req_param)

    def get_cardholder_count(self, filterKeyword: str = None) -> dict[str, object] | str:
        """
        Get the count of cardholders, optionally filtered by keyword.

        Parameters
        ----------
        filterKeyword : str, optional
            Keyword to filter cardholders.

        Returns
        -------
        dict[str, object] or str
            Cardholder count.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategoryCardHolder'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_all_controllers_logger(self) -> dict[str, object] | str:
        """
        Enumerate all controller logger configurations.

        Returns
        -------
        dict[str, object] or str
            Logger configuration information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnumLogConfig'}

        return self.request_data(api_name, api_path, req_param)

    def get_cardholder_photo(self,
                             photo_name: str = None,
                             # TODO to check
                             isRedirectCgi: bool = None) -> dict[str, object] | str:
        """
        Retrieve a cardholder's photo.

        Parameters
        ----------
        photo_name : str, optional
            Name of the photo file.
        isRedirectCgi : bool, optional
            Whether to redirect to CGI for the photo (to check).

        Returns
        -------
        dict[str, object] or str
            Photo data.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetCardholderPhoto'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_log_count(self,
                      start: int = None,
                      limit: int = None,
                      filterType: int = None,
                      filterEventSource: Any = None,
                      filterSource: int = None,
                      filterEventSourceItem: int = None,
                      filterTimeFrom: int = None,
                      filterTimeTo: int = None,
                      filterKeyword: str = None,
                      timezoneOffset: int = None,
                      doorIds: str = None,
                      eventTypes: str = None,
                      update: int = None) -> dict[str, object] | str:
        """
        Get the count of logs with optional filters.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        filterType : int, optional
            Type of filter to apply.
        filterEventSource : Any, optional
            Event source filter.
        filterSource : int, optional
            Source filter.
        filterEventSourceItem : int, optional
            Event source item filter.
        filterTimeFrom : int, optional
            Start time for filtering.
        filterTimeTo : int, optional
            End time for filtering.
        filterKeyword : str, optional
            Keyword to filter logs.
        timezoneOffset : int, optional
            Timezone offset.
        doorIds : str, optional
            Door IDs filter.
        eventTypes : str, optional
            Event types filter.
        update : int, optional
            Update flag.

        Returns
        -------
        dict[str, object] or str
            Log count.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategoryLog'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_cardholder_info(self,
                            start: int = None,
                            limit: int = None,
                            filterKeyword: str = None,
                            filterStatus: int = None,
                            filterCtrlerId: int = None) -> dict[str, object] | str:
        """
        Retrieve cardholder information with optional filters.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        filterKeyword : str, optional
            Keyword to filter cardholders.
        filterStatus : int, optional
            Status filter.
        filterCtrlerId : int, optional
            Controller ID filter.

        Returns
        -------
        dict[str, object] or str
            Cardholder information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnumCardHolder'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def retrieve_last_access_credential(self,
                                        ctrlerId: int = None,
                                        # TODO to check
                                        idPtId: int = None) -> dict[str, object] | str:
        """
        Retrieve the last access credential for a controller.

        Parameters
        ----------
        ctrlerId : int, optional
            Controller ID.
        idPtId : int, optional
            ID/point ID (to check).

        Returns
        -------
        dict[str, object] or str
            Last access credential information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'RetrieveLastCard'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_disable_controller(self,
                                  blEnable: bool = None,
                                  arrayJson: str = None) -> dict[str, object] | str:
        """
        Enable or disable controllers.

        Parameters
        ----------
        blEnable : bool, optional
            Whether to enable (True) or disable (False) controllers.
        arrayJson : str, optional
            JSON array of controller IDs.

        Returns
        -------
        dict[str, object] or str
            The enable or disable result for the controllers.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnableCtrler'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def acknowledge_all_alarm_level_log(self,
                                        start: int = None,
                                        limit: int = None,
                                        filterEventSource: Any = None,
                                        filterSource: int = None,
                                        filterEventSourceItem: str = None,
                                        filterTimeFrom: int = None,
                                        filterKeyword: str = None,
                                        doorIds: str = None,
                                        eventTypes: str = None,
                                        update: int = None) -> dict[str, object] | str:
        """
        Acknowledge all alarm level logs with optional filters.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        filterEventSource : Any, optional
            Event source filter.
        filterSource : int, optional
            Source filter.
        filterEventSourceItem : str, optional
            Event source item filter.
        filterTimeFrom : int, optional
            Start time for filtering.
        filterKeyword : str, optional
            Keyword to filter logs.
        doorIds : str, optional
            Door IDs filter.
        eventTypes : str, optional
            Event types filter.
        update : int, optional
            Update flag.

        Returns
        -------
        dict[str, object] or str
            The acknowledge result for the alarm logs.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'AckAlarm'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def modify_controller_logger_config(self,
                                        # TODO to check
                                        data: Any = None) -> dict[str, object] | str:
        """
        Modify the logger configuration for a controller.

        Parameters
        ----------
        data : Any, optional
            Logger configuration data (see example in docstring).

        Returns
        -------
        dict[str, object] or str
            The save result for the controller logger configuration.

        Notes
        -----
        Example data:
            data = {
                "log_evt": "11111111111111111111111111111111111111",
                "id": 97,
                "log_alarm": "00111111111111111111111111111111111111"
            }
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveLogConfig'}

        """data example:

        data={"log_evt":"11111111111111111111111111111111111111",
              "id": 97, "log_alarm":"00111111111111111111111111111111111111"}"""

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_controller_settings(self,
                                 arrayJson: str = None) -> dict[str, object] | str:
        r"""
        Save controller settings for Surveillance Station.

        Parameters
        ----------
        arrayJson : str, optional
            JSON string representing controller settings. Example:
            \[\{"enable": true, "id": 97, "name": "ctrler1", "host": "10.13.12.173", "port": 80,
              "model": "A1001", "username": "root", "password": "Q__Q-__-", "time_server":
              "SurveillanceStation", "time_zone": "Fiji", "door": \[\{"id": 231, "name": "FrontDoor",
              "enable_cam": true, "cam_ds_id": 0, "cam_id": 13\}\]\}\]

        Returns
        -------
        dict[str, object] or str
            The save result for the controller settings.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        """arrayJson example:

           arrayJson="\\[\\{\"enable\":true,\"id\":97,\"name\":\"ctrler1\",\"host\":\"10.13.12.173\",\"port\":80,
                        \"model\":\"A1001\",\"username\":\"root\",\"password\":\"Q__Q-__-\",\"time_server\":
                        \"SurveillanceStation\",\"time_zone\":\"Fiji\",\"door\":\\[\\{\"id\":231,\"name\":\"FrontDoor\",
                        \"enable_cam\":true,\"cam_ds_id\":0,\"cam_id\":13\\}\\]\\}\\]\" """

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def download_filtered_logs(self,
                               start: int = None,
                               limit: int = None,
                               filterType: int = None,
                               filterEventSource: int = None,
                               filterSource: int = None,
                               filterEventSourceItem: str = None,
                               filterTimeFrom: int = None,
                               filterTimeTo: int = None,
                               filterKeyword: str = None,
                               doorIds: str = None,
                               eventTypes: str = None,
                               # TODO to modify for download?
                               update: int = None) -> dict[str, object] | str:
        """
        Download filtered logs from Surveillance Station.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        filterType : int, optional
            Type of filter to apply.
        filterEventSource : int, optional
            Event source filter.
        filterSource : int, optional
            Source filter.
        filterEventSourceItem : str, optional
            Event source item filter.
        filterTimeFrom : int, optional
            Start time for filtering.
        filterTimeTo : int, optional
            End time for filtering.
        filterKeyword : str, optional
            Keyword to filter logs.
        doorIds : str, optional
            Door IDs filter.
        eventTypes : str, optional
            Event types filter.
        update : int, optional
            Update flag.

        Returns
        -------
        dict[str, object] or str
            Downloaded log data.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DownloadLog'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_door_name_from_controller(self,
                                      ctrlerId: int = None,
                                      ip: str = None,
                                      port: int = None,
                                      userName: str = None,
                                      # TODO to check
                                      password: int = None) -> dict[str, object] | str:
        """
        Retrieve door names from a specific controller.

        Parameters
        ----------
        ctrlerId : int, optional
            Controller ID.
        ip : str, optional
            Controller IP address.
        port : int, optional
            Controller port.
        userName : str, optional
            Username for authentication.
        password : int, optional
            Password for authentication (to check).

        Returns
        -------
        dict[str, object] or str
            Door names.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetDoorNames'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def test_connection_and_authentication(self,
                                           ctrlerId: int = None,
                                           ip: str = None,
                                           port: int = None,
                                           userName: str = None,
                                           # TODO to check
                                           password: int = None) -> dict[str, object] | str:
        """
        Test connection and authentication to a controller.

        Parameters
        ----------
        ctrlerId : int, optional
            Controller ID.
        ip : str, optional
            Controller IP address.
        port : int, optional
            Controller port.
        userName : str, optional
            Username for authentication.
        password : int, optional
            Password for authentication (to check).

        Returns
        -------
        dict[str, object] or str
            The connection and authentication test result.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'TestConnect'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_controller_list_info(self,
                                       dsId: int = None,
                                       start: int = None,
                                       limit: int = None,
                                       update: int = None,
                                       blIncludeRecCnt: bool = None,
                                       # TODO to check
                                       blIncludeAuInfo: bool = None) -> dict[str, object] | str:
        """
        Enumerate controller list information.

        Parameters
        ----------
        dsId : int, optional
            Controller to read; 0 is the local one.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        update : int, optional
            Update flag.
        blIncludeRecCnt : bool, optional
            Whether to include record count.
        blIncludeAuInfo : bool, optional
            Whether to include additional info (to check).

        Returns
        -------
        dict[str, object] or str
            Controller list information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_cardholder_setting(self,
                                arrayJson: str = None) -> dict[str, object] | str:
        """
        Save cardholder settings.

        Parameters
        ----------
        arrayJson : str, optional
            JSON string representing cardholder settings.

        Returns
        -------
        dict[str, object] or str
            The save result for the cardholder settings.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveCardHolder'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_door_info(self,
                            DoorIds: str = None) -> dict[str, object] | str:
        """
        Enumerate door information.

        Parameters
        ----------
        DoorIds : str, optional
            Comma-separated list of door IDs.

        Returns
        -------
        dict[str, object] or str
            Door information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListDoor'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def clear_logs_surveillance_station(self,
                                        filterType: int = None,
                                        filterEventSource: Any = None,
                                        filterSource: int = None,
                                        filterEventSourceItem: str = None,
                                        filterTimeFrom: int = None,
                                        filterTimeTo: int = None,
                                        filterKeyword: str = None,
                                        doorIds: str = None,
                                        eventTypes: str = None,
                                        update: int = None) -> dict[str, object] | str:
        """
        Clear logs in Surveillance Station with optional filters.

        Parameters
        ----------
        filterType : int, optional
            Type of filter to apply.
        filterEventSource : Any, optional
            Event source filter.
        filterSource : int, optional
            Source filter.
        filterEventSourceItem : str, optional
            Event source item filter.
        filterTimeFrom : int, optional
            Start time for filtering.
        filterTimeTo : int, optional
            End time for filtering.
        filterKeyword : str, optional
            Keyword to filter logs.
        doorIds : str, optional
            Door IDs filter.
        eventTypes : str, optional
            Event types filter.
        update : int, optional
            Update flag.

        Returns
        -------
        dict[str, object] or str
            The clear result for the matching logs.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ClearLog'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_all_user_privilege(self) -> dict[str, object] | str:
        """
        List all user privileges in Surveillance Station.

        Returns
        -------
        dict[str, object] or str
            List of user privileges.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListPrivilege'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def manual_lock_operation(self,
                              doorId: int = None,
                              # TODO to check
                              operation: int = None) -> dict[str, object] | str:
        """
        Perform a manual lock or unlock operation on a door.

        Parameters
        ----------
        doorId : int, optional
            Door ID to operate on.
        operation : int, optional
            Operation code (to check).

        Returns
        -------
        dict[str, object] or str
            The run result for the door lock or unlock command.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DoorControl'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_user_door_priv_setting(self,
                                    arrayJson: str = None) -> dict[str, object] | str:
        """
        Save user door privilege settings.

        Parameters
        ----------
        arrayJson : str, optional
            JSON string representing user door privilege settings.

        Returns
        -------
        dict[str, object] or str
            The save result for the user door privileges.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SavePrivilege'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_all_logs(self,
                      start: int = None,
                      limit: int = None,
                      filterType: int = None,
                      filterEventSource: Any = None,
                      filterSource: int = None,
                      filterEventSourceItem: str = None,
                      filterTimeFrom: int = None,
                      filterTimeTo: int = None,
                      filterKeyword: str = None,
                      timezoneOffset: int = None,
                      doorIds: str = None,
                      eventTypes: str = None,
                      update: int = None,
                      blIncludeRecCnt: bool = None,
                      blIncludeAuInfo: bool = None) -> dict[str, object] | str:
        """
        List all logs in Surveillance Station with optional filters.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        filterType : int, optional
            Type of filter to apply.
        filterEventSource : Any, optional
            Event source filter.
        filterSource : int, optional
            Source filter.
        filterEventSourceItem : str, optional
            Event source item filter.
        filterTimeFrom : int, optional
            Start time for filtering.
        filterTimeTo : int, optional
            End time for filtering.
        filterKeyword : str, optional
            Keyword to filter logs.
        timezoneOffset : int, optional
            Timezone offset.
        doorIds : str, optional
            Door IDs filter.
        eventTypes : str, optional
            Event types filter.
        update : int, optional
            Update flag.
        blIncludeRecCnt : bool, optional
            Whether to include record count.
        blIncludeAuInfo : bool, optional
            Whether to include additional info.

        Returns
        -------
        dict[str, object] or str
            List of logs.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListLog'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_selected_controller(self, ids: str = None) -> dict[str, object] | str:
        """
        Delete selected controllers from Surveillance Station.

        Parameters
        ----------
        ids : str, optional
            Comma-separated string of controller IDs to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the selected controllers.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def retrieve_data_from_controller(self, ctrlerId: str = None) -> dict[str, object] | str:
        """
        Retrieve data from a specific controller.

        Parameters
        ----------
        ctrlerId : str, optional
            ID of the controller to retrieve data from.

        Returns
        -------
        dict[str, object] or str
            Retrieved data.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Retrieve'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def block_cardholder(self, arrayJson: str = None) -> dict[str, object] | str:
        """
        Block cardholders in Surveillance Station.

        Parameters
        ----------
        arrayJson : str, optional
            JSON string representing cardholder(s) to block.

        Returns
        -------
        dict[str, object] or str
            The block result for the cardholders.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'BlockCardHolder'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_controller_count(self) -> dict[str, object] | str:
        """
        Get the count of controllers by category.

        Returns
        -------
        dict[str, object] or str
            Controller count.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategory'}

        return self.request_data(api_name, api_path, req_param)

    def start_controller_search(self) -> dict[str, object] | str:
        """
        Start searching for controllers.

        Returns
        -------
        dict[str, object] or str
            The start result for the controller search.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Start'}

        return self.request_data(api_name, api_path, req_param)

    def get_controller_search_info(self,
                                   pid: int = None,
                                   offset: int = None) -> dict[str, object] | str:
        """
        Get information about the current controller search.

        Parameters
        ----------
        pid : int, optional
            Process ID of the search.
        offset : int, optional
            Offset for paginated results.

        Returns
        -------
        dict[str, object] or str
            Search information.
        """
        api_name = 'SYNO.SurveillanceStation.AxisAcsCtrler.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enumerate_digital_output(self,
                                 # TODO to check
                                 camId: int = None) -> dict[str, object] | str:
        """
        Enumerate digital output devices.

        Parameters
        ----------
        camId : int, optional
            Camera ID to filter digital outputs.

        Returns
        -------
        dict[str, object] or str
            List of digital outputs.
        """
        api_name = 'SYNO.SurveillanceStation.DigitalOutput'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_digital_output_parameters(self,
                                       camId: int = None,
                                       idx: int = None,
                                       keep_setting: bool = None,
                                       normal_state: int = None,
                                       # TODO to check
                                       trigger_state: bool = None) -> dict[str, object] | str:
        """
        Save parameters for a digital output device.

        Parameters
        ----------
        camId : int, optional
            Camera ID.
        idx : int, optional
            Index of the digital output.
        keep_setting : bool, optional
            Whether to keep the current setting.
        normal_state : int, optional
            Normal state value.
        trigger_state : bool, optional
            Trigger state value.

        Returns
        -------
        dict[str, object] or str
            The save result for the digital output parameters.
        """
        api_name = 'SYNO.SurveillanceStation.DigitalOutput'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def long_polling_digital_output_status(self,
                                           camId: int = None,
                                           idx: int = None,
                                           keep: bool = None,
                                           setNormalCap: bool = None,
                                           normal: int = None,
                                           trigger: bool = None,
                                           # TODO to check
                                           timeOut: int = None) -> dict[str, object] | str:
        """
        Perform long polling to get the status of a digital output.

        Parameters
        ----------
        camId : int, optional
            Camera ID.
        idx : int, optional
            Index of the digital output.
        keep : bool, optional
            Whether to keep polling.
        setNormalCap : bool, optional
            Set normal capability.
        normal : int, optional
            Normal state value.
        trigger : bool, optional
            Trigger state value.
        timeOut : int, optional
            Timeout for polling.

        Returns
        -------
        dict[str, object] or str
            Status information.
        """
        api_name = 'SYNO.SurveillanceStation.DigitalOutput'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'PollState'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def ctrl_led(self,
                 camId: int = None,
                 ctrlVal: bool = False) -> dict[str, object] | str:
        """
        Control the white LED on a camera that supports ``ledCap``.

        The camera LED status is available via
        :meth:`camera_list` with ``optimize=True`` as
        ``whiteLedStatus`` (0 = Off, 1 = On).

        Only works on cameras that report ``ledCap`` in
        :meth:`get_camera_info`.

        Parameters
        ----------
        camId : int
            Camera ID (from :meth:`camera_list`).

        ctrlVal : bool, default=False
            ``True`` to turn the LED on, ``False`` to turn it off.

        Returns
        -------
        dict[str, object] or str
            The switch result for the white LED.

        See Also
        --------
        :meth:`camera_list` : Returns ``whiteLedStatus`` when optimize=True.
        :meth:`get_camera_info` : Returns ``ledCap`` capability flag.

        Examples
        --------
        ```python
        # Turn the LED on
        ss.ctrl_led(camId=1, ctrlVal=True)

        # Turn the LED off
        ss.ctrl_led(camId=1, ctrlVal=False)
        ```
        """
        api_name = 'SYNO.SurveillanceStation.DigitalOutput'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CtrlLED',
                     'ctrlVal': json.dumps(ctrlVal).lower()}

        if camId is not None:
            req_param['camId'] = camId

        return self.request_data(api_name, api_path, req_param)

    def trigger_external_event(self,
                               eventId: int = None,
                               # TODO to check
                               eventName: str = None) -> dict[str, object] | str:
        """
        Trigger an external event in Surveillance Station.

        Parameters
        ----------
        eventId : int, optional
            ID of the event to trigger.
        eventName : str, optional
            Name of the event to trigger.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the external event.
        """
        api_name = 'SYNO.SurveillanceStation.ExternalEvent'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Trigger'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_list_io_modules(self,
                            start: int = None,
                            limit: int = None,
                            blFromList: bool = None,
                            # TODO to check
                            ownerDsId: int = None) -> dict[str, object] | str:
        """
        Get a list of I/O modules.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        blFromList : bool, optional
            Whether to get from list.
        ownerDsId : int, optional
            Owner device station ID.

        Returns
        -------
        dict[str, object] or str
            List of I/O modules.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_io_port_list(self,
                         Id: int = None,
                         Port: int = None,
                         IP: str = None,
                         User: str = None,
                         Pass: str = None,
                         Vendor: str = None,
                         # TODO to check
                         Model: str = None) -> dict[str, object] | str:
        """
        Get a list of I/O ports for a module.

        Parameters
        ----------
        Id : int, optional
            Module ID.
        Port : int, optional
            Port number.
        IP : str, optional
            IP address.
        User : str, optional
            Username.
        Pass : str, optional
            Password.
        Vendor : str, optional
            Vendor name.
        Model : str, optional
            Model name.

        Returns
        -------
        dict[str, object] or str
            List of I/O ports.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnumPort'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def get_supported_list_io_modules(self) -> dict[str, object] | str:
        """
        Get a list of supported I/O module vendor models.

        Returns
        -------
        dict[str, object] or str
            List of supported vendor models.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'EnumVendorModel'}

        return self.request_data(api_name, api_path, req_param)

    def save_setting_io_module(self,
                               name: str = None,
                               id: int = None,
                               ownerDsId: int = None,
                               vendor: str = None,
                               model: str = None,
                               ip: str = None,
                               port: int = None,
                               userName: str = None,
                               enabled: bool = None,
                               status: int = None,
                               timeServer: str = None,
                               passWord: str = None,
                               ntpEnable: bool = None,
                               # TODO to check
                               DIOdata: Any = None) -> dict[str, object] | str:
        """
        Save or update the settings for an I/O module in Surveillance Station.

        Parameters
        ----------
        name : str, optional
            Name of the I/O module.
        id : int, optional
            ID of the I/O module.
        ownerDsId : int, optional
            Owner device station ID.
        vendor : str, optional
            Vendor name of the I/O module.
        model : str, optional
            Model name of the I/O module.
        ip : str, optional
            IP address of the I/O module.
        port : int, optional
            Port number for the I/O module.
        userName : str, optional
            Username for authentication.
        enabled : bool, optional
            Whether the I/O module is enabled.
        status : int, optional
            Status code of the I/O module.
        timeServer : str, optional
            Time server address.
        passWord : str, optional
            Password for authentication.
        ntpEnable : bool, optional
            Whether NTP is enabled.
        DIOdata : Any, optional
            Digital I/O data (structure to be checked).

        Returns
        -------
        dict[str, object] or str
            The save result for the I/O module settings.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_io_modules(self,
                          # TODO to check
                          iomlist: str = None) -> dict[str, object] | str:
        """
        Enable specified I/O modules.

        Parameters
        ----------
        iomlist : str, optional
            Comma-separated list of I/O module IDs to enable.

        Returns
        -------
        dict[str, object] or str
            The enable result for the I/O modules.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_io_modules(self,
                           # TODO to check
                           iomlist: str = None) -> dict[str, object] | str:
        """
        Disable specified I/O modules.

        Parameters
        ----------
        iomlist : str, optional
            Comma-separated list of I/O module IDs to disable.

        Returns
        -------
        dict[str, object] or str
            The disable result for the I/O modules.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_io_modules(self,
                          # TODO to check
                          iomlist: str = None) -> dict[str, object] | str:
        """
        Delete specified I/O modules.

        Parameters
        ----------
        iomlist : str, optional
            Comma-separated list of I/O module IDs to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the I/O modules.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def test_connection_to_io_module(self,
                                     id: int = None,
                                     port: str = None,
                                     ip: str = None,
                                     userName: str = None,
                                     passWord: str = None,
                                     # TODO to check
                                     model: str = None) -> dict[str, object] | str:
        """
        Test the connection to a specified I/O module.

        Parameters
        ----------
        id : int, optional
            ID of the I/O module.
        port : str, optional
            Port number for the I/O module.
        ip : str, optional
            IP address of the I/O module.
        userName : str, optional
            Username for authentication.
        passWord : str, optional
            Password for authentication.
        model : str, optional
            Model name of the I/O module.

        Returns
        -------
        dict[str, object] or str
            The connection test result to the I/O module.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'TestConn'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_capability_io_module(self,
                                 vendor: str = None,
                                 # TODO to check
                                 model: str = None) -> dict[str, object] | str:
        """
        Get the capability information for a specified I/O module.

        Parameters
        ----------
        vendor : str, optional
            Vendor name of the I/O module.
        model : str, optional
            Model name of the I/O module.

        Returns
        -------
        dict[str, object] or str
            Capability information.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetCap'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def configure_io_port_setting(self,
                                  id: int = None,
                                  # TODO to check
                                  DIOdata: Any = None) -> dict[str, object] | str:
        """
        Configure the port settings for a specified I/O module.

        Parameters
        ----------
        id : int, optional
            ID of the I/O module.
        DIOdata : Any, optional
            Digital I/O data for port configuration (structure to be checked).

        Returns
        -------
        dict[str, object] or str
            The save result for the I/O port settings.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'PortSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def poll_trigger_state_io_module(self,
                                     Id: int = None,
                                     list: Any = None,
                                     # TODO to check
                                     timeOut: int = None) -> dict[str, object] | str:
        """
        Poll the trigger state of digital input (DI) ports for a specified I/O module.

        Parameters
        ----------
        Id : int, optional
            ID of the I/O module.
        list : Any, optional
            List of DI ports to poll (structure to be checked).
        timeOut : int, optional
            Timeout for polling operation.

        Returns
        -------
        dict[str, object] or str
            Polling result.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'PollingDI'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def poll_do_trigger_module(self,
                               id: int = None,
                               idx: int = None,
                               normal: int = None,
                               trigger: bool = None,
                               # TODO to check
                               timeOut: int = None) -> dict[str, object] | str:
        """
        Poll the trigger state of digital output (DO) ports for a specified I/O module.

        Parameters
        ----------
        id : int, optional
            ID of the I/O module.
        idx : int, optional
            Index of the DO port.
        normal : int, optional
            Normal state value.
        trigger : bool, optional
            Trigger state.
        timeOut : int, optional
            Timeout for polling operation.

        Returns
        -------
        dict[str, object] or str
            Polling result.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'PollingDO'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO to check
    def get_number_of_devices(self) -> dict[str, object] | str:
        """
        Get the number of I/O devices for each device station.

        Returns
        -------
        dict[str, object] or str
            Number of devices.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetDevNumOfDs'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_category_count_io_module(self,
                                     start: int = None,
                                     limit: int = None,
                                     ownerDsId: int = None,
                                     # TODO to check
                                     blFromList: bool = None) -> dict[str, object] | str:
        """
        Get the count of I/O modules by category.

        Parameters
        ----------
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.
        ownerDsId : int, optional
            Owner device station ID.
        blFromList : bool, optional
            Whether to get count from a list (to be checked).

        Returns
        -------
        dict[str, object] or str
            Count by category.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_search_io_module(self) -> dict[str, object] | str:
        """
        Start searching for I/O modules.

        Returns
        -------
        dict[str, object] or str
            The start result for the I/O module search.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Start'}

        return self.request_data(api_name, api_path, req_param)

    def get_search_io_module_info(self,
                                  pid: int = None) -> dict[str, object] | str:
        """
        Get information about the current I/O module search.

        Parameters
        ----------
        pid : int, optional
            Process ID of the search.

        Returns
        -------
        dict[str, object] or str
            Search information.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'InfoGet'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_current_camera_status(self,
                                  # TODO not working
                                  id_list: str = None) -> dict[str, object] | str:
        """
        Get the current status of specified cameras.

        Parameters
        ----------
        id_list : str, optional
            Comma-separated list of camera IDs.

        Returns
        -------
        dict[str, object] or str
            Camera status information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Status'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'OneTime'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_preset_camera_list(self,
                                # TODO not working
                                cameraId: Any = None) -> dict[str, object] | str:
        """
        Enumerate the list of presets for a specified camera.

        Parameters
        ----------
        cameraId : Any, optional
            ID of the camera.

        Returns
        -------
        dict[str, object] or str
            List of camera presets.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_preset_camera_capability(self,
                                     # TODO not working
                                     cameraId: int = None) -> dict[str, object] | str:
        """
        Get the capability information for camera presets.

        Parameters
        ----------
        cameraId : int, optional
            ID of the camera.

        Returns
        -------
        dict[str, object] or str
            Preset capability information.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def record_current_camera_position(self,
                                       cameraId: int = None,
                                       position: int = None,
                                       speed: int = None,
                                       # TODO not working
                                       name: str = None) -> dict[str, object] | str:
        """
        Record the current position of a camera as a preset.

        Parameters
        ----------
        cameraId : int, optional
            ID of the camera.
        position : int, optional
            Preset position index.
        speed : int, optional
            Speed for moving to the preset.
        name : str, optional
            Name for the preset.

        Returns
        -------
        dict[str, object] or str
            The save result for the camera position as a preset.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetPreset'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_list_preset_camera(self,
                                  cameraId: Any = None,
                                  # TODO not working
                                  position: str = None) -> dict[str, object] | str:
        """
        Delete specified presets from a camera.

        Parameters
        ----------
        cameraId : Any, optional
            ID of the camera.
        position : str, optional
            Preset position(s) to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the presets.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DelPreset'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def go_specific_preset_by_given_speed(self,
                                          cameraId: Any = None,
                                          position: int = None,
                                          speed: int = None,
                                          # TODO not working
                                          type: int = None) -> dict[str, object] | str:
        """
        Move a camera to a specific preset position at a given speed.

        Parameters
        ----------
        cameraId : Any, optional
            ID of the camera.
        position : int, optional
            Preset position index.
        speed : int, optional
            Speed for moving to the preset.
        type : int, optional
            Type of preset move (to be checked).

        Returns
        -------
        dict[str, object] or str
            The move result for the camera to the preset.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Execute'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_current_camera_position(self,
                                    cameraId: Any = None,
                                    # TODO not working
                                    bindPosition: int = None) -> dict[str, object] | str:
        """
        Set the current position of a camera as the home position.

        Parameters
        ----------
        cameraId : Any, optional
            ID of the camera.
        bindPosition : int, optional
            Position to bind as home.

        Returns
        -------
        dict[str, object] or str
            The save result for the camera position as home.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Preset'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SetHome'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_patrol_list(self,
                         cam: Any = None) -> dict[str, object] | str:
        """
        Enumerate the list of patrols for a specified camera.

        Parameters
        ----------
        cam : Any, optional
            Camera identifier.

        Returns
        -------
        dict[str, object] or str
            List of patrols.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_patrol_name_list(self,
                              camId: Any = None) -> dict[str, object] | str:
        """
        Enumerate the list of patrol names for a specified camera.

        Parameters
        ----------
        camId : Any, optional
            Camera identifier.

        Returns
        -------
        dict[str, object] or str
            List of patrol names.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnumPartial'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_patrol_detail(self,
                           # TODO not working
                           id: int = None) -> dict[str, object] | str:
        """
        Load the details of a specific patrol.

        Parameters
        ----------
        id : int, optional
            Patrol ID.

        Returns
        -------
        dict[str, object] or str
            Patrol details or error information.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def add_or_modify_patrol(self,
                             camId: Any = None,
                             id: int = None,
                             stayTime: int = None,
                             speed: int = None,
                             name: str = None,
                             # TODO not working
                             presetList: Any = None) -> dict[str, object] | str:
        """
        Add or modify a patrol for a camera.

        Parameters
        ----------
        camId : Any, optional
            Camera identifier.
        id : int, optional
            Patrol ID.
        stayTime : int, optional
            Stay time at each preset.
        speed : int, optional
            Patrol speed.
        name : str, optional
            Name of the patrol.
        presetList : Any, optional
            List of presets for the patrol (structure to be checked).

        Returns
        -------
        dict[str, object] or str
            The saved patrol.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_specific_patrol(self,
                               camId: Any = None,
                               # TODO not working
                               patrolId: str = None) -> dict[str, object] | str:
        """
        Delete a specific patrol from a camera.

        Parameters
        ----------
        camId : Any, optional
            Camera identifier.
        patrolId : str, optional
            Patrol ID to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the patrol.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def run_patrol(self,
                   camId: Any = None,
                   id: int = None) -> dict[str, object] | str:  # TODO not working
        """
        Run a specified patrol on a camera.

        Parameters
        ----------
        camId : Any, optional
            Camera identifier.
        id : int, optional
            Patrol ID.

        Returns
        -------
        dict[str, object] or str
            The run result for the patrol.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Execute'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def stop_patrol(self,
                    camId: Any = None) -> dict[str, object] | str:  # TODO not working
        """
        Stop the currently running patrol on a camera.

        Parameters
        ----------
        camId : Any, optional
            Camera identifier.

        Returns
        -------
        dict[str, object] or str
            The stop result for the patrol.
        """
        api_name = 'SYNO.SurveillanceStation.PTZ.Patrol'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Stop'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_camera_search_process(self) -> dict[str, object] | str:
        """
        Start searching for cameras.

        Returns
        -------
        dict[str, object] or str
            The search process id under ``data['pid']``.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Start'}

        return self.request_data(api_name, api_path, req_param)

    def get_camera_search_info(self,
                               pid: int = None,
                               offset: int = None) -> dict[str, object] | str:
        """
        Get information about the current camera search.

        Parameters
        ----------
        pid : int, optional
            Process ID of the search.
        offset : int, optional
            Offset for pagination.

        Returns
        -------
        dict[str, object] or str
            Search information.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Search'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def toggle_home_mode(self,
                         on: bool = None) -> dict[str, object] | str:
        """
        Toggle the Home Mode in Surveillance Station.

        Parameters
        ----------
        on : bool, optional
            Whether to enable (True) or disable (False) Home Mode.

        Returns
        -------
        dict[str, object] or str
            The toggle result for Home Mode.
        """
        api_name = 'SYNO.SurveillanceStation.HomeMode'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Switch'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_home_mode_settings(self,
                               need_mobiles: bool = None) -> dict[str, object] | str:
        """
        Get the current Home Mode settings.

        Parameters
        ----------
        need_mobiles : bool, optional
            Whether to include mobile device information.

        Returns
        -------
        dict[str, object] or str
            Home Mode settings.
        """
        api_name = 'SYNO.SurveillanceStation.HomeMode'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_transaction_list(self,
                             filterIds: str = None,
                             filterDsIds: str = None,
                             filterEnable: bool = None,
                             filterStatus: int = None,
                             start: int = None,
                             includeDeleted: bool = None,
                             # TODO not working
                             limit: int = None) -> dict[str, object] | str:
        """
        Get a list of device transactions with optional filters.

        Parameters
        ----------
        filterIds : str, optional
            Comma-separated list of transaction IDs to filter.
        filterDsIds : str, optional
            Comma-separated list of device station IDs to filter.
        filterEnable : bool, optional
            Filter by enabled status.
        filterStatus : int, optional
            Filter by status code.
        start : int, optional
            Start index for pagination.
        includeDeleted : bool, optional
            Also return the transactions that were removed.
        limit : int, optional
            Maximum number of results to return.

        Returns
        -------
        dict[str, object] or str
            List of transactions.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Device'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_all_transaction_list(self,
                                 filterIds: str = None,
                                 dsId: int = None,
                                 filterTimeFrom: Any = None,
                                 filterStatus: int = None,
                                 filterLock: bool = None,
                                 filterTimeTo: Any = None,
                                 filterTimeRangeIntersect: bool = None,
                                 filterKeyword: str = None,
                                 start: int = None,
                                 # TODO not working
                                 limit: int = None) -> dict[str, object] | str:
        """
        Get a list of all transactions with optional filters.

        Parameters
        ----------
        filterIds : str, optional
            Comma-separated list of transaction IDs to filter.
        dsId : int, optional
            Device station ID.
        filterTimeFrom : Any, optional
            Start time for filtering.
        filterStatus : int, optional
            Filter by status code.
        filterLock : bool, optional
            Filter by lock status.
        filterTimeTo : Any, optional
            End time for filtering.
        filterTimeRangeIntersect : bool, optional
            Whether to intersect time ranges.
        filterKeyword : str, optional
            Keyword for filtering.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.

        Returns
        -------
        dict[str, object] or str
            List of transactions.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_history_records(self,
                             filterIds: str = None,
                             dsId: int = None,
                             filterStatus: int = None,
                             filterLock: bool = None,
                             filterTimeFrom: Any = None,
                             filterTimeTo: Any = None,
                             filterTimeRangeIntersect: bool = None,
                             filterKeyword: str = None,
                             start: int = None,
                             limit: int = None) -> dict[str, object] | str:
        """
        Lock specified history records.

        Parameters
        ----------
        filterIds : str, optional
            Comma-separated list of record IDs to lock.
        dsId : int, optional
            Device station ID.
        filterStatus : int, optional
            Filter by status code.
        filterLock : bool, optional
            Filter by lock status.
        filterTimeFrom : Any, optional
            Start time for filtering.
        filterTimeTo : Any, optional
            End time for filtering.
        filterTimeRangeIntersect : bool, optional
            Whether to intersect time ranges.
        filterKeyword : str, optional
            Keyword for filtering.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.

        Returns
        -------
        dict[str, object] or str
            The lock result for the history records.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_history_records(self,
                               filterIds: str = None,
                               dsId: int = None,
                               filterStatus: int = None,
                               filterLock: bool = None,
                               filterTimeFrom: Any = None,
                               filterTimeTo: Any = None,
                               filterTimeRangeIntersect: bool = None,
                               filterKeyword: str = None,
                               start: int = None,
                               limit: int = None) -> dict[str, object] | str:
        """
        Unlock specified history records.

        Parameters
        ----------
        filterIds : str, optional
            Comma-separated list of record IDs to unlock.
        dsId : int, optional
            Device station ID.
        filterStatus : int, optional
            Filter by status code.
        filterLock : bool, optional
            Filter by lock status.
        filterTimeFrom : Any, optional
            Start time for filtering.
        filterTimeTo : Any, optional
            End time for filtering.
        filterTimeRangeIntersect : bool, optional
            Whether to intersect time ranges.
        filterKeyword : str, optional
            Keyword for filtering.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.

        Returns
        -------
        dict[str, object] or str
            The unlock result for the history records.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_history_records(self,
                               filterIds: str = None,
                               dsId: int = None,
                               filterStatus: int = None,
                               filterLock: bool = None,
                               filterTimeFrom: Any = None,
                               filterTimeTo: Any = None,
                               filterTimeRangeIntersect: bool = None,
                               filterKeyword: str = None,
                               start: int = None,
                               limit: int = None) -> dict[str, object] | str:
        """
        Delete specified history records.

        Parameters
        ----------
        filterIds : str, optional
            Comma-separated list of record IDs to delete.
        dsId : int, optional
            Device station ID.
        filterStatus : int, optional
            Filter by status code.
        filterLock : bool, optional
            Filter by lock status.
        filterTimeFrom : Any, optional
            Start time for filtering.
        filterTimeTo : Any, optional
            End time for filtering.
        filterTimeRangeIntersect : bool, optional
            Whether to intersect time ranges.
        filterKeyword : str, optional
            Keyword for filtering.
        start : int, optional
            Start index for pagination.
        limit : int, optional
            Maximum number of results to return.

        Returns
        -------
        dict[str, object] or str
            The delete result for the history records.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_session_with_specified_session_id(self,
                                                device_name: str = None,
                                                session_id: str = None,
                                                # TODO not working
                                                timeout: int = None) -> dict[str, object] | str:
        """
        Start a session with a specified session ID.

        Parameters
        ----------
        device_name : str, optional
            Name of the device.
        session_id : str, optional
            Session ID to start.
        timeout : int, optional
            Timeout for the session.

        Returns
        -------
        dict[str, object] or str
            The start result for the session.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Begin'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def complete_session_with_specified_id(self,
                                           device_name: str = None,
                                           # TODO not working
                                           session_id: str = None) -> dict[str, object] | str:
        """
        Complete a session with a specified session ID.

        Parameters
        ----------
        device_name : str, optional
            Name of the device.
        session_id : str, optional
            Session ID to complete.

        Returns
        -------
        dict[str, object] or str
            The complete result for the session.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Complete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def cancel_session_with_specified_session_id(self,
                                                 device_name: str = None,
                                                 # TODO not working
                                                 session_id: str = None) -> dict[str, object] | str:
        """
        Cancel a session with a specified session ID.

        Parameters
        ----------
        device_name : str, optional
            Name of the device.
        session_id : str, optional
            Session ID to cancel.

        Returns
        -------
        dict[str, object] or str
            The cancel result for the session.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Cancel'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def carry_data_into_session_id(self,
                                   device_name: str = None,
                                   session_id: str = None,
                                   # TODO not working
                                   content: str = None) -> dict[str, object] | str:
        """
        Append data to a session with a specified session ID.

        Parameters
        ----------
        device_name : str, optional
            Name of the device.
        session_id : str, optional
            Session ID to append data to.
        content : str, optional
            Data content to append.

        Returns
        -------
        dict[str, object] or str
            The add result for the data to the session.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'AppendData'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def add_edit_active_vault_task(self,
                                   blCustomFolder: bool = None,
                                   blLimitBySize: bool = None,
                                   blRotateFile: bool = None,
                                   blSrcRecNoOverlap: bool = None,
                                   blUseRecDet: bool = None,
                                   camId: Any = None,
                                   camInfo: Any = None,
                                   dayLimit: int = None,
                                   didCode: str = None,
                                   dsSerial: str = None,
                                   execTime: Any = None,
                                   hostname: str = None,
                                   id: int = None,
                                   name: str = None,
                                   passwd: str = None,
                                   port: str = None,
                                   recEndTm: Any = None,
                                   recMode: str = None,
                                   recSchedule: str = None,
                                   recStartTm: Any = None,
                                   schedule: str = None,
                                   storagePath: str = None,
                                   # TODO to check
                                   type: int = None) -> dict[str, object] | str:
        """
        Add or edit an active vault task for archiving.

        Parameters
        ----------
        blCustomFolder : bool, optional
            Whether to use a custom folder for storage.
        blLimitBySize : bool, optional
            Whether to limit the archive by size.
        blRotateFile : bool, optional
            Whether to enable file rotation.
        blSrcRecNoOverlap : bool, optional
            Whether to avoid overlapping source recordings.
        blUseRecDet : bool, optional
            Whether to use recording detection.
        camId : Any, optional
            Camera ID.
        camInfo : Any, optional
            Camera information.
        dayLimit : int, optional
            Day limit for the archive.
        didCode : str, optional
            Device code.
        dsSerial : str, optional
            Device serial number.
        execTime : Any, optional
            Execution time.
        hostname : str, optional
            Hostname of the source server.
        id : int, optional
            Task ID (for editing).
        name : str, optional
            Name of the task.
        passwd : str, optional
            Password for authentication.
        port : str, optional
            Port number.
        recEndTm : Any, optional
            Recording end time.
        recMode : str, optional
            Recording mode.
        recSchedule : str, optional
            Recording schedule.
        recStartTm : Any, optional
            Recording start time.
        schedule : str, optional
            Task schedule.
        storagePath : str, optional
            Path for storage.
        type : int, optional
            Type of the task.

        Returns
        -------
        dict of str to object or str
            The saved Active Vault task.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def login_source_server_get_info(self,
                                     port: str = None,
                                     hostname: str = None,
                                     protocol: bool = None,
                                     username: str = None,
                                     passwd: str = None,
                                     archId: int = None,
                                     didCode: str = None,
                                     # TODO not working
                                     srcDsId: int = None) -> dict[str, object] | str:
        """
        Log in to the source server and retrieve information.

        Parameters
        ----------
        port : str, optional
            Port number of the source server.
        hostname : str, optional
            Hostname of the source server.
        protocol : bool, optional
            Protocol to use (e.g., HTTPS).
        username : str, optional
            Username for authentication.
        passwd : str, optional
            Password for authentication.
        archId : int, optional
            Archive ID.
        didCode : str, optional
            Device code.
        srcDsId : int, optional
            Source device ID (not working).

        Returns
        -------
        dict of str to object or str
            The source server information after the login.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'LoginSourceDS'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_archive_vault_task(self,
                                  id: int = None,
                                  keepRec: bool = None) -> dict[str, object] | str:
        """
        Delete an archive vault task.

        Parameters
        ----------
        id : int, optional
            Task ID to delete.
        keepRec : bool, optional
            Whether to keep the recordings.

        Returns
        -------
        dict of str to object or str
            The delete result for the archive vault task.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_exist_archive_vault(self) -> dict[str, object] | str:
        """
        List all existing archive vault tasks.

        Returns
        -------
        dict of str to object or str
            The archive vault tasks under ``data['task']`` with their
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_archive_vault_task(self,
                                  # TODO not working
                                  id: int = None) -> dict[str, object] | str:
        """
        Enable an archive vault task.

        Parameters
        ----------
        id : int, optional
            Task ID to enable.

        Returns
        -------
        dict of str to object or str
            The enable result for the archive vault task.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_archive_vault_task(self,
                                   id: int = None) -> dict[str, object] | str:
        """
        Disable an archive vault task.

        Parameters
        ----------
        id : int, optional
            Task ID to disable.

        Returns
        -------
        dict of str to object or str
            The disable result for the archive vault task.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DisableTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_archive_vault_batchedit_task(self,
                                             taskIds: str = None,
                                             # TODO not working
                                             attrs: Any = None) -> dict[str, object] | str:
        """
        Batch edit (disable) archive vault tasks.

        Parameters
        ----------
        taskIds : str, optional
            Comma-separated list of task IDs.
        attrs : Any, optional
            Additional attributes for batch edit (not working).

        Returns
        -------
        dict of str to object or str
            The disable result for the selected archive vault tasks.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'BatchEditTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_batch_edit_progress(self,
                                # TODO not working
                                pid: int = None) -> dict[str, object] | str:
        """
        Get the progress of a batch edit operation.

        Parameters
        ----------
        pid : int, optional
            Process ID of the batch edit operation (not working).

        Returns
        -------
        dict of str to object or str
            The batch edit progress.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'BatchEditProgress'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_batchedit_proress_info(self,
                                   # TODO not working
                                   pid: int = None) -> dict[str, object] | str:
        """
        Get detailed information about batch edit progress.

        Parameters
        ----------
        pid : int, optional
            Process ID of the batch edit operation (not working).

        Returns
        -------
        dict of str to object or str
            Detailed batch edit progress.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetBatchEditProgress'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def clean_batchedit_progress_data(self,
                                      pid: int = None) -> dict[str, object] | str:
        """
        Clean up batch edit progress data.

        Parameters
        ----------
        pid : int, optional
            Process ID of the batch edit operation.

        Returns
        -------
        dict of str to object or str
            The clear result for the batch edit progress data.
        """
        api_name = 'SYNO.SurveillanceStation.Archiving.Pull'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'BatchEditProgressDone'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_youtube_live_broadcast_setting(self) -> dict[str, object] | str:
        """
        Get the current YouTube Live broadcast settings.

        Returns
        -------
        dict of str to object or str
            The YouTube Live settings under ``data`` (``cam_id``, ``connect``,
            ``live_on``, ``rtmp_path``, ``stream_profile``).
        """
        api_name = 'SYNO.SurveillanceStation.YoutubeLive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Load'}

        return self.request_data(api_name, api_path, req_param)

    def set_youtube_live_broadcast_info(self,
                                        rtmp_path: str = None,
                                        key: str = None,
                                        cam_id: int = None,
                                        stream_profile: int = None,
                                        live_on: bool = None) -> dict[str, object] | str:
        """
        Set YouTube Live broadcast information.

        Parameters
        ----------
        rtmp_path : str, optional
            RTMP path for the broadcast.
        key : str, optional
            Stream key.
        cam_id : int, optional
            Camera ID.
        stream_profile : int, optional
            Stream profile.
        live_on : bool, optional
            Whether to enable live broadcast.

        Returns
        -------
        dict of str to object or str
            ``success`` true when the YouTube Live broadcast information is
            saved.
        """
        api_name = 'SYNO.SurveillanceStation.YoutubeLive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def close_youtube_live_broadcast(self) -> dict[str, object] | str:
        """
        Close the current YouTube Live broadcast.

        Returns
        -------
        dict of str to object or str
            ``success`` true when the YouTube Live broadcast is closed.
        """
        api_name = 'SYNO.SurveillanceStation.YoutubeLive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CloseLive'}

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_deep_video_analytic(self) -> dict[str, object] | str:
        """
        Get the list of deep video analytic tasks.

        Returns
        -------
        dict of str to object or str
            The Deep Video Analytics tasks under ``data['task']`` with their
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListTask'}

        return self.request_data(api_name, api_path, req_param)

    def create_edit_DVA_task(self,
                             analyze_type: int = None,
                             actFromHost: bool = None,
                             name: str = None,
                             camera_id: int = None,
                             enable: bool = None,
                             enable_recording: bool = None,
                             pre_rec_time: int = None,
                             post_rec_time: int = None,
                             event_integration: int = None,
                             region_type: int = None,
                             det_region_cnt: int = None,
                             det_region: int = None,
                             people_mode: int = None,
                             reset_cnt_frequency: int = None,
                             reset_weekday: int = None,
                             reset_date: int = None,
                             reset_time_minute: int = None,
                             reset_time_hour: int = None,
                             fence_dir_flag: int = None,
                             people_display_pos: int = None,
                             stream_profile: int = None,
                             people_enable_stay_max: bool = None,
                             intrusion_detect_target: int = None,
                             min_obj_size: Any = None,
                             min_obj_size_option: int = None,
                             enable_min_duration: int = None,
                             people_display_info: int = None,
                             people_enter: int = None,
                             people_stay_max: int = None,
                             people_region: str = None,
                             people_hint_pos: str = None,
                             # TODO not working
                             blEditMode: bool = None) -> dict[str, object] | str:
        """
        Create or edit a Deep Video Analytics (DVA) task.

        Parameters
        ----------
        analyze_type : int, optional
            Type of analysis to perform.
        actFromHost : bool, optional
            Whether the action is triggered from the host.
        name : str, optional
            Name of the DVA task.
        camera_id : int, optional
            ID of the camera associated with the task.
        enable : bool, optional
            Whether to enable the task.
        enable_recording : bool, optional
            Whether to enable recording for the task.
        pre_rec_time : int, optional
            Pre-recording time in seconds.
        post_rec_time : int, optional
            Post-recording time in seconds.
        event_integration : int, optional
            Event integration setting.
        region_type : int, optional
            Type of detection region.
        det_region_cnt : int, optional
            Number of detection regions.
        det_region : int, optional
            Detection region configuration.
        people_mode : int, optional
            People counting mode.
        reset_cnt_frequency : int, optional
            Frequency for resetting the counter.
        reset_weekday : int, optional
            Weekday for counter reset.
        reset_date : int, optional
            Date for counter reset.
        reset_time_minute : int, optional
            Minute for counter reset.
        reset_time_hour : int, optional
            Hour for counter reset.
        fence_dir_flag : int, optional
            Fence direction flag.
        people_display_pos : int, optional
            Display position for people counting.
        stream_profile : int, optional
            Stream profile to use.
        people_enable_stay_max : bool, optional
            Whether to enable maximum stay for people.
        intrusion_detect_target : int, optional
            Target for intrusion detection.
        min_obj_size : Any, optional
            Minimum object size for detection.
        min_obj_size_option : int, optional
            Option for minimum object size.
        enable_min_duration : int, optional
            Enable minimum duration for detection.
        people_display_info : int, optional
            Display information for people counting.
        people_enter : int, optional
            Number of people entering.
        people_stay_max : int, optional
            Maximum number of people staying.
        people_region : str, optional
            Region for people counting.
        people_hint_pos : str, optional
            Hint position for people counting.
        blEditMode : bool, optional
            Edit mode flag (not working).

        Returns
        -------
        dict of str to object or str
            The saved Deep Video Analytics task.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_dva_task(self,
                        ids: str = None) -> dict[str, object] | str:  # TODO not working
        """
        Delete a Deep Video Analytics (DVA) task.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of DVA task IDs to delete.

        Returns
        -------
        dict of str to object or str
            The delete result for the Deep Video Analytics task.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_dva_task(self,
                        ids: str = None) -> dict[str, object] | str:  # TODO not working
        """
        Enable one or more Deep Video Analytics (DVA) tasks.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of DVA task IDs to enable.

        Returns
        -------
        dict of str to object or str
            The enable result for the Deep Video Analytics tasks.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnableTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_dva_task(self,
                         # TODO not working
                         ids: str = None) -> dict[str, object] | str:
        """
        Disable one or more Deep Video Analytics (DVA) tasks.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of DVA task IDs to disable.

        Returns
        -------
        dict of str to object or str
            The disable result for the Deep Video Analytics tasks.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DisableTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def reset_counter_people_counting_task(self,
                                           # TODO not working
                                           taskId: str = None) -> dict[str, object] | str:
        """
        Reset the people counting counter for a specific DVA task.

        Parameters
        ----------
        taskId : str, optional
            ID of the people counting task to reset.

        Returns
        -------
        dict of str to object or str
            The reset result for the people counting counter.
        """
        api_name = 'SYNO.SurveillanceStation.IVA'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ResetPplCntCounter'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_people_enter_leave_count(self,
                                     ids: str = None,
                                     timeStart: str = None,
                                     timeEnd: str = None,
                                     timezone: int = None,
                                     ) -> dict[str, object] | str:  # TODO not working
        """
        Get the count of people entering and leaving for specified DVA tasks.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of DVA task IDs.
        timeStart : str, optional
            Start time for the count (ISO format or timestamp).
        timeEnd : str, optional
            End time for the count (ISO format or timestamp).
        timezone : int, optional
            Timezone offset.

        Returns
        -------
        dict of str to object or str
            The people counts under ``data['report']``, each with ``id``,
            ``time``, ``count0`` and ``count1``.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Report'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetCount'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_people_count_of_day(self,
                                ids: str = None,
                                interval: int = None,
                                intervalUnit: int = None,
                                timezone: int = None,
                                timestamp: int = None,
                                # TODO not working
                                blOccupancy: int = None) -> dict[str, object] | str:
        """
        Get the people count report for a specific day.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of DVA task IDs.
        interval : int, optional
            Interval for the report.
        intervalUnit : int, optional
            Unit for the interval.
        timezone : int, optional
            Timezone offset.
        timestamp : int, optional
            Timestamp for the report.
        blOccupancy : int, optional
            Occupancy flag (not working).

        Returns
        -------
        dict of str to object or str
            The daily people counts under ``data['report']``, each with ``id``,
            ``time``, ``count0`` and ``count1``.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Report'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetReport'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_people_counting_task(self,
                                  taskList: str = None,
                                  # TODO not working
                                  limit: int = None) -> dict[str, object] | str:
        """
        List people counting tasks.

        Parameters
        ----------
        taskList : str, optional
            Comma-separated list of task IDs to list.
        limit : int, optional
            Limit the number of tasks returned (not working).

        Returns
        -------
        dict of str to object or str
            The people counting events under ``data['events']`` with their
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_recording_file_of_detection(self,
                                           slaveDsParam: str = None,
                                           # TODO not working
                                           deleteMethod: int = None) -> dict[str, object] | str:
        """
        Delete recording files associated with detection events.

        Parameters
        ----------
        slaveDsParam : str, optional
            Parameters for the slave device.
        deleteMethod : int, optional
            Method for deletion (not working).

        Returns
        -------
        dict of str to object or str
            The delete result for the detection recording files.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_info_of_task_and_frame(self,
                                   eventId: int = None,
                                   taskId: int = None,
                                   # TODO not working
                                   blAlertEvt: bool = None) -> dict[str, object] | str:
        """
        Get analytic result information for a specific task and frame.

        Parameters
        ----------
        eventId : int, optional
            Event ID to query.
        taskId : int, optional
            Task ID to query.
        blAlertEvt : bool, optional
            Alert event flag (not working).

        Returns
        -------
        dict of str to object or str
            The analytic result for the task and frame.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetAnalyticResult'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_recording_file_of_detection(self,
                                         dsId: int = None,
                                         # TODO not working
                                         idList: int = None) -> dict[str, object] | str:
        """
        Lock recording files associated with detection events.

        Parameters
        ----------
        dsId : int, optional
            Device server ID.
        idList : int, optional
            List of recording file IDs to lock (not working).

        Returns
        -------
        dict of str to object or str
            The lock result for the detection recording files.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_recording_file_of_detection(self,
                                           dsId: int = None,
                                           # TODO not working
                                           idList: str = None) -> dict[str, object] | str:
        """
        Unlock recording files associated with detection events.

        Parameters
        ----------
        dsId : int, optional
            Device server ID.
        idList : str, optional
            List of recording file IDs to unlock (not working).

        Returns
        -------
        dict of str to object or str
            The unlock result for the detection recording files.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # TODO not working
    def get_info_people_counting_task(self) -> dict[str, object] | str:
        """
        Get information about people counting tasks.

        Returns
        -------
        dict of str to object or str
            The people counting groups under ``data['groups']`` with their
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def create_people_counting_task(self,
                                    enable: bool = None,
                                    task_ids: str = None,
                                    owner_ds_id: int = None,
                                    name: str = None,
                                    people_display_info: str = None,
                                    people_enable_stay_max: int = None,
                                    reset_cnt_frequency: int = None,
                                    resert_date: int = None,
                                    resert_weekday: int = None,
                                    resert_tome_hour: int = None,
                                    # TODO not working
                                    resert_tome_minute: int = None) -> dict[str, object] | str:
        """
        Create a new people counting task.

        Parameters
        ----------
        enable : bool, optional
            Whether to enable the task.
        task_ids : str, optional
            Comma-separated list of task IDs.
        owner_ds_id : int, optional
            Owner device server ID.
        name : str, optional
            Name of the task.
        people_display_info : str, optional
            Display information for people counting.
        people_enable_stay_max : int, optional
            Enable maximum stay for people.
        reset_cnt_frequency : int, optional
            Frequency for resetting the counter.
        resert_date : int, optional
            Date for counter reset.
        resert_weekday : int, optional
            Weekday for counter reset.
        resert_tome_hour : int, optional
            Hour for counter reset.
        resert_tome_minute : int, optional
            Minute for counter reset (not working).

        Returns
        -------
        dict of str to object or str
            The new people counting task.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Create'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def modify_setting_of_people_counting_task(self,
                                               enable: bool = None,
                                               id: int = None,
                                               task_ids: str = None,
                                               name: str = None,
                                               people_display_info: int = None,
                                               people_enable_max: int = None,
                                               reset_cnt_frequency: int = None,
                                               resert_date: int = None,
                                               resert_weekday: int = None,
                                               resert_tome_hour: int = None,
                                               # TODO not working
                                               resert_tome_minute: int = None) -> dict[str, object] | str:
        """
        Modify the settings of an existing people counting task.

        Parameters
        ----------
        enable : bool, optional
            Whether to enable the task.
        id : int, optional
            ID of the task to modify.
        task_ids : str, optional
            Comma-separated list of task IDs.
        name : str, optional
            Name of the task.
        people_display_info : int, optional
            Display information for people counting.
        people_enable_max : int, optional
            Enable maximum stay for people.
        reset_cnt_frequency : int, optional
            Frequency for resetting the counter.
        resert_date : int, optional
            Date for counter reset.
        resert_weekday : int, optional
            Weekday for counter reset.
        resert_tome_hour : int, optional
            Hour for counter reset.
        resert_tome_minute : int, optional
            Minute for counter reset (not working).

        Returns
        -------
        dict of str to object or str
            The save result for the people counting task settings.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Edit'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_task_group(self,
                          # TODO not working
                          ids: str = None) -> dict[str, object] | str:
        """
        Delete a people counting task group.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task group IDs to delete.

        Returns
        -------
        dict of str to object or str
            The delete result for the people counting task group.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_count_people_task_in_groups(self,
                                          # TODO not working
                                          ids: str = None) -> dict[str, object] | str:
        """
        Enable people counting tasks in specified groups.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task group IDs to enable.

        Returns
        -------
        dict of str to object or str
            The enable result for the people counting tasks in the groups.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Enable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def stop_count_people_task_in_groups(self,
                                         # TODO not working
                                         ids: str = None) -> dict[str, object] | str:
        """
        Disable people counting tasks in specified groups.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task group IDs to disable.

        Returns
        -------
        dict of str to object or str
            The disable result for the people counting tasks in the groups.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_number_counting_task_group(self,
                                       # TODO not working
                                       id: int = None) -> dict[str, object] | str:
        """
        Get the people count for a specific task group.

        Parameters
        ----------
        id : int, optional
            ID of the task group.

        Returns
        -------
        dict of str to object or str
            The people count for the task group.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetPeopleCount'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_recording_file_result(self,
                                   # TODO not working
                                   id: int = None) -> dict[str, object] | str:
        """
        Reset the people count for a specific IVA task group.

        Parameters
        ----------
        id : int, optional
            ID of the IVA task group.

        Returns
        -------
        dict of str to object or str
            The reset result for the people count for the IVA task group.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.TaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ResetPeopleCount'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_face_list_task(self,
                           ids: str = None,
                           ownerDsId: int = None,
                           blOnlyEnableDs: bool = None,
                           ) -> dict[str, object] | str:
        """
        Retrieve the list of face detection tasks.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task IDs to filter.
        ownerDsId : int, optional
            ID of the owner DiskStation.
        blOnlyEnableDs : bool, optional
            Whether to include only enabled DiskStations.

        Returns
        -------
        dict of str to object or str
            The face detection tasks under ``data['task']`` with their
            ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def create_or_edit_task(self,
                            id: int = None,
                            id_on_rec_server: int = None,
                            camera_id: int = None,
                            camera_id_on_rec: int = None,
                            owner_ds_id: int = None,
                            enable: bool = None,
                            blEditMode: bool = None,
                            stream_profile: int = None,
                            name: str = None,
                            similarity: float = None,
                            allowed_color: int = None,
                            allowed_list: Any = None,
                            blocked_color: int = None,
                            blocked_list: Any = None,
                            vip_color: int = None,
                            vip_list: Any = None,
                            recognized_color: int = None,
                            unrecognized_color: int = None,
                            deleted: bool = None,
                            det_region: str = None,
                            det_region_cnt: int = None,
                            region_type: int = None,
                            display_info: int = None,
                            display_type: int = None,
                            frame_display_info: int = None,
                            enable_min_ogj_size: bool = None,
                            min_ogj_size: float = None,
                            post_rec_time: int = None,
                            pre_rec_time: int = None,
                            schedule: str = None,
                            scheduleOn: bool = None,
                            # TODO not working
                            ignore_bad_quality: bool = None) -> dict[str, object] | str:
        """
        Create or edit a face detection task.

        Parameters
        ----------
        id : int, optional
            Task ID.
        id_on_rec_server : int, optional
            Task ID on the recording server.
        camera_id : int, optional
            Camera ID.
        camera_id_on_rec : int, optional
            Camera ID on the recording server.
        owner_ds_id : int, optional
            Owner DiskStation ID.
        enable : bool, optional
            Whether to enable the task.
        blEditMode : bool, optional
            Edit mode flag.
        stream_profile : int, optional
            Stream profile index.
        name : str, optional
            Name of the task.
        similarity : float, optional
            Similarity threshold for face recognition.
        allowed_color : int, optional
            Color code for allowed faces.
        allowed_list : Any, optional
            List of allowed faces.
        blocked_color : int, optional
            Color code for blocked faces.
        blocked_list : Any, optional
            List of blocked faces.
        vip_color : int, optional
            Color code for VIP faces.
        vip_list : Any, optional
            List of VIP faces.
        recognized_color : int, optional
            Color code for recognized faces.
        unrecognized_color : int, optional
            Color code for unrecognized faces.
        deleted : bool, optional
            Whether the task is deleted.
        det_region : str, optional
            Detection region.
        det_region_cnt : int, optional
            Number of detection regions.
        region_type : int, optional
            Type of region.
        display_info : int, optional
            Display information.
        display_type : int, optional
            Display type.
        frame_display_info : int, optional
            Frame display information.
        enable_min_ogj_size : bool, optional
            Enable minimum object size.
        min_ogj_size : float, optional
            Minimum object size.
        post_rec_time : int, optional
            Post-recording time in seconds.
        pre_rec_time : int, optional
            Pre-recording time in seconds.
        schedule : str, optional
            Task schedule.
        scheduleOn : bool, optional
            Whether the schedule is enabled.
        ignore_bad_quality : bool, optional
            Ignore bad quality flag (not working).

        Returns
        -------
        dict of str to object or str
            The saved face detection task.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'SaveTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_face_task(self,
                         ids: str = None,
                         # TODO not working
                         keepRecording: bool = None) -> dict[str, object] | str:
        """
        Delete one or more face detection tasks.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task IDs to delete.
        keepRecording : bool, optional
            Whether to keep the associated recordings (not working).

        Returns
        -------
        dict of str to object or str
            The delete result for the face detection tasks.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enable_task_to_start_detection_recording(self,
                                                 # TODO not working
                                                 ids: str = None) -> dict[str, object] | str:
        """
        Enable face detection tasks to start detection and recording.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task IDs to enable.

        Returns
        -------
        dict of str to object or str
            The start result for face task detection and recording.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EnableTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_task_to_stop_detection_recording(self,
                                                 # TODO not working
                                                 ids: str = None) -> dict[str, object] | str:
        """
        Disable face detection tasks to stop detection and recording.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of task IDs to disable.

        Returns
        -------
        dict of str to object or str
            The stop result for face task detection and recording.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DisableTask'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_task_with_privilege_to_watch(self,
                                          # TODO not working
                                          ids: int = None) -> dict[str, object] | str:
        """
        List face detection tasks with privilege to watch.

        Parameters
        ----------
        ids : int, optional
            Task group ID to filter.

        Returns
        -------
        dict of str to object or str
            The face detection tasks with watch privilege.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ListPlayableTsk'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def create_face_group(self,
                          name: str = None,
                          description: str = None,
                          # TODO not working
                          update_registered_face: Any = None) -> dict[str, object] | str:
        """
        Create a new face group.

        Parameters
        ----------
        name : str, optional
            Name of the face group.
        description : str, optional
            Description of the face group.
        update_registered_face : Any, optional
            Registered face update information (not working).

        Returns
        -------
        dict of str to object or str
            The new face group.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CreateFaceGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_face_grooup(self,
                            # TODO not working
                            ids: Any = None) -> dict[str, object] | str:
        """
        Delete (disable) one or more face groups.

        Parameters
        ----------
        ids : Any, optional
            IDs of the face groups to delete (not working).

        Returns
        -------
        dict of str to object or str
            The delete result for the face groups.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'DeleteFaceGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def edit_face_group(self,
                        name: str = None,
                        description: str = None,
                        update_registered_face: Any = None,
                        id: int = None) -> dict[str, object] | str:  # TODO not working
        """
        Edit an existing face group.

        Parameters
        ----------
        name : str, optional
            Name of the face group.
        description : str, optional
            Description of the face group.
        update_registered_face : Any, optional
            Registered face update information.
        id : int, optional
            ID of the face group to edit.

        Returns
        -------
        dict of str to object or str
            The edit result for the face group.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'EditFaceGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_face_group_list(self,
                            id_only: bool = None,
                            # TODO not working
                            filter: Any = None) -> dict[str, object] | str:
        """
        Retrieve the list of face groups.

        Parameters
        ----------
        id_only : bool, optional
            Whether to return only IDs.
        filter : Any, optional
            Filter criteria (not working).

        Returns
        -------
        dict of str to object or str
            The face groups.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'ListFaceGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_face_groups(self,
                          # TODO not working
                          filter: Any = None) -> dict[str, object] | str:
        """
        Count the number of face groups.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria (not working).

        Returns
        -------
        dict of str to object or str
            The number of face groups.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'CountFaceGroup'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def detect_faces_image(self,
                           image_data: str = None,
                           # TODO not working
                           image_size: int = None) -> dict[str, object] | str:
        """
        Detect faces in an image.

        Parameters
        ----------
        image_data : str, optional
            Base64-encoded image data.
        image_size : int, optional
            Size of the image (not working).

        Returns
        -------
        dict of str to object or str
            The faces found in the image.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'DetectImageFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def create_registered_face(self,
                               account: str = None,
                               name: str = None,
                               description: str = None,
                               image_data: str = None,
                               image_size: int = None,
                               face: Any = None,
                               update_face_group: Any = None,
                               captured_face_id: int = None,
                               update_unrecognized_captured_face: bool = None,
                               # TODO not working
                               append_image_data: bool = None) -> dict[str, object] | str:
        """
        Create a new registered face.

        Parameters
        ----------
        account : str, optional
            Account associated with the face.
        name : str, optional
            Name of the person.
        description : str, optional
            Description of the face.
        image_data : str, optional
            Base64-encoded image data.
        image_size : int, optional
            Size of the image.
        face : Any, optional
            Face data.
        update_face_group : Any, optional
            Face group update information.
        captured_face_id : int, optional
            ID of the captured face.
        update_unrecognized_captured_face : bool, optional
            Whether to update unrecognized captured face.
        append_image_data : bool, optional
            Append image data flag (not working).

        Returns
        -------
        dict of str to object or str
            The new registered face.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CreateRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_registered_face(self,
                               # TODO not working
                               ids: Any = None) -> dict[str, object] | str:
        """
        Delete one or more registered faces.

        Parameters
        ----------
        ids : Any, optional
            IDs of the registered faces to delete (not working).

        Returns
        -------
        dict of str to object or str
            The delete result for the registered faces.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'DeleteRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def edit_registered_face(self,
                             id: int = None,
                             account: str = None,
                             name: str = None,
                             description: str = None,
                             image_data: str = None,
                             image_size: int = None,
                             face: Any = None,
                             update_face_group: Any = None,
                             captured_face_id: int = None,
                             update_unrecognized_captured_face: bool = None,
                             append_image_data: bool = None,
                             ) -> dict[str, object] | str:  # TODO not working
        """
        Edit an existing registered face.

        Parameters
        ----------
        id : int, optional
            ID of the registered face.
        account : str, optional
            Account associated with the face.
        name : str, optional
            Name of the person.
        description : str, optional
            Description of the face.
        image_data : str, optional
            Base64-encoded image data.
        image_size : int, optional
            Size of the image.
        face : Any, optional
            Face data.
        update_face_group : Any, optional
            Face group update information.
        captured_face_id : int, optional
            ID of the captured face.
        update_unrecognized_captured_face : bool, optional
            Whether to update unrecognized captured face.
        append_image_data : bool, optional
            Append image data flag.

        Returns
        -------
        dict of str to object or str
            The edit result for the registered face.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'EditRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_registered_face(self,
                             id_only: bool = None,
                             filter: Any = None,
                             append_image_data: bool = None,
                             ) -> dict[str, object] | str:  # TODO not working
        """
        List registered faces.

        Parameters
        ----------
        id_only : bool, optional
            Whether to return only IDs.
        filter : Any, optional
            Filter criteria.
        append_image_data : bool, optional
            Whether to append image data (not working).

        Returns
        -------
        dict of str to object or str
            The registered faces.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'ListRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_registered_face(self,
                              # TODO not working
                              filter: Any = None) -> dict[str, object] | str:
        """
        Count the number of registered faces.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria (not working).

        Returns
        -------
        dict of str to object or str
            The number of registered faces.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'CountRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def search_registered_face(self,
                               keywords: str = None,
                               # TODO not working
                               append_image_data: bool = None) -> dict[str, object] | str:
        """
        Search for registered faces by keywords.

        Parameters
        ----------
        keywords : str, optional
            Search keywords.
        append_image_data : bool, optional
            Whether to append image data (not working).

        Returns
        -------
        dict of str to object or str
            The registered faces matching the search.
        """
        api_name = 'SYNO.SurveillanceStation.Face'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'SearchRegisteredFace'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_face_result_list(self,
                             filter: Any = None,
                             blIncludeSnapshot: bool = None,
                             blIncludeRegisteredFace: bool = None,
                             limit: int = None,
                             # TODO not working
                             slaveDsParam: int = None) -> dict[str, object] | str:
        """
        Retrieve a list of face recognition results.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria for the face results.
        blIncludeSnapshot : bool, optional
            Whether to include snapshot images in the results.
        blIncludeRegisteredFace : bool, optional
            Whether to include registered face information.
        limit : int, optional
            Maximum number of results to return.
        slaveDsParam : int, optional
            Additional parameter for slave DiskStation (not working).

        Returns
        -------
        dict of str to object or str
            The face recognition results.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_face_result(self,
                           filter: Any = None,
                           # TODO not working
                           slaveDsParam: Any = None) -> dict[str, object] | str:
        """
        Delete face recognition results.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria for selecting face results to delete.
        slaveDsParam : Any, optional
            Additional parameter for slave DiskStation (not working).

        Returns
        -------
        dict of str to object or str
            The delete result for the face recognition results.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def lock_face_result(self,
                         filter: Any = None,
                         # TODO not working
                         slaveDsParam: Any = None) -> dict[str, object] | str:
        """
        Lock face recognition results to prevent modification or deletion.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria for selecting face results to lock.
        slaveDsParam : Any, optional
            Additional parameter for slave DiskStation (not working).

        Returns
        -------
        dict of str to object or str
            The lock result for the face recognition results.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Lock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def unlock_face_result(self,
                           filter: Any = None,
                           # TODO not working
                           slaveDsParam: Any = None) -> dict[str, object] | str:
        """
        Unlock face recognition results to allow modification or deletion.

        Parameters
        ----------
        filter : Any, optional
            Filter criteria for selecting face results to unlock.
        slaveDsParam : Any, optional
            Additional parameter for slave DiskStation (not working).

        Returns
        -------
        dict of str to object or str
            The unlock result for the face recognition results.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Unlock'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_recording_file_of_face_info(self,
                                        # TODO not working
                                        capturedFaceId: int = None) -> dict[str, object] | str:
        """
        Retrieve the recording file associated with a specific captured face.

        Parameters
        ----------
        capturedFaceId : int, optional
            ID of the captured face (not working).

        Returns
        -------
        dict of str to object or str
            The recording file information for the captured face.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'GetEventInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_recognition_face_information(self,
                                         taskId: int = None,
                                         eventId: int = None,
                                         startTime: int = None,
                                         endTime: int = None,
                                         # TODO not working
                                         blIncludeRegisteredFace: int = None) -> dict[str, object] | str:
        """
        Retrieve analytic results for face recognition events.

        Parameters
        ----------
        taskId : int, optional
            ID of the face recognition task.
        eventId : int, optional
            ID of the event.
        startTime : int, optional
            Start time for the query (timestamp).
        endTime : int, optional
            End time for the query (timestamp).
        blIncludeRegisteredFace : int, optional
            Whether to include registered face information (not working).

        Returns
        -------
        dict of str to object or str
            The face recognition analytic results.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'GetAnalyticResult'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def correct_face_result(self,
                            id: int = None,
                            # TODO not working
                            registered_face_id: int = None) -> dict[str, object] | str:
        """
        Correct the result of a face recognition event by associating it with a registered face.

        Parameters
        ----------
        id : int, optional
            ID of the face recognition result to correct.
        registered_face_id : int, optional
            ID of the registered face to associate (not working).

        Returns
        -------
        dict of str to object or str
            The correct result for the face recognition result.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'Correct'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def mark_face_result_as_stranger(self,
                                     # TODO not working
                                     ids: str = None) -> dict[str, object] | str:
        """
        Mark one or more face recognition results as strangers.

        Parameters
        ----------
        ids : str, optional
            Comma-separated list of face result IDs to mark as strangers (not working).

        Returns
        -------
        dict of str to object or str
            The mark result for the face recognition results as strangers.
        """
        api_name = 'SYNO.SurveillanceStation.Face.Result'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'MarkAsStranger'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def add_new_bookmark(self,
                         ids: Any = None,
                         cameraIds: Any = None,
                         archId: int = None,
                         name: str = None,
                         timestamp: Any = None,
                         endtime: Any = None,
                         comment: str = None) -> dict[str, object] | str:
        """
        Save a bookmark on a recording.

        The panel wraps the name and the comment in quotes when it saves them,
        and the same is done here, so they arrive as the panel sends them.

        Parameters
        ----------
        ids : Any, optional
            The bookmark being edited, when editing an existing one.
        cameraIds : Any, optional
            The camera, or cameras, the bookmark belongs to.
        archId : int, optional
            Archive to write to; 0 for the local one.
        name : str, optional
            Name of the bookmark, written plain.
        timestamp : Any, optional
            Where the bookmark starts, as a Unix timestamp.
        endtime : Any, optional
            Where it ends, when the bookmark covers a range.
        comment : str, optional
            Comment shown with the bookmark, written plain.

        Returns
        -------
        dict[str, object] or str
            The response. Read the bookmark back with :meth:`list_bookmarks`.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Bookmark'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SaveBookmark'}

        ids = self._json_param(ids)
        cameraIds = self._json_param(cameraIds)
        if name is not None:
            name = json.dumps(name)
        if comment is not None:
            comment = json.dumps(comment)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_bookmark(self,
                        # TODO not working
                        bookmarkIds: Any = None) -> dict[str, object] | str:
        """
        Delete one or more bookmarks from recordings.

        Parameters
        ----------
        bookmarkIds : Any, optional
            IDs of the bookmarks to delete (not working).

        Returns
        -------
        dict of str to object or str
            ``success`` true when the bookmarks are deleted.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Bookmark'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'DeleteBookmark'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_bookmark_detail(self,
                             offset: int = None,
                             limit: int = None,
                             cameraIds: str = None,
                             fromTime: int = None,
                             # TODO not working
                             toTime: int = None) -> dict[str, object] | str:
        """
        List details of bookmarks for recordings.

        Parameters
        ----------
        offset : int, optional
            Offset for pagination.
        limit : int, optional
            Maximum number of bookmarks to return.
        cameraIds : str, optional
            Comma-separated list of camera IDs to filter.
        fromTime : int, optional
            Start time for filtering bookmarks (timestamp).
        toTime : int, optional
            End time for filtering bookmarks (not working).

        Returns
        -------
        dict of str to object or str
            The bookmark entries under ``data['data']`` with their total count
            in ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Bookmark'
        info = self.gen_list[api_name]
        api_path = info['path']
        version = min(2, int(info['maxVersion']))
        req_param = {'version': version, 'method': 'ListBookmark'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------
    # Recovered from a browser session against DSM 7.4.
    #
    # The version each call asks for is the one that session sent, capped at
    # what the namespace advertises. DSM reports the newest version of a
    # namespace, not of its individual methods, and a method asked for a
    # version it does not serve answers 103.
    # ------------------------------------------------------------------

    def get_apps_status(self,
                        lang: str = None) -> dict[str, object] | str:
        """
        Read the enabled state of each Surveillance Station application.

        Parameters
        ----------
        lang : str, optional
            Language of the status text, as the UI writes it: `'"ita"'`.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``appsStatus`` maps each application
            name to ``True`` or ``False``, which is how the UI knows what to
            show.
        """
        api_name = 'SYNO.SurveillanceStation.AddOns'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetAppsStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_app_center_apps(self,
                             includeCMSSync: bool = None
                             ) -> dict[str, object] | str:
        """
        List the packages in App Center.

        Parameters
        ----------
        includeCMSSync : bool, optional
            Also list the packages that come from a CMS host.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``appList`` holds one entry per
            package with its name, version and install state.
        """
        api_name = 'SYNO.SurveillanceStation.AppCenter'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def app_center_operation(self,
                             id: int = None,
                             operation: str = None) -> dict[str, object] | str:
        """
        Install, enable, disable or remove a package.

        This changes the installed packages.

        Parameters
        ----------
        id : int, optional
            Identifier of the package, from :meth:`list_app_center_apps`.
        operation : str, optional
            What to do with it: install, enable, disable or remove, as the UI
            names it.

        Returns
        -------
        dict[str, object] or str
            The response. It reports that the operation was accepted; the
            package state is read back with :meth:`list_app_center_apps`.
        """
        api_name = 'SYNO.SurveillanceStation.AppCenter'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Operation'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_audio_patterns(self,
                            blGetSortInfo: bool = None,
                            blReset: bool = None) -> dict[str, object] | str:
        """
        List the audio patterns audio detection can listen for.

        Parameters
        ----------
        blGetSortInfo : bool, optional
            Also return the current sort order.
        blReset : bool, optional
            Drop the saved sort order before answering.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``audioPattern`` lists the patterns
            the audio detection can be told to listen for, and ``total`` counts
            them.
        """
        api_name = 'SYNO.SurveillanceStation.AudioPattern'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_camera(self,
                      idList: Any = None,
                      keepRecording: bool = None,
                      blIncludeDeletedCam: bool = None
                      ) -> dict[str, object] | str:
        """
        Remove cameras from Surveillance Station.

        This removes cameras from Surveillance Station.

        Parameters
        ----------
        idList : Any, optional
            One camera id or a list of them.
        keepRecording : bool, optional
            Keep the recordings of the deleted cameras.
        blIncludeDeletedCam : bool, optional
            Count already removed cameras when resolving the ids.

        Returns
        -------
        dict[str, object] or str
            The response. The camera disappears from :meth:`get_camera_info`
            and from the live view; its recordings stay or go depending on
            ``keepRecording``.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 9),
                     'method': 'Delete'}

        idList = self._json_param(idList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_filter_data(self) -> dict[str, object] | str:
        """
        List the values the camera list can be filtered by.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, the lists of values the camera list
            can be filtered by: ``analytics``, ``fisheye``, ``audio`` and the
            rest.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 8),
                     'method': 'EnumFilterData'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def custom_detection_ext_device_enum(self,
                                         ds_id: int = None,
                                         camera_id: int = None
                                         ) -> dict[str, object] | str:
        """
        List the external devices a camera can trigger.

        Parameters
        ----------
        ds_id : int, optional
            Recording server id; 0 is the local one.
        camera_id : int, optional
            Camera whose schedule is being edited.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``detection_device`` and ``device``
            list the external devices the camera can trigger, with their
            ``index``.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Schedule.CustomDetection'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'ExtDeviceEnum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def batch_add_progress_done(self,
                                pid: int = None,
                                camIdList: Any = None
                                ) -> dict[str, object] | str:
        """
        Close the add-cameras wizard process.

        This ends a wizard session.

        Parameters
        ----------
        pid : int, optional
            Process id the wizard handed out.
        camIdList : Any, optional
            Cameras the wizard created, as ids or a list of them.

        Returns
        -------
        dict[str, object] or str
            The response. It closes the wizard process; the cameras it added
            are then in :meth:`get_camera_info`.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'BatAddProgressDone'}

        camIdList = self._json_param(camIdList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def batch_add_check(self,
                        camDSList: Any = None) -> dict[str, object] | str:
        """
        Ask the wizard whether the cameras it holds can be added.

        It changes nothing on its own; the wizard uses the answer to continue.

        Parameters
        ----------
        camDSList : Any, optional
            The cameras the wizard is about to add, with the recording server
            for each.

        Returns
        -------
        dict[str, object] or str
            The response. It tells whether the cameras can be added as they
            are, or whether one of them clashes with something already
            configured.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 3),
                     'method': 'CamBatAddCheck'}

        camDSList = self._json_param(camDSList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def batch_add_save_easy(self,
                            camGeneralParams: Any = None,
                            camDevDependentParamsList: Any = None,
                            SkipStoragePathExistCheck: bool = None
                            ) -> dict[str, object] | str:
        """
        Add the cameras the wizard is holding.

        This adds cameras.

        Parameters
        ----------
        camGeneralParams : Any, optional
            The settings shared by the cameras being added.
        camDevDependentParamsList : Any, optional
            The settings that depend on the camera model, one entry per camera.
        SkipStoragePathExistCheck : bool, optional
            Add them even if the storage path is already taken.

        Returns
        -------
        dict[str, object] or str
            The response. The cameras appear in :meth:`get_camera_info` once it
            comes back successful.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamBatAddSaveEasy'}

        camGeneralParams = self._json_param(camGeneralParams)
        camDevDependentParamsList = self._json_param(camDevDependentParamsList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_batch_save_progress(self,
                                pid: int = None) -> dict[str, object] | str:
        """
        Read how far the add-cameras wizard has gone.

        Parameters
        ----------
        pid : int, optional
            Process id the wizard handed out.

        Returns
        -------
        dict[str, object] or str
            The response. It reports how far the wizard has gone; a process id
            from a wizard that already finished answers with an error.
        """
        api_name = 'SYNO.SurveillanceStation.Camera.Wizard'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetBatSaveProgress'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_batch_verify_info(self,
                              pid: int = None,
                              offset: int = None) -> dict[str, object] | str:
        """
        Read the verdict of a batch camera verification.

        Parameters
        ----------
        pid : int, optional
            Process id of a verification started with
            :meth:`start_batch_verify`.
        offset : int, optional
            Where to resume reading the result list.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``verifyStatus`` says whether the
            check is still running, ``camVerifyCount`` counts the cameras and
            ``resultList`` holds one verdict per camera.
        """
        api_name = 'SYNO.SurveillanceStation.CameraCap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamBatAddVerifyGetInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def start_batch_verify(self,
                           blAuthByDefUserPass: bool = None,
                           blGetSnapShot: bool = None
                           ) -> dict[str, object] | str:
        """
        Start verifying the cameras about to be added.

        It starts a verification run on the cameras being added.

        Parameters
        ----------
        blAuthByDefUserPass : bool, optional
            Try the camera's default user and password first.
        blGetSnapShot : bool, optional
            Also take a snapshot as proof the camera answers.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data`` there is a ``pid`` to poll with
            :meth:`get_batch_verify_info`.
        """
        api_name = 'SYNO.SurveillanceStation.CameraCap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamBatAddVerifyStart'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_camera_capabilities(self,
                                vendor: str = None,
                                model: str = None,
                                channel: int = None,
                                firmware: str = None,
                                camId: int = None,
                                blAppendCamId: bool = None
                                ) -> dict[str, object] | str:
        """
        Read what a camera model supports.

        Parameters
        ----------
        vendor : str, optional
            Camera vendor, as the camera reports it.
        model : str, optional
            Camera model.
        channel : int, optional
            Channel number on multi-lens cameras.
        firmware : str, optional
            Firmware version, when it changes what the camera can do.
        camId : int, optional
            Camera id, to read the capabilities of a camera already added.
        blAppendCamId : bool, optional
            Repeat the camera id in every capability entry.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``camCap`` lists what the camera
            supports: audio, PTZ, motion detection and the rest.
        """
        api_name = 'SYNO.SurveillanceStation.CameraCap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamCap'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_camera_capabilities(self,
                                 camList: Any = None
                                 ) -> dict[str, object] | str:
        """
        Read what each camera in a list supports.

        Parameters
        ----------
        camList : Any, optional
            The cameras to ask about, with the vendor, model, ip and port of
            each.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``camCapList`` holds the capabilities
            of each camera in the list, in the same order.
        """
        api_name = 'SYNO.SurveillanceStation.CameraCap'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamCapList'}

        camList = self._json_param(camList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_detection_event_setting(self) -> dict[str, object] | str:
        """
        Read the archive policy of detection events.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``log_archive_cfg`` is the archive
            policy: how many days of detection events to keep and where they
            are written.
        """
        api_name = 'SYNO.SurveillanceStation.DetectionEvent'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def detection_event_migrating_status(self) -> dict[str, object] | str:
        """
        Ask whether detection events are being moved.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``blMigrating`` is ``True`` while
            detection events are being moved to another volume.
        """
        api_name = 'SYNO.SurveillanceStation.DetectionEvent'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'MigratingStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_detection_event_setting(self,
                                    log_archive_cfg: Any = None
                                    ) -> dict[str, object] | str:
        """
        Write the archive policy of detection events.

        This changes where detection events are archived and for how long.

        Parameters
        ----------
        log_archive_cfg : Any, optional
            The archive policy to write: ``kept_days`` and ``archive_path``.

        Returns
        -------
        dict[str, object] or str
            The response. Read it back with
            :meth:`get_detection_event_setting`.
        """
        api_name = 'SYNO.SurveillanceStation.DetectionEvent'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SetSetting'}

        log_archive_cfg = self._json_param(log_archive_cfg)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def event_center_capability(self) -> dict[str, object] | str:
        """
        List the filters the event center can offer.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``event_types`` and ``object_types``
            list the filters the event center can offer.
        """
        api_name = 'SYNO.SurveillanceStation.EventCenter.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Capability'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_event_center_events(self,
                                 camera_ids: Any = None,
                                 start_time: int = None,
                                 end_time: int = None,
                                 event_type: int = None,
                                 locked_only: bool = None,
                                 order_by_start_time: int = None,
                                 limit: int = None) -> dict[str, object] | str:
        """
        List the recorded events of the cameras in a window.

        Parameters
        ----------
        camera_ids : Any, optional
            One camera id or a list of them.
        start_time : int, optional
            Start of the window, as a Unix timestamp.
        end_time : int, optional
            End of the window, as a Unix timestamp.
        event_type : int, optional
            Only this kind of event, when given.
        locked_only : bool, optional
            Only the events that are locked against deletion.
        order_by_start_time : int, optional
            1 orders the answer by time, 0 keeps the stored order.
        limit : int, optional
            How many events to return.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data`` the events are grouped by camera id,
            so the answer is a mapping from id to a list of events.
        """
        api_name = 'SYNO.SurveillanceStation.EventCenter.Event'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_fisheye(self,
                     camIdList: Any = None) -> dict[str, object] | str:
        """
        Read the dewarping regions of fisheye cameras.

        Parameters
        ----------
        camIdList : Any, optional
            One fisheye camera id or a list of them.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``feRegionList`` holds the dewarping
            regions configured for each camera.
        """
        api_name = 'SYNO.SurveillanceStation.Fisheye'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Load'}

        camIdList = self._json_param(camIdList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_ip_speakers(self) -> dict[str, object] | str:
        """
        List the IP speakers paired with this server.

        Returns
        -------
        dict[str, object] or str
            The response. It lists the IP speakers paired with this server. The
            answer depends on the IP Speaker package being installed and
            running: with the package stopped DSM reports the call as
            unsupported.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_ip_speaker_groups(self) -> dict[str, object] | str:
        """
        List the IP speaker groups.

        Returns
        -------
        dict[str, object] or str
            The response. It lists the speaker groups configured on this
            server, and is subject to the same package as
            :meth:`enum_ip_speakers`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_counting_task_groups(self) -> dict[str, object] | str:
        """
        List the IVA counting task groups.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``task`` holds one entry per counting
            task and ``total`` counts them.
        """
        api_name = 'SYNO.SurveillanceStation.IVA.CountingTaskGroup'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_login_info(self) -> dict[str, object] | str:
        """
        Read which user is logged in and on which server.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data`` it reports the server serial, the
            Surveillance Station version, the current time and who is logged
            in.
        """
        api_name = 'SYNO.SurveillanceStation.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetLoginInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_layouts(self,
                     appType: int = None,
                     blIncludePlaybackPriv: bool = None
                     ) -> dict[str, object] | str:
        """
        List the saved layouts.

        Parameters
        ----------
        appType : int, optional
            Which client asks: 0 for the desktop one.
        blIncludePlaybackPriv : bool, optional
            Also return the layouts that only apply to playback.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``layout`` holds one entry per saved
            layout with its cameras.
        """
        api_name = 'SYNO.SurveillanceStation.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 2),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def batch_check_license_quota(self,
                                  camList: Any = None
                                  ) -> dict[str, object] | str:
        """
        Ask how many licences a list of cameras needs.

        Parameters
        ----------
        camList : Any, optional
            The cameras about to be added, with vendor, model, ip and port.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``licenseNeeded`` counts the licences
            the cameras need, ``licenseAvailable`` what is left and
            ``ServersList`` says which server has room.
        """
        api_name = 'SYNO.SurveillanceStation.License'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'BatCheckQuota'}

        camList = self._json_param(camList)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def add_log_from_plugin(self,
                            itemId: int = None,
                            logType: int = None,
                            param1: str = None,
                            param2: str = None,
                            param3: str = None,
                            param4: str = None) -> dict[str, object] | str:
        """
        Write an entry in the Surveillance Station log.

        This writes a line in the system log.

        Parameters
        ----------
        itemId : int, optional
            Identifier of the add-on the message comes from.
        logType : int, optional
            Severity of the message, as the log page shows it.
        param1 : str, optional
            First value of the message template.
        param2 : str, optional
            Second value of the message template.
        param3 : str, optional
            Third value of the message template.
        param4 : str, optional
            Fourth value of the message template.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the entry was written; the message then
            shows in the Surveillance Station log.
        """
        api_name = 'SYNO.SurveillanceStation.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 2),
                     'method': 'AddLogFromPlugin'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_personal_image(self,
                            clientType: int = None,
                            data: Any = None) -> dict[str, object] | str:
        """
        Store the image settings of the client.

        This changes the stored personal settings of the client.

        Parameters
        ----------
        clientType : int, optional
            Which client saved the image.
        data : Any, optional
            The image settings the client keeps.

        Returns
        -------
        dict[str, object] or str
            The response. It confirms the client settings were stored.
        """
        api_name = 'SYNO.SurveillanceStation.PersonalSettings.Image'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Save'}

        data = self._json_param(data)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def preload_camera_model_capabilities(self,
                                          blAppendCamId: bool = None
                                          ) -> dict[str, object] | str:
        """
        Read the capabilities known for each camera model.

        Parameters
        ----------
        blAppendCamId : bool, optional
            Repeat the camera id in every capability entry.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``camCap`` lists what each known
            camera model can do, so the UI can preload the forms before a
            camera is reached. The answer is large: a few megabytes with the
            models this server knows.
        """
        api_name = 'SYNO.SurveillanceStation.Preload'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CamModelCapPreload'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_bookmarks(self,
                       content: Any = None,
                       limit: int = None,
                       start: int = None,
                       timestamp: int = None,
                       endtime: int = None,
                       lock: int = None,
                       dayRangeFrom: int = None,
                       dayRangeTo: int = None,
                       archId: int = None,
                       blOverLapped: bool = None,
                       mergelist: bool = None,
                       keyword: str = None,
                       startIdMap: Any = None) -> dict[str, object] | str:
        """
        List the bookmarks of the cameras in a window.

        Parameters
        ----------
        content : Any, optional
            The cameras whose bookmarks to read, as ``[{"dsId": 0, "cameraIds":
            "2"}]``.
        limit : int, optional
            How many bookmarks to return.
        start : int, optional
            Where to start in the list.
        timestamp : int, optional
            Start of the window, as a Unix timestamp; 0 for no lower bound.
        endtime : int, optional
            End of the window; 0 for no upper bound.
        lock : int, optional
            Filter by lock state: 0 for all, 1 for locked, 2 for unlocked.
        dayRangeFrom : int, optional
            First day of the window, as days before today.
        dayRangeTo : int, optional
            Last day of the window, as days before today.
        archId : int, optional
            Archive to read; 0 for the local one.
        blOverLapped : bool, optional
            Include bookmarks whose windows overlap.
        mergelist : bool, optional
            Merge the results of several cameras in one list.
        keyword : str, optional
            Only bookmarks whose name or comment contains this word.
        startIdMap : Any, optional
            Resume a paginated read, from the ``startIdMap`` of the previous
            answer.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data`` there is one list of bookmarks, and
            ``total`` counts them.
        """
        api_name = 'SYNO.SurveillanceStation.Recording.Bookmark'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 2),
                     'method': 'ListBookmark'}

        content = self._json_param(content)
        startIdMap = self._json_param(startIdMap)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_shares(self,
                    sharePriv: int = None) -> dict[str, object] | str:
        """
        List the shares Surveillance Station can write to.

        Parameters
        ----------
        sharePriv : int, optional
            Which shares to list, by privilege level: 3 returns all of them.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``sharelist`` holds the shares
            Surveillance Station can write to, with ``total`` counting them.
        """
        api_name = 'SYNO.SurveillanceStation.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_recording_shares(self,
                              dsId: int = None,
                              blIncldMigrating: bool = None,
                              blIncldEncUnmount: bool = None,
                              blIncldRemoteAbnormal: bool = None
                              ) -> dict[str, object] | str:
        """
        List the shares used for recordings, with their state.

        Parameters
        ----------
        dsId : int, optional
            Recording server id; omit for the local one.
        blIncldMigrating : bool, optional
            Also list the shares that are being migrated.
        blIncldEncUnmount : bool, optional
            Also list encrypted shares that are currently unmounted.
        blIncldRemoteAbnormal : bool, optional
            Also list remote shares that are unreachable.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``sharelist`` holds the shares used
            for recordings, with their state and ``total``.
        """
        api_name = 'SYNO.SurveillanceStation.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'ListRecShare'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_firmware_info(self) -> dict[str, object] | str:
        """
        Read the installed firmware and the offered update.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``basicInfo`` describes the installed
            firmware and ``upgradeInfo`` the update DSM offers, if any.
        """
        api_name = 'SYNO.SurveillanceStation.System'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetFirmwareInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_system_info(self) -> dict[str, object] | str:
        """
        Read the machine the package runs on.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data`` it reports the machine: cpu family,
            series and vendor, core count, clock speed and the package version.
        """
        api_name = 'SYNO.SurveillanceStation.System'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Info'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_system_time(self) -> dict[str, object] | str:
        """
        Read the server time.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``list`` holds the server time, which
            is what the event windows are compared against.
        """
        api_name = 'SYNO.SurveillanceStation.System'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'TimeGet'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_alert_advanced_setting(self) -> dict[str, object] | str:
        """
        Read the advanced settings of the alert panel.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``: whether the panel pops up, whether a
            beep sounds and for how long, and whether the log and the recording
            rotate by number or by size.
        """
        api_name = 'SYNO.SurveillanceStation.Alert.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetAdvSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_camera_parameter(self,
                             camId: int = None,
                             volume: int = None) -> dict[str, object] | str:
        """
        Write a camera parameter that is not part of its configuration.

        Each parameter travels as its own field, not inside a block: this
        method exposes ``volume``, the one the session showed.

        Parameters
        ----------
        camId : int, optional
            The camera to change.
        volume : int, optional
            Volume of the audio the camera plays, from 0 to 100.

        Returns
        -------
        dict[str, object] or str
            The response. Read the value back with :meth:`get_camera_info`.
        """
        api_name = 'SYNO.SurveillanceStation.Camera'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 8),
                     'method': 'SetParameter'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_hybrid_login_info(self) -> dict[str, object] | str:
        """
        Read where the client is sent to log in.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``redirect_to`` holds the address of
            the cloud page this NAS hands the client over to.
        """
        api_name = 'SYNO.SurveillanceStation.Hybrid'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetLoginInfo'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_io_module_log(self,
                           offset: int = None,
                           limit: int = None,
                           dsId: int = None,
                           srcType: int = None,
                           ioModuleIds: str = None,
                           port: str = None,
                           from_time: int = None,
                           to: int = None,
                           eventType: str = None,
                           keyword: str = None,
                           blTotalCntOnly: bool = None) -> dict[str, object] | str:
        """
        Read the log of the I/O modules.

        Parameters
        ----------
        offset : int, optional
            Where to start.
        limit : int, optional
            How many entries to return.
        dsId : int, optional
            The Recording Server to read; 0 is the local one.
        srcType : int, optional
            The kind of source that wrote the entry.
        ioModuleIds : str, optional
            Comma separated identifiers of the modules to read.
        port : str, optional
            Port of the module, to narrow the search.
        from_time : int, optional
            Start of the interval, as a Unix timestamp. The field is sent to
            the server as ``from``.
        to : int, optional
            End of the interval, as a Unix timestamp.
        eventType : str, optional
            Event type to keep, as the UI names them.
        keyword : str, optional
            Text the entry must contain.
        blTotalCntOnly : bool, optional
            Count the entries instead of returning them.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``logs`` holds the entries, newest
            first.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'EnumLog'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param',
                           'from_time']:
                if val is not None:
                    req_param[str(key)] = val

        if from_time is not None:
            req_param['from'] = from_time

        return self.request_data(api_name, api_path, req_param)

    def get_io_module_archive_setting(self) -> dict[str, object] | str:
        """
        Read how the I/O module log is archived.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``log_archive_cfg`` holds the
            retention: how many days and how much space, and where the archive
            is written.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetArchiveSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_io_module_log_by_category(self,
                                        blTotalCntOnly: bool = None,
                                        dateFmt: str = None,
                                        dsId: int = None,
                                        srcType: int = None,
                                        ioModuleIds: str = None,
                                        port: str = None,
                                        from_time: int = None,
                                        to: int = None,
                                        eventType: str = None,
                                        keyword: str = None,
                                        limit: int = None,
                                        timezoneOffset: int = None) -> dict[str, object] | str:
        """
        Count the I/O module log, grouped by day and by module.

        Parameters
        ----------
        blTotalCntOnly : bool, optional
            Count everything, without the per day table.
        dateFmt : str, optional
            Format the dates are keyed by, for example ``d/m/Y``.
        dsId : int, optional
            The Recording Server to read; 0 is the local one.
        srcType : int, optional
            The kind of source that wrote the entry.
        ioModuleIds : str, optional
            Comma separated identifiers of the modules to count.
        port : str, optional
            Port of the module, to narrow the count.
        from_time : int, optional
            Start of the interval, as a Unix timestamp. The field is sent to
            the server as ``from``.
        to : int, optional
            End of the interval, as a Unix timestamp.
        eventType : str, optional
            Event type to keep, as the UI names them.
        keyword : str, optional
            Text the entry must contain.
        limit : int, optional
            Stop after this many groups; 0 for no limit.
        timezoneOffset : int, optional
            Offset of the client timezone, in minutes.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``: ``total``, the per day table in
            ``date``, the per module table in ``iomodule_name``, and
            ``recCntTmstmp`` with when the count was made.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'LogCountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param',
                           'from_time']:
                if val is not None:
                    req_param[str(key)] = val

        if from_time is not None:
            req_param['from'] = from_time

        return self.request_data(api_name, api_path, req_param)

    def set_io_module_archive_setting(self,
                                      log_archive_cfg: Any = None) -> dict[str, object] | str:
        """
        Write how the I/O module log is archived.

        Parameters
        ----------
        log_archive_cfg : Any, optional
            The retention block, as :meth:`get_io_module_archive_setting`
            returns it.

        Returns
        -------
        dict[str, object] or str
            The response. Read it back with
            :meth:`get_io_module_archive_setting`.
        """
        api_name = 'SYNO.SurveillanceStation.IOModule'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SetArchiveSetting'}

        log_archive_cfg = self._json_param(log_archive_cfg)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_ip_speaker_by_category(self,
                                     start: int = None,
                                     limit: int = None,
                                     blIncludeDeleted: bool = None,
                                     needMask: bool = None,
                                     dateFmt: str = None) -> dict[str, object] | str:
        """
        Count the IP speakers by state.

        Parameters
        ----------
        start : int, optional
            Where to start.
        limit : int, optional
            How many groups to return; 0 for no limit.
        blIncludeDeleted : bool, optional
            Also count the speakers that were removed.
        needMask : bool, optional
            Return the counts without the labels.
        dateFmt : str, optional
            Format the dates are keyed by.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``total`` and ``ipspeaker_status``,
            the count for each state.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_ip_speaker(self,
                          ipSpeakerIds: str = None) -> dict[str, object] | str:
        """
        Remove one or more IP speakers.

        Parameters
        ----------
        ipSpeakerIds : str, optional
            Comma separated identifiers of the speakers to remove.

        Returns
        -------
        dict[str, object] or str
            The response. Read the list back with :meth:`enum_ip_speakers`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def disable_ip_speaker(self,
                           ipSpeakerIds: str = None) -> dict[str, object] | str:
        """
        Disable one or more IP speakers, without removing them.

        Parameters
        ----------
        ipSpeakerIds : str, optional
            Comma separated identifiers of the speakers to disable.

        Returns
        -------
        dict[str, object] or str
            The response. Read the list back with :meth:`enum_ip_speakers`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Disable'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_ip_speaker_vendor_model(self) -> dict[str, object] | str:
        """
        List the speaker vendors and models the server knows.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``speaker`` holds one entry per
            vendor and model, the pairs :meth:`get_ip_speaker_capabilities`
            takes.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'EnumVendorModel'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_ip_speaker_capabilities(self,
                                    vendor: str = None,
                                    model: str = None) -> dict[str, object] | str:
        """
        Read what a speaker model can do.

        Parameters
        ----------
        vendor : str, optional
            Vendor of the speaker, as the list reports it.
        model : str, optional
            Model of the speaker, as the list reports it.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``speakerCap`` holds the audio
            formats, whether it has an output, and the format it uses by
            default.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetCap'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_ip_speaker(self,
                        id: int = None,
                        dsId: int = None,
                        actFromHost: bool = None,
                        name: str = None,
                        ip: str = None,
                        port: int = None,
                        vendor: str = None,
                        model: str = None,
                        audioCodec: int = None,
                        userName: str = None,
                        sipId: str = None,
                        isKeepOutputSetting: bool = None,
                        audioOutGain: int = None,
                        isPairedCamEnabled: bool = None,
                        pairedCamId: int = None,
                        liveviewAudioSource: str = None,
                        timeServer: str = None) -> dict[str, object] | str:
        """
        Create an IP speaker, or save the changes to one.

        The UI also sends ``__cIpHeRtExT``, the password encrypted with a
        public key from the server. That field is generated in the browser and
        is not exposed here.

        Parameters
        ----------
        id : int, optional
            The speaker to edit; 0 creates a new one.
        dsId : int, optional
            The Recording Server that owns it; 0 is the local one.
        actFromHost : bool, optional
            Whether the actions of the host reach the speaker.
        name : str, optional
            Name shown in the list.
        ip : str, optional
            Address of the speaker.
        port : int, optional
            Port the speaker answers on.
        vendor : str, optional
            Vendor of the speaker.
        model : str, optional
            Model of the speaker.
        audioCodec : int, optional
            Codec to send, as the capability list numbers them.
        userName : str, optional
            User the speaker answers to.
        sipId : str, optional
            SIP identifier, when the speaker is reached over SIP.
        isKeepOutputSetting : bool, optional
            Keep the output settings of the speaker.
        audioOutGain : int, optional
            Gain of the audio output.
        isPairedCamEnabled : bool, optional
            Whether the speaker is paired with a camera.
        pairedCamId : int, optional
            The camera it is paired with.
        liveviewAudioSource : str, optional
            Where the live view takes its audio from.
        timeServer : str, optional
            Time server the speaker is pointed at.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``id`` of the speaker and
            ``ipSpeakers`` with the list as it reads after the save.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Save'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_ip_speaker_broadcast(self,
                                    ids: str = None) -> dict[str, object] | str:
        """
        Remove one or more speaker broadcasts.

        Parameters
        ----------
        ids : str, optional
            Comma separated identifiers of the broadcasts to remove.

        Returns
        -------
        dict[str, object] or str
            The response. Read the list back with
            :meth:`enum_ip_speaker_broadcasts`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Broadcast'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def enum_ip_speaker_broadcasts(self) -> dict[str, object] | str:
        """
        List the broadcasts waiting to be played.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``ipSpeakerBroadcast`` holds the
            broadcast tasks.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Broadcast'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Enum'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_ip_speaker_broadcast(self,
                                  ipSpeakerBroadcast: Any = None) -> dict[str, object] | str:
        """
        Queue a broadcast on the IP speakers.

        Parameters
        ----------
        ipSpeakerBroadcast : Any, optional
            The broadcast, as the UI builds it.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``ipSpeakerBroadcast`` with the list
            as it reads after the save.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Broadcast'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Save'}

        ipSpeakerBroadcast = self._json_param(ipSpeakerBroadcast)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def update_ip_speaker_broadcast_status(self,
                                           ids: str = None,
                                           status: int = None) -> dict[str, object] | str:
        """
        Change the state of a broadcast.

        Parameters
        ----------
        ids : str, optional
            Comma separated identifiers of the broadcasts to change.
        status : int, optional
            The state to set.

        Returns
        -------
        dict[str, object] or str
            The response. Read it back with :meth:`enum_ip_speaker_broadcasts`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Broadcast'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'UpdateStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def delete_ip_speaker_group(self,
                                grpIds: str = None) -> dict[str, object] | str:
        """
        Remove one or more speaker groups.

        Parameters
        ----------
        grpIds : str, optional
            Comma separated identifiers of the groups to remove.

        Returns
        -------
        dict[str, object] or str
            The response. Read the list back with
            :meth:`enum_ip_speaker_groups`.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Delete'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_ip_speaker_group(self,
                              id: int = None,
                              name: str = None,
                              description: str = None,
                              pairedCamId: int = None,
                              grpIpSpeakers: Any = None) -> dict[str, object] | str:
        """
        Create a group of IP speakers, or save the changes to one.

        Parameters
        ----------
        id : int, optional
            The group to edit; 0 creates a new one.
        name : str, optional
            Name of the group.
        description : str, optional
            Line shown under the name.
        pairedCamId : int, optional
            Camera the group is bound to, when it is.
        grpIpSpeakers : Any, optional
            The speakers that belong to the group.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``ipSpeakerGrps`` with the list as it
            reads after the save.
        """
        api_name = 'SYNO.SurveillanceStation.IPSpeaker.Group'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Save'}

        grpIpSpeakers = self._json_param(grpIpSpeakers)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def load_personal_layout_setting(self,
                                     client_type: int = None) -> dict[str, object] | str:
        """
        Read the layout preferences of the client.

        Parameters
        ----------
        client_type : int, optional
            The client whose layout is read; 0 is the desktop one.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, which panels are shown, whether the
            viewers are kept in step, and the options of the widgets.
        """
        api_name = 'SYNO.SurveillanceStation.PersonalSettings.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'LoadSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def save_personal_layout_setting(self,
                                     lastLayoutId: int = None,
                                     client_type: int = None) -> dict[str, object] | str:
        """
        Write the layout preferences of the client.

        Parameters
        ----------
        lastLayoutId : int, optional
            The layout that was open when the client closed.
        client_type : int, optional
            The client the setting belongs to; 0 is the desktop one.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, the settings as they read after the
            save.
        """
        api_name = 'SYNO.SurveillanceStation.PersonalSettings.Layout'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SaveSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_recording_label_setting(self,
                                    eventType: int = None) -> dict[str, object] | str:
        """
        Read the labels the recordings of an event type carry.

        Parameters
        ----------
        eventType : int, optional
            The event type whose labels are read; 0 asks for all.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``setting`` holds one entry per
            label.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 5),
                     'method': 'GetLabelSetting'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_recording_thumbnail(self,
                                eventInfo: Any = None) -> dict[str, object] | str:
        """
        Read the thumbnail of one or more recordings.

        The image arrives inside the JSON, not as a file: decode the string to
        get the bytes.

        Parameters
        ----------
        eventInfo : Any, optional
            The recordings to draw: a list of objects with ``cameraId``,
            ``archId``, ``mountId``, ``startTime`` and ``endTime``.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, one entry per recording, with
            ``thumbnail`` holding the image as base64 JPEG.
        """
        api_name = 'SYNO.SurveillanceStation.Recording'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 5),
                     'method': 'GetThumbnail'}

        eventInfo = self._json_param(eventInfo)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param,
                                 method='post')

    def search_available_dates(self,
                               start: int = None,
                               day_count: int = None,
                               timezoneOffset: int = None,
                               dstInfo: str = None,
                               UserId: int = None,
                               content: str = None) -> dict[str, object] | str:
        """
        Read which days hold recordings, for the calendar of the picker.

        Parameters
        ----------
        start : int, optional
            First day of the range, as a Unix timestamp.
        day_count : int, optional
            How many days the range covers.
        timezoneOffset : int, optional
            Offset of the client timezone, in minutes.
        dstInfo : str, optional
            Whether the client is in daylight saving time, as JSON text, for
            example ``{"isDst": false}``.
        UserId : int, optional
            The user whose recordings are searched.
        content : str, optional
            The cameras to search, as the picker sends them: the JSON list of
            ``dsId``, ``mountId`` and camera identifiers, quoted once more. A
            bare JSON list makes the server answer 502.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``available_day`` lists the days that
            hold recordings and ``search_time`` the moment they were searched.
        """
        api_name = 'SYNO.SurveillanceStation.RecordingPicker'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SearchAvaiDate'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param,
                                 method='post')

    def check_share_privilege(self,
                              shareName: str = None) -> dict[str, object] | str:
        """
        Read what the logged in user may do on a share.

        Parameters
        ----------
        shareName : str, optional
            Name of the share, as it appears in the list.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``blAdmin`` and ``blWritable``.
        """
        api_name = 'SYNO.SurveillanceStation.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CheckSharePriv'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_share_usage(self,
                         ShareId: int = None) -> dict[str, object] | str:
        """
        Read how much space each share takes.

        Parameters
        ----------
        ShareId : int, optional
            The share to measure; -1 asks for all of them.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``usage`` holds one entry per share.
        """
        api_name = 'SYNO.SurveillanceStation.Share'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'ListShareUsage'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def snapshot_migrating_status(self) -> dict[str, object] | str:
        """
        Read whether the snapshots are being moved to another volume.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``blMigrating`` is true while the
            move runs.
        """
        api_name = 'SYNO.SurveillanceStation.SnapShot'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'MigratingStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_sort_order(self,
                       moduleName: str = None,
                       sortInfo: str = None) -> dict[str, object] | str:
        """
        Save the order a client sorts a list by.

        Parameters
        ----------
        moduleName : str, optional
            The page whose order is saved, for example ``export``.
        sortInfo : str, optional
            Column and direction, as ``id,asc``.

        Returns
        -------
        dict[str, object] or str
            The response. The order is per user and per page: it comes back the
            next time the client opens that page.
        """
        api_name = 'SYNO.SurveillanceStation.Sort'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Set'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def list_task_queue(self,
                        isReading: bool = None,
                        nonRecMode: bool = None) -> dict[str, object] | str:
        """
        Read the tasks that are waiting.

        Parameters
        ----------
        isReading : bool, optional
            Report the tasks that are being read rather than run.
        nonRecMode : bool, optional
            Leave out the recording tasks.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, the tasks and the count of cameras
            that are not recording.
        """
        api_name = 'SYNO.SurveillanceStation.TaskQueue'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'List'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def clear_task_queue(self) -> dict[str, object] | str:
        """
        Empty the queue of waiting tasks.

        Everything waiting is dropped: the exports and the moves that were
        queued do not run.

        Returns
        -------
        dict[str, object] or str
            The response. Read the queue back with :meth:`list_task_queue`.
        """
        api_name = 'SYNO.SurveillanceStation.TaskQueue'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'Clear'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_transaction_devices_by_category(self,
                                              start: int = None,
                                              limit: int = None,
                                              needMask: bool = None,
                                              dateFmt: str = None) -> dict[str, object] | str:
        """
        Count the point of sale devices by state.

        Parameters
        ----------
        start : int, optional
            Where to start.
        limit : int, optional
            How many groups to return; 0 for no limit.
        needMask : bool, optional
            Return the counts without the labels.
        dateFmt : str, optional
            Format the dates are keyed by.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``total`` and ``pos_status``, the
            count for each state.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Device'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def count_transactions_by_category(self,
                                       blTotalCntOnly: bool = None,
                                       dateFmt: str = None,
                                       start: int = None,
                                       limit: int = None,
                                       filterDev: bool = None,
                                       timezoneOffset: int = None,
                                       needMask: bool = None) -> dict[str, object] | str:
        """
        Count the transactions by day, device and state.

        Parameters
        ----------
        blTotalCntOnly : bool, optional
            Count everything, without the per day table.
        dateFmt : str, optional
            Format the dates are keyed by.
        start : int, optional
            Where to start.
        limit : int, optional
            How many groups to return; 0 for no limit.
        filterDev : bool, optional
            Split the count by device.
        timezoneOffset : int, optional
            Offset of the client timezone, in minutes.
        needMask : bool, optional
            Return the counts without the labels.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``: ``total``, the per day table in
            ``date``, the per device table in ``pos_device``, the per state
            table in ``trans_status``, and ``recCntTmstmp`` with when the count
            was made.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'CountByCategory'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_transaction_advanced_conf(self) -> dict[str, object] | str:
        """
        Read the advanced settings of the transaction page.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``pos_advanced_cfg`` holds them.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetAdvancedConf'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_transaction_archive_conf(self) -> dict[str, object] | str:
        """
        Read how the transactions are archived.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``log_archive_cfg`` holds the
            retention and where the archive is written.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetArchiveConf'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def set_transaction_advanced_conf(self,
                                      pos_advanced_cfg: Any = None) -> dict[str, object] | str:
        """
        Write the advanced settings of the transaction page.

        Parameters
        ----------
        pos_advanced_cfg : Any, optional
            The settings block, as :meth:`get_transaction_advanced_conf`
            returns it.

        Returns
        -------
        dict[str, object] or str
            The response. Read them back with
            :meth:`get_transaction_advanced_conf`.
        """
        api_name = 'SYNO.SurveillanceStation.Transactions.Transaction'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'SetAdvancedConf'}

        pos_advanced_cfg = self._json_param(pos_advanced_cfg)

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)

    def get_youtube_live_status(self) -> dict[str, object] | str:
        """
        Read whether the YouTube broadcast is connected.

        Returns
        -------
        dict[str, object] or str
            The response. Under ``data``, ``connect``.
        """
        api_name = 'SYNO.SurveillanceStation.YoutubeLive'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': min(info['maxVersion'], 1),
                     'method': 'GetConnectStatus'}

        for key, val in locals().items():
            if key not in ['self', 'api_name', 'info', 'api_path', 'req_param']:
                if val is not None:
                    req_param[str(key)] = val

        return self.request_data(api_name, api_path, req_param)


class SurveillanceExtras(base_api.BaseApi):
    """
    Surveillance Station extras: events, recordings and notifications.

    Covers maps, analytics, IP speakers, switches, CMS and third-party
    integrations, plus the other namespaces not reached by
    ``SurveillanceStation``. Each method sends one call at the version its
    docstring names; the per-method ceiling in ``surveillance_versions``
    lowers it when the namespace maximum is higher than the version the
    method accepts.
    """

    def _ss_call(self,
                 api_name: str,
                 method: str,
                 api_version: int,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Call a Surveillance Station namespace at a specific version.

        The call is lowered to the method's own maximum version when
        ``surveillance_versions`` has a lower ceiling for it, so a namespace
        maximum above the method version does not answer 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.SurveillanceStation.Event``.
        method : str
            Method name in the CamelCase form expected by DSM.
        api_version : int
            Version the caller wants to use. When the table has a lower
            ceiling for this pair, the lower version is sent.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the namespace, or a string with error details.
        """
        info = self.gen_list[api_name]
        ceiling = METHOD_MAX_VERSION.get(api_name, {}).get(method)
        if ceiling is not None and api_version > ceiling:
            api_version = ceiling
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def ss_analytics_setting_save(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Analytics.Setting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Analytics.Setting', 'Save', 1,
                             **params)

    def ss_appcenter_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AppCenter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AppCenter', 'List', 1,
                             **params)

    def ss_appcenter_getinfo(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``GetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AppCenter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AppCenter', 'GetInfo', 1,
                             **params)

    def ss_appcenter_operation(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Operation`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AppCenter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Operation``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AppCenter', 'Operation', 1,
                             **params)

    def ss_archiving_push_syncfiles(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``SyncFiles`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Archiving.Push``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SyncFiles``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Archiving.Push', 'SyncFiles', 1,
                             **params)

    def ss_archiving_push_createdirs(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CreateDirs`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Archiving.Push``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CreateDirs``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Archiving.Push', 'CreateDirs', 1,
                             **params)

    def ss_archiving_push_movedir(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``MoveDir`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Archiving.Push``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``MoveDir``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Archiving.Push', 'MoveDir', 1,
                             **params)

    def ss_audioout_senddata(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``SendData`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SendData``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'SendData', 2,
                             **params)

    def ss_audioout_livestart(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``LiveStart`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LiveStart``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'LiveStart', 2,
                             **params)

    def ss_audioout_stop(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``Stop`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Stop``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'Stop', 2,
                             **params)

    def ss_audioout_filestart(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``FileStart`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``FileStart``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'FileStart', 2,
                             **params)

    def ss_audioout_setupchannel(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``SetupChannel`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetupChannel``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'SetupChannel', 2,
                             **params)

    def ss_audioout_addcam(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``AddCam`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``AddCam``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'AddCam', 2,
                             **params)

    def ss_audioout_removecam(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``RemoveCam`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RemoveCam``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'RemoveCam', 2,
                             **params)

    def ss_audioout_enumsetting(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``EnumSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'EnumSetting', 1,
                             **params)

    def ss_audioout_savesetting(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``SaveSetting`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'SaveSetting', 2,
                             **params)

    def ss_audioout_checkoccupied(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``CheckOccupied`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckOccupied``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'CheckOccupied', 2,
                             **params)

    def ss_audioout_sendfiledata(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``SendFileData`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SendFileData``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'SendFileData', 2,
                             **params)

    def ss_audioout_stopsendfiledata(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``StopSendFileData`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.AudioOut``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``StopSendFileData``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioOut', 'StopSendFileData', 2,
                             **params)

    def ss_audiopattern_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'List', 1,
                             **params)

    def ss_audiopattern_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Set`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Set``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'Set', 1,
                             **params)

    def ss_audiopattern_delete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'Delete', 1,
                             **params)

    def ss_audiopattern_upload(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Upload`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Upload``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'Upload', 1,
                             **params)

    def ss_audiopattern_cancel(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Cancel`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Cancel``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'Cancel', 1,
                             **params)

    def ss_audiopattern_loadfile(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``LoadFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'LoadFile', 1,
                             **params)

    def ss_audiopattern_setuprecchannel(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``SetupRecChannel`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetupRecChannel``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'SetupRecChannel', 1,
                             **params)

    def ss_audiopattern_playpattern(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``PlayPattern`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.AudioPattern``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PlayPattern``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.AudioPattern', 'PlayPattern', 1,
                             **params)

    def ss_c2_getinfo(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Call ``GetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetInfo', 1,
                             **params)

    def ss_c2_getlogininfo(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``GetLoginInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLoginInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetLoginInfo', 1,
                             **params)

    def ss_c2_getaccesstoken(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``GetAccessToken`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetAccessToken``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetAccessToken', 1,
                             **params)

    def ss_c2_pollingloginresult(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``PollingLoginResult`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PollingLoginResult``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'PollingLoginResult', 1,
                             **params)

    def ss_c2_logout(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Call ``Logout`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Logout``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'Logout', 1,
                             **params)

    def ss_c2_getsubscriptions(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``GetSubscriptions`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSubscriptions``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetSubscriptions', 1,
                             **params)

    def ss_c2_getplaninfos(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``GetPlanInfos`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetPlanInfos``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetPlanInfos', 1,
                             **params)

    def ss_c2_getcameralist(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``GetCameraList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCameraList``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetCameraList', 1,
                             **params)

    def ss_c2_geteuc2cameralist(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetEUC2CameraList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetEUC2CameraList``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetEUC2CameraList', 1,
                             **params)

    def ss_c2_getusc2cameralist(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetUSC2CameraList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetUSC2CameraList``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetUSC2CameraList', 1,
                             **params)

    def ss_c2_bindcamera(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``BindCamera`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BindCamera``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'BindCamera', 1,
                             **params)

    def ss_c2_unbindcamera(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``UnbindCamera`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UnbindCamera``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'UnbindCamera', 1,
                             **params)

    def ss_c2_changeplan(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``ChangePlan`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ChangePlan``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'ChangePlan', 1,
                             **params)

    def ss_c2_updatecam(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Call ``UpdateCam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpdateCam``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'UpdateCam', 1,
                             **params)

    def ss_c2_selectsite(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``SelectSite`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SelectSite``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'SelectSite', 1,
                             **params)

    def ss_c2_getfilesize(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``GetFileSize`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetFileSize``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetFileSize', 1,
                             **params)

    def ss_c2_getneeduploadevtnumbycam(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``GetNeedUploadEvtNumByCam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetNeedUploadEvtNumByCam``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetNeedUploadEvtNumByCam', 1,
                             **params)

    def ss_c2_triggerupdate(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``TriggerUpdate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TriggerUpdate``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'TriggerUpdate', 1,
                             **params)

    def ss_c2_getuploadinfo(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``GetUploadInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetUploadInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2', 'GetUploadInfo', 1,
                             **params)

    def ss_c2_encryption_preregister(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``PreRegister`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PreRegister``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'PreRegister', 1,
                             **params)

    def ss_c2_encryption_register(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Register`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Register``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'Register', 1,
                             **params)

    def ss_c2_encryption_prerecover(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``PreRecover`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PreRecover``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'PreRecover', 1,
                             **params)

    def ss_c2_encryption_recover(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Recover`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Recover``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'Recover', 1,
                             **params)

    def ss_c2_encryption_preverify(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``PreVerify`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PreVerify``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'PreVerify', 1,
                             **params)

    def ss_c2_encryption_verify(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Verify`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Verify``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'Verify', 1,
                             **params)

    def ss_c2_encryption_prediscard(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``PreDiscard`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PreDiscard``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'PreDiscard', 1,
                             **params)

    def ss_c2_encryption_discard(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Discard`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Discard``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'Discard', 1,
                             **params)

    def ss_c2_encryption_forcediscard(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``ForceDiscard`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ForceDiscard``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'ForceDiscard', 1,
                             **params)

    def ss_c2_encryption_checkdiscarded(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``CheckDiscarded`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckDiscarded``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'CheckDiscarded', 1,
                             **params)

    def ss_c2_encryption_prechange(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``PreChange`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PreChange``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'PreChange', 1,
                             **params)

    def ss_c2_encryption_change(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Change`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Change``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'Change', 1,
                             **params)

    def ss_c2_encryption_checkremoteencregistered(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``CheckRemoteEncRegistered`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.C2.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckRemoteEncRegistered``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.C2.Encryption', 'CheckRemoteEncRegistered', 1,
                             **params)

    def ss_cms_dssearch_start(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Start`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.DsSearch``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Start``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.DsSearch', 'Start', 1,
                             **params)

    def ss_cms_dssearch_getinfo(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.DsSearch``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.DsSearch', 'GetInfo', 1,
                             **params)

    def ss_cms_failover_loadsetting(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``LoadSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'LoadSetting', 1,
                             **params)

    def ss_cms_failover_savesetting(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``SaveSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'SaveSetting', 1,
                             **params)

    def ss_cms_failover_applyservsetting(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``ApplyServSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ApplyServSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'ApplyServSetting', 1,
                             **params)

    def ss_cms_failover_resetservsetting(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``ResetServSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ResetServSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'ResetServSetting', 1,
                             **params)

    def ss_cms_failover_manualfailover(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``ManualFailover`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ManualFailover``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'ManualFailover', 1,
                             **params)

    def ss_cms_failover_manualrestore(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``ManualRestore`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ManualRestore``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'ManualRestore', 1,
                             **params)

    def ss_cms_failover_hibernate(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Hibernate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Hibernate``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'Hibernate', 1,
                             **params)

    def ss_cms_failover_stoprecovering(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``StopRecovering`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``StopRecovering``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'StopRecovering', 1,
                             **params)

    def ss_cms_failover_replaceserver(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``ReplaceServer`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ReplaceServer``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'ReplaceServer', 1,
                             **params)

    def ss_cms_failover_updatecentralinfo(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``UpdateCentralInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpdateCentralInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'UpdateCentralInfo', 1,
                             **params)

    def ss_cms_failover_cancelfailover(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``CancelFailover`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CancelFailover``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'CancelFailover', 1,
                             **params)

    def ss_cms_failover_notifypushservsetting(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Call ``NotifyPushServSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``NotifyPushServSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'NotifyPushServSetting', 1,
                             **params)

    def ss_cms_failover_redirecttestconnect(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``RedirectTestConnect`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RedirectTestConnect``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'RedirectTestConnect', 1,
                             **params)

    def ss_cms_failover_getrestoreparam(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``GetRestoreParam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Failover``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetRestoreParam``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Failover', 'GetRestoreParam', 1,
                             **params)

    def ss_cms_site_save(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Site``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Site', 'Save', 1,
                             **params)

    def ss_cms_site_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Site``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Site', 'Delete', 1,
                             **params)

    def ss_cms_site_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Site``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Site', 'List', 1,
                             **params)

    def ss_cms_site_moveds(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``MoveDs`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.Site``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``MoveDs``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.Site', 'MoveDs', 1,
                             **params)

    def ss_cms_slavedswizard_save(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'Save', 1,
                             **params)

    def ss_cms_slavedswizard_test(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Test`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Test``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'Test', 1,
                             **params)

    def ss_cms_slavedswizard_enable(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'Enable', 1,
                             **params)

    def ss_cms_slavedswizard_load(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'Load', 1,
                             **params)

    def ss_cms_slavedswizard_batchsave(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``BatchSave`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatchSave``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'BatchSave', 1,
                             **params)

    def ss_cms_slavedswizard_batchverify(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``BatchVerify`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatchVerify``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'BatchVerify', 1,
                             **params)

    def ss_cms_slavedswizard_getrelayinfo(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetRelayInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetRelayInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'GetRelayInfo', 1,
                             **params)

    def ss_cms_slavedswizard_getrelaysysteminfo(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Call ``GetRelaySystemInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetRelaySystemInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'GetRelaySystemInfo', 1,
                             **params)

    def ss_cms_slavedswizard_recencryptverify(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Call ``RecEncryptVerify`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsWizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RecEncryptVerify``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsWizard', 'RecEncryptVerify', 1,
                             **params)

    def ss_camera_bataddbytext_uploadxlsx(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``UploadXlsx`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadXlsx``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'UploadXlsx', 1,
                             **params)

    def ss_camera_bataddbytext_startbatchadd(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``StartBatchAdd`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``StartBatchAdd``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'StartBatchAdd', 1,
                             **params)

    def ss_camera_bataddbytext_getbatchaddprogress(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``GetBatchAddProgress`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetBatchAddProgress``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'GetBatchAddProgress', 1,
                             **params)

    def ss_camera_bataddbytext_cancelbatchadd(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Call ``CancelBatchAdd`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CancelBatchAdd``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'CancelBatchAdd', 1,
                             **params)

    def ss_camera_bataddbytext_getimporttemplate(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``GetImportTemplate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetImportTemplate``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'GetImportTemplate', 1,
                             **params)

    def ss_camera_bataddbytext_getimportfailcam(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Call ``GetImportFailCam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetImportFailCam``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'GetImportFailCam', 1,
                             **params)

    def ss_camera_bataddbytext_exportxlsx(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``ExportXlsx`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.BatAddByText``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ExportXlsx``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.BatAddByText', 'ExportXlsx', 1,
                             **params)

    def ss_camera_export_save(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Export', 'Save', 1,
                             **params)

    def ss_camera_export_checkname(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``CheckName`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckName``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Export', 'CheckName', 1,
                             **params)

    def ss_camera_export_getcamrelateddata(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``GetCamRelatedData`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCamRelatedData``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Export', 'GetCamRelatedData', 1,
                             **params)

    def ss_camera_integration_getstatus(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``GetStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetStatus``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'GetStatus', 1,
                             **params)

    def ss_camera_integration_addtask(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``AddTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``AddTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'AddTask', 1,
                             **params)

    def ss_camera_integration_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'Delete', 1,
                             **params)

    def ss_camera_integration_manualverify(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``ManualVerify`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ManualVerify``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'ManualVerify', 1,
                             **params)

    def ss_camera_integration_getmanualpreview(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``GetManualPreview`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetManualPreview``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'GetManualPreview', 1,
                             **params)

    def ss_camera_integration_downloadcap(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``DownloadCap`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadCap``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'DownloadCap', 1,
                             **params)

    def ss_camera_integration_report(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``Report`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Report``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'Report', 1,
                             **params)

    def ss_camera_integration_uploadconf(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``UploadConf`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadConf``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'UploadConf', 1,
                             **params)

    def ss_camera_integration_importconf(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``ImportConf`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ImportConf``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'ImportConf', 1,
                             **params)

    def ss_camera_integration_loadconf(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``LoadConf`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadConf``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'LoadConf', 1,
                             **params)

    def ss_camera_integration_getcaptable(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetCapTable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCapTable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'GetCapTable', 1,
                             **params)

    def ss_camera_integration_getimportlist(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``GetImportList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Integration``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetImportList``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Integration', 'GetImportList', 1,
                             **params)

    def ss_camera_intercom_enumlog(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``EnumLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'EnumLog', 1,
                             **params)

    def ss_camera_intercom_countbycategory(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``CountByCategory`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CountByCategory``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'CountByCategory', 1,
                             **params)

    def ss_camera_intercom_clearlog(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``ClearLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ClearLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'ClearLog', 1,
                             **params)

    def ss_camera_intercom_downloadlog(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``DownloadLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'DownloadLog', 1,
                             **params)

    def ss_camera_intercom_getarchsetting(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetArchSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetArchSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'GetArchSetting', 1,
                             **params)

    def ss_camera_intercom_setarchsetting(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``SetArchSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetArchSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'SetArchSetting', 1,
                             **params)

    def ss_camera_intercom_doorcontrol(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``DoorControl`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DoorControl``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'DoorControl', 1,
                             **params)

    def ss_camera_intercom_getdoorsts(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``GetDoorSts`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Intercom``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetDoorSts``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Intercom', 'GetDoorSts', 1,
                             **params)

    def ss_camera_schedule_customdetection_extdeviceenum(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        Call ``ExtDeviceEnum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Schedule.CustomDetection``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ExtDeviceEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Schedule.CustomDetection', 'ExtDeviceEnum', 1,
                             **params)

    def ss_camera_schedule_customdetection_extdevicesave(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        Call ``ExtDeviceSave`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Schedule.CustomDetection``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ExtDeviceSave``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Schedule.CustomDetection', 'ExtDeviceSave', 1,
                             **params)

    def ss_camera_synocam_getcurrentsetting(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``GetCurrentSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCurrentSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'GetCurrentSetting', 1,
                             **params)

    def ss_camera_synocam_setmiscsetting(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``SetMiscSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetMiscSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'SetMiscSetting', 1,
                             **params)

    def ss_camera_synocam_reset(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Reset`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Reset``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'Reset', 1,
                             **params)

    def ss_camera_synocam_uploadupgradefile(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``UploadUpgradeFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadUpgradeFile``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'UploadUpgradeFile', 1,
                             **params)

    def ss_camera_synocam_upgradebyfile(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``UpgradeByFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpgradeByFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'UpgradeByFile', 1,
                             **params)

    def ss_camera_synocam_activatebatchstart(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``ActivateBatchStart`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ActivateBatchStart``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'ActivateBatchStart', 1,
                             **params)

    def ss_camera_synocam_activatebatchgetinfo(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``ActivateBatchGetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ActivateBatchGetInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'ActivateBatchGetInfo', 1,
                             **params)

    def ss_camera_synocam_checkonlineupgrade(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``CheckOnlineUpgrade`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckOnlineUpgrade``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'CheckOnlineUpgrade', 1,
                             **params)

    def ss_camera_synocam_onlineupgrade(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``OnlineUpgrade`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``OnlineUpgrade``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'OnlineUpgrade', 1,
                             **params)

    def ss_camera_synocam_activate(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Activate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Activate``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'Activate', 1,
                             **params)

    def ss_camera_synocam_checkipconflict(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``CheckIPConflict`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckIPConflict``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'CheckIPConflict', 1,
                             **params)

    def ss_camera_synocam_networkbatchsettingstart(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``NetworkBatchSettingStart`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``NetworkBatchSettingStart``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'NetworkBatchSettingStart', 1,
                             **params)

    def ss_camera_synocam_networkbatchsettinggetinfo(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Call ``NetworkBatchSettingGetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``NetworkBatchSettingGetInfo``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'NetworkBatchSettingGetInfo', 1,
                             **params)

    def ss_camera_synocam_getlog(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GetLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'GetLog', 1,
                             **params)

    def ss_camera_synocam_getlogcount(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``GetLogCount`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLogCount``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'GetLogCount', 1,
                             **params)

    def ss_camera_synocam_deletelog(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``DeleteLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'DeleteLog', 1,
                             **params)

    def ss_camera_synocam_downloadlog(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``DownloadLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'DownloadLog', 1,
                             **params)

    def ss_camera_synocam_getinfofromcam(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``GetInfoFromCam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetInfoFromCam``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'GetInfoFromCam', 1,
                             **params)

    def ss_camera_synocam_uploadcertfile(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``UploadCertFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadCertFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'UploadCertFile', 1,
                             **params)

    def ss_camera_synocam_deletecertfile(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``DeleteCertFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteCertFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'DeleteCertFile', 1,
                             **params)

    def ss_camera_synocam_getsystemreport(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetSystemReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Synocam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSystemReport``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Synocam', 'GetSystemReport', 1,
                             **params)

    def ss_camera_voleval_camvoleval(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CamVolEval`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.VolEval``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamVolEval``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.VolEval', 'CamVolEval', 1,
                             **params)

    def ss_cameracap_cameramodelenum(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CameraModelEnum`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CameraModelEnum``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CameraModelEnum', 2,
                             **params)

    def ss_cameracap_synocammodelenum(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``SynocamModelEnum`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SynocamModelEnum``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'SynocamModelEnum', 2,
                             **params)

    def ss_cameracap_camcap(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``CamCap`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamCap``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamCap', 2,
                             **params)

    def ss_cameracap_camcaplist(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``CamCapList`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamCapList``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamCapList', 2,
                             **params)

    def ss_cameracap_cameratest(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``CameraTest`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CameraTest``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CameraTest', 2,
                             **params)

    def ss_cameracap_getsnapshot(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GetSnapshot`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSnapshot``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'GetSnapshot', 2,
                             **params)

    def ss_cameracap_camcapremote(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``CamCapRemote`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamCapRemote``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamCapRemote', 2,
                             **params)

    def ss_cameracap_camcapuserdefinereso(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``CamCapUserDefineReso`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamCapUserDefineReso``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamCapUserDefineReso', 2,
                             **params)

    def ss_cameracap_cambataddverify(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CamBatAddVerify`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamBatAddVerify``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamBatAddVerify', 2,
                             **params)

    def ss_cameracap_cambataddverifystart(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``CamBatAddVerifyStart`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamBatAddVerifyStart``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamBatAddVerifyStart', 2,
                             **params)

    def ss_cameracap_cambataddverifygetinfo(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``CamBatAddVerifyGetInfo`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamBatAddVerifyGetInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'CamBatAddVerifyGetInfo', 2,
                             **params)

    def ss_cameracap_enumexistedcamcap(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``EnumExistedCamCap`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumExistedCamCap``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'EnumExistedCamCap', 1,
                             **params)

    def ss_cameracap_renewcap(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``RenewCap`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RenewCap``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'RenewCap', 2,
                             **params)

    def ss_cameracap_changecap(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``ChangeCap`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ChangeCap``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'ChangeCap', 2,
                             **params)

    def ss_cameracap_batloadcapstart(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``BatLoadCapStart`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatLoadCapStart``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'BatLoadCapStart', 1,
                             **params)

    def ss_cameracap_batloadcapgetinfo(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``BatLoadCapGetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatLoadCapGetInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'BatLoadCapGetInfo', 1,
                             **params)

    def ss_cameracap_getsnapshotfromfile(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``GetSnapshotFromFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CameraCap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSnapshotFromFile``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CameraCap', 'GetSnapshotFromFile', 1,
                             **params)

    def ss_detectionevent_getsetting(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``GetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DetectionEvent``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DetectionEvent', 'GetSetting', 1,
                             **params)

    def ss_detectionevent_setsetting(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``SetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DetectionEvent``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DetectionEvent', 'SetSetting', 1,
                             **params)

    def ss_detectionevent_migratingstatus(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``MigratingStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DetectionEvent``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``MigratingStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DetectionEvent', 'MigratingStatus', 1,
                             **params)

    def ss_detectionevent_retrospectimgsave(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``RetrospectImgSave`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.EventCenter.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RetrospectImgSave``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.EventCenter.Event', 'RetrospectImgSave', 1,
                             **params)

    def ss_dualauth_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'List', 1,
                             **params)

    def ss_dualauth_save(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'Save', 1,
                             **params)

    def ss_dualauth_enable(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'Enable', 1,
                             **params)

    def ss_dualauth_disable(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Disable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Disable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'Disable', 1,
                             **params)

    def ss_dualauth_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'Delete', 1,
                             **params)

    def ss_dualauth_setprofile(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``SetProfile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetProfile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'SetProfile', 1,
                             **params)

    def ss_dualauth_checkprofile(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``CheckProfile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.DualAuth``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckProfile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.DualAuth', 'CheckProfile', 1,
                             **params)

    def ss_emap_favorview_save(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.FavorView``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.FavorView', 'Save', 1,
                             **params)

    def ss_emap_favorview_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.FavorView``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.FavorView', 'Delete', 1,
                             **params)

    def ss_emap_geomap_save(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.GeoMap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.GeoMap', 'Save', 1,
                             **params)

    def ss_emap_geomap_load(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.GeoMap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.GeoMap', 'Load', 1,
                             **params)

    def ss_emap_geomap_getsetting(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``GetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.GeoMap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.GeoMap', 'GetSetting', 1,
                             **params)

    def ss_emap_geomap_setsetting(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``SetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.GeoMap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.GeoMap', 'SetSetting', 1,
                             **params)

    def ss_emap_group_enum(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Enum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.Group', 'Enum', 1,
                             **params)

    def ss_emap_group_delete(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.Group', 'Delete', 1,
                             **params)

    def ss_emap_group_save(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.Group', 'Save', 1,
                             **params)

    def ss_emap_group_changegroup(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``ChangeGroup`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ChangeGroup``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.Group', 'ChangeGroup', 1,
                             **params)

    def ss_emap_group_removeitem(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``RemoveItem`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Emap.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RemoveItem``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap.Group', 'RemoveItem', 1,
                             **params)

    def ss_encryption_keyexchange(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``KeyExchange`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Encryption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``KeyExchange``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Encryption', 'KeyExchange', 1,
                             **params)

    def ss_event_query(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Call ``Query`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Query``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'Query', 5,
                             **params)

    def ss_event_deletemulti(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``DeleteMulti`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteMulti``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'DeleteMulti', 5,
                             **params)

    def ss_event_deletefilter(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``DeleteFilter`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'DeleteFilter', 5,
                             **params)

    def ss_event_deleteall(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``DeleteAll`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteAll``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'DeleteAll', 5,
                             **params)

    def ss_event_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'List', 5,
                             **params)

    def ss_event_countbycategory(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``CountByCategory`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CountByCategory``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'CountByCategory', 5,
                             **params)

    def ss_event_lock(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Call ``Lock`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Lock``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'Lock', 5,
                             **params)

    def ss_event_unlock(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Call ``UnLock`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UnLock``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'UnLock', 5,
                             **params)

    def ss_event_trunc(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Call ``Trunc`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Trunc``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'Trunc', 5,
                             **params)

    def ss_event_keepalive(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Keepalive`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Keepalive``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'Keepalive', 5,
                             **params)

    def ss_event_download(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Download`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Download``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'Download', 5,
                             **params)

    def ss_event_savemigrateevent(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``SaveMigrateEvent`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveMigrateEvent``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'SaveMigrateEvent', 5,
                             **params)

    def ss_event_delmigratedevent(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``DelMigratedEvent`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DelMigratedEvent``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'DelMigratedEvent', 5,
                             **params)

    def ss_event_checkeventvalid(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``CheckEventValid`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckEventValid``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'CheckEventValid', 5,
                             **params)

    def ss_event_loadadvanced(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``LoadAdvanced`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadAdvanced``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'LoadAdvanced', 5,
                             **params)

    def ss_event_applyadvanced(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``ApplyAdvanced`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ApplyAdvanced``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'ApplyAdvanced', 5,
                             **params)

    def ss_event_updateindex(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``UpdateIndex`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpdateIndex``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'UpdateIndex', 5,
                             **params)

    def ss_event_lockfilter(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``LockFilter`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LockFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'LockFilter', 5,
                             **params)

    def ss_event_unlockfilter(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``UnLockFilter`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UnLockFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event', 'UnLockFilter', 5,
                             **params)

    def ss_event_export_save(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'Save', 1,
                             **params)

    def ss_event_export_load(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'Load', 1,
                             **params)

    def ss_event_export_camenum(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``CamEnum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'CamEnum', 1,
                             **params)

    def ss_event_export_checkavailableexport(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``CheckAvailableExport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckAvailableExport``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'CheckAvailableExport', 1,
                             **params)

    def ss_event_export_getevtexpinfo(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``GetEvtExpInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetEvtExpInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'GetEvtExpInfo', 1,
                             **params)

    def ss_event_export_camevtrotctrl(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``CamEvtRotCtrl`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamEvtRotCtrl``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'CamEvtRotCtrl', 1,
                             **params)

    def ss_event_export_dumpevtexpdb(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``DumpEvtExpDB`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DumpEvtExpDB``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'DumpEvtExpDB', 1,
                             **params)

    def ss_event_export_checkname(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``CheckName`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckName``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'CheckName', 1,
                             **params)

    def ss_event_export_delete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Export``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Export', 'Delete', 1,
                             **params)

    def ss_event_mount_load(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount', 'Load', 1,
                             **params)

    def ss_event_mount_delete(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount', 'Delete', 1,
                             **params)

    def ss_event_mount_enable(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount', 'Enable', 1,
                             **params)

    def ss_event_mount_disable(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Disable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Disable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount', 'Disable', 1,
                             **params)

    def ss_event_mount_wizard_save(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount.Wizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount.Wizard', 'Save', 1,
                             **params)

    def ss_event_mount_wizard_backupenum(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``BackupEnum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Event.Mount.Wizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BackupEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Event.Mount.Wizard', 'BackupEnum', 1,
                             **params)

    def ss_externaldevice_ifttt_testsendreq(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``TestSendReq`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ExternalDevice.IFTTT``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestSendReq``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ExternalDevice.IFTTT', 'TestSendReq', 1,
                             **params)

    def ss_externaldevice_storage_usb_list(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ExternalDevice.Storage.USB``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ExternalDevice.Storage.USB', 'List', 1,
                             **params)

    def ss_externaldevice_storage_usb_eject(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``Eject`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ExternalDevice.Storage.USB``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Eject``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ExternalDevice.Storage.USB', 'Eject', 1,
                             **params)

    def ss_externaldevice_webhook_testsendreq(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Call ``TestSendReq`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ExternalDevice.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestSendReq``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ExternalDevice.Webhook', 'TestSendReq', 1,
                             **params)

    def ss_face_archive_getsettings(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``GetSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Archive', 'GetSettings', 1,
                             **params)

    def ss_face_archive_savesettings(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``SaveSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Archive', 'SaveSettings', 1,
                             **params)

    def ss_face_archive_migratingstatus(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``MigratingStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``MigratingStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Archive', 'MigratingStatus', 1,
                             **params)

    def ss_face_cms_checkisproxydva(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``CheckIsProxyDva`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.CMS``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckIsProxyDva``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.CMS', 'CheckIsProxyDva', 1,
                             **params)

    def ss_face_cms_dumpmapping(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``DumpMapping`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.CMS``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DumpMapping``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.CMS', 'DumpMapping', 1,
                             **params)

    def ss_face_globalsetting_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Get`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.GlobalSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Get``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.GlobalSetting', 'Get', 1,
                             **params)

    def ss_face_globalsetting_save(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.GlobalSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.GlobalSetting', 'Save', 1,
                             **params)

    def ss_face_simulator_acquire(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Acquire`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Acquire``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Simulator', 'Acquire', 1,
                             **params)

    def ss_face_simulator_add(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Add`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Add``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Simulator', 'Add', 1,
                             **params)

    def ss_face_simulator_remove(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Remove`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Remove``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Simulator', 'Remove', 1,
                             **params)

    def ss_face_simulator_keepalive(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``KeepAlive`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``KeepAlive``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.Simulator', 'KeepAlive', 1,
                             **params)

    def ss_face_unknownfacegrouping_getdumpfile(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Call ``GetDumpFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.UnknownFaceGrouping``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetDumpFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.UnknownFaceGrouping', 'GetDumpFile', 1,
                             **params)

    def ss_face_unknownfacegrouping_dumpunknownface(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Call ``DumpUnknownFace`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face.UnknownFaceGrouping``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DumpUnknownFace``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face.UnknownFaceGrouping', 'DumpUnknownFace', 1,
                             **params)

    def ss_fisheye_load(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Fisheye``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Fisheye', 'Load', 1,
                             **params)

    def ss_fisheye_save(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Fisheye``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Fisheye', 'Save', 1,
                             **params)

    def ss_fisheye_savelist(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``SaveList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Fisheye``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveList``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Fisheye', 'SaveList', 1,
                             **params)

    def ss_fisheye_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Fisheye``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Fisheye', 'Delete', 1,
                             **params)

    def ss_fisheye_deleteall(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``DeleteAll`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Fisheye``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteAll``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Fisheye', 'DeleteAll', 1,
                             **params)

    def ss_globalsearch_search(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Search`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.GlobalSearch``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Search``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.GlobalSearch', 'Search', 1,
                             **params)

    def ss_help_gettreelist(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``GetTreeList`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Help``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetTreeList``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Help', 'GetTreeList', 1,
                             **params)

    def ss_help_getsearchresult(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetSearchResult`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Help``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSearchResult``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Help', 'GetSearchResult', 1,
                             **params)

    def ss_homemode_mobile_list(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.HomeMode.Mobile``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.HomeMode.Mobile', 'List', 1,
                             **params)

    def ss_homemode_mobile_bind(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Bind`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.HomeMode.Mobile``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Bind``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.HomeMode.Mobile', 'Bind', 1,
                             **params)

    def ss_homemode_mobile_unbind(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Unbind`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.HomeMode.Mobile``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Unbind``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.HomeMode.Mobile', 'Unbind', 1,
                             **params)

    def ss_homemode_mobile_enterhome(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``EnterHome`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.HomeMode.Mobile``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnterHome``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.HomeMode.Mobile', 'EnterHome', 1,
                             **params)

    def ss_ipspeaker_save(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'Save', 1,
                             **params)

    def ss_ipspeaker_enable(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'Enable', 1,
                             **params)

    def ss_ipspeaker_disable(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``Disable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Disable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'Disable', 1,
                             **params)

    def ss_ipspeaker_delete(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'Delete', 1,
                             **params)

    def ss_ipspeaker_setgrouped(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``SetGrouped`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetGrouped``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'SetGrouped', 1,
                             **params)

    def ss_ipspeaker_enum(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Enum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'Enum', 1,
                             **params)

    def ss_ipspeaker_countbycategory(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CountByCategory`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CountByCategory``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'CountByCategory', 1,
                             **params)

    def ss_ipspeaker_enumvendormodel(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``EnumVendorModel`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumVendorModel``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'EnumVendorModel', 1,
                             **params)

    def ss_ipspeaker_getcap(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``GetCap`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCap``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'GetCap', 1,
                             **params)

    def ss_ipspeaker_testconn(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``TestConn`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestConn``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker', 'TestConn', 1,
                             **params)

    def ss_ipspeaker_broadcast_enum(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Enum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Broadcast``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Broadcast', 'Enum', 1,
                             **params)

    def ss_ipspeaker_broadcast_delete(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Broadcast``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Broadcast', 'Delete', 1,
                             **params)

    def ss_ipspeaker_broadcast_save(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Broadcast``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Broadcast', 'Save', 1,
                             **params)

    def ss_ipspeaker_broadcast_updatestatus(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``UpdateStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Broadcast``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpdateStatus``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Broadcast', 'UpdateStatus', 1,
                             **params)

    def ss_ipspeaker_group_enum(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Enum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Group', 'Enum', 1,
                             **params)

    def ss_ipspeaker_group_delete(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Group', 'Delete', 1,
                             **params)

    def ss_ipspeaker_group_save(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Group``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Group', 'Save', 1,
                             **params)

    def ss_ipspeaker_search_start(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Start`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Search``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Start``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Search', 'Start', 1,
                             **params)

    def ss_ipspeaker_search_infoget(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``InfoGet`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IPSpeaker.Search``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``InfoGet``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IPSpeaker.Search', 'InfoGet', 1,
                             **params)

    def ss_iva_analytics_downloadanalyticsreport(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``DownloadAnalyticsReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Analytics``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadAnalyticsReport``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Analytics', 'DownloadAnalyticsReport', 1,
                             **params)

    def ss_iva_archive_getsettings(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``GetSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Archive', 'GetSettings', 1,
                             **params)

    def ss_iva_archive_savesettings(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``SaveSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Archive', 'SaveSettings', 1,
                             **params)

    def ss_iva_archive_migratingstatus(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``MigratingStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Archive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``MigratingStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Archive', 'MigratingStatus', 1,
                             **params)

    def ss_iva_countingtaskgroup_list(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.CountingTaskGroup``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.CountingTaskGroup', 'List', 1,
                             **params)

    def ss_iva_countingtaskgroup_save(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.CountingTaskGroup``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.CountingTaskGroup', 'Save', 1,
                             **params)

    def ss_iva_countingtaskgroup_delete(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.CountingTaskGroup``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.CountingTaskGroup', 'Delete', 1,
                             **params)

    def ss_iva_license_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.License``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.License', 'List', 1,
                             **params)

    def ss_iva_licenseplate_list(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate', 'List', 1,
                             **params)

    def ss_iva_licenseplate_create(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Create`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Create``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate', 'Create', 1,
                             **params)

    def ss_iva_licenseplate_edit(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate', 'Edit', 1,
                             **params)

    def ss_iva_licenseplate_delete(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate', 'Delete', 1,
                             **params)

    def ss_iva_licenseplate_result_list(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'List', 1,
                             **params)

    def ss_iva_licenseplate_result_create(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``Create`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Create``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'Create', 1,
                             **params)

    def ss_iva_licenseplate_result_edit(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'Edit', 1,
                             **params)

    def ss_iva_licenseplate_result_delete(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'Delete', 1,
                             **params)

    def ss_iva_licenseplate_result_getreport(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``GetReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'GetReport', 1,
                             **params)

    def ss_iva_licenseplate_result_downloadreport(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``DownloadReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'DownloadReport', 1,
                             **params)

    def ss_iva_licenseplate_result_loadplatenumberimage(self,
                                                        **params: object,
                                                        ) -> dict[str, object] | str:
        """
        Call ``LoadPlateNumberImage`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadPlateNumberImage``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'LoadPlateNumberImage', 1,
                             **params)

    def ss_iva_licenseplate_result_loadvehicleimage(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Call ``LoadVehicleImage`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.LicensePlate.Result``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadVehicleImage``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.LicensePlate.Result', 'LoadVehicleImage', 1,
                             **params)

    def ss_iva_licenseplate_result_downloaddetectioneventreport(self,
                                                                **params: object,
                                                                ) -> dict[str, object] | str:
        """
        Call ``DownloadLicensePlateReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.EventCenter.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadLicensePlateReport``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.EventCenter.Event', 'DownloadLicensePlateReport', 1,
                             **params)

    def ss_iva_simulator_acquire(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Acquire`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Acquire``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Simulator', 'Acquire', 1,
                             **params)

    def ss_iva_simulator_add(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``Add`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Add``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Simulator', 'Add', 1,
                             **params)

    def ss_iva_simulator_remove(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Remove`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Remove``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Simulator', 'Remove', 1,
                             **params)

    def ss_iva_simulator_keepalive(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``KeepAlive`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Simulator``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``KeepAlive``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Simulator', 'KeepAlive', 1,
                             **params)

    def ss_info_installvs_start(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Start`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Info.InstallVs``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Start``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.InstallVs', 'Start', 2,
                             **params)

    def ss_info_installvs_cancel(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Cancel`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Info.InstallVs``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Cancel``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.InstallVs', 'Cancel', 2,
                             **params)

    def ss_info_installvs_finish(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Finish`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Info.InstallVs``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Finish``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.InstallVs', 'Finish', 2,
                             **params)

    def ss_info_installvs_getprogress(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``GetProgress`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Info.InstallVs``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetProgress``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.InstallVs', 'GetProgress', 2,
                             **params)

    def ss_info_installvs_upload(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Upload`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Info.InstallVs``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Upload``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.InstallVs', 'Upload', 2,
                             **params)

    def ss_info_vsoperation_rebootvs(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``RebootVs`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Info.VsOperation``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RebootVs``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info.VsOperation', 'RebootVs', 1,
                             **params)

    def ss_joysticksetting_save(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.JoystickSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.JoystickSetting', 'Save', 2,
                             **params)

    def ss_joysticksetting_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``Get`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.JoystickSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Get``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.JoystickSetting', 'Get', 2,
                             **params)

    def ss_joysticksetting_export(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Export`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.JoystickSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Export``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.JoystickSetting', 'Export', 2,
                             **params)

    def ss_joysticksetting_import(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Import`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.JoystickSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Import``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.JoystickSetting', 'Import', 2,
                             **params)

    def ss_joysticksetting_archiveenum(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``ArchiveEnum`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.JoystickSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ArchiveEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.JoystickSetting', 'ArchiveEnum', 2,
                             **params)

    def ss_layout_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'List', 2,
                             **params)

    def ss_layout_camload(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``CamLoad`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamLoad``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'CamLoad', 2,
                             **params)

    def ss_layout_layoutsave(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``LayoutSave`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutSave``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutSave', 2,
                             **params)

    def ss_layout_layoutdelete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``LayoutDelete`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutDelete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutDelete', 2,
                             **params)

    def ss_layout_iomoduleload(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``IOModuleLoad`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``IOModuleLoad``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'IOModuleLoad', 2,
                             **params)

    def ss_layout_layoutgrouplist(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``LayoutGroupList`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutGroupList``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutGroupList', 2,
                             **params)

    def ss_layout_layoutgroupsave(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``LayoutGroupSave`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutGroupSave``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutGroupSave', 2,
                             **params)

    def ss_layout_layoutgroupdelete(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``LayoutGroupDelete`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutGroupDelete``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutGroupDelete', 2,
                             **params)

    def ss_layout_layoutchangegroup(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``LayoutChangeGroup`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutChangeGroup``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutChangeGroup', 2,
                             **params)

    def ss_layout_checklayoutvalid(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``CheckLayoutValid`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckLayoutValid``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'CheckLayoutValid', 2,
                             **params)

    def ss_layout_fisheyeregionload(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``FisheyeRegionLoad`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``FisheyeRegionLoad``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'FisheyeRegionLoad', 2,
                             **params)

    def ss_layout_camenumall(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``CamEnumAll`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamEnumAll``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'CamEnumAll', 2,
                             **params)

    def ss_layout_itemenum(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``ItemEnum`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ItemEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'ItemEnum', 2,
                             **params)

    def ss_layout_layoutload(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``LayoutLoad`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutLoad``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutLoad', 2,
                             **params)

    def ss_layout_layoutloaddefault(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``LayoutLoadDefault`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LayoutLoadDefault``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout', 'LayoutLoadDefault', 2,
                             **params)

    def ss_layout_item_save(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Layout.Item``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout.Item', 'Save', 1,
                             **params)

    def ss_layout_item_load(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Layout.Item``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Layout.Item', 'Load', 1,
                             **params)

    def ss_localdisplay_getuid(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``GetUid`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetUid``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'GetUid', 1,
                             **params)

    def ss_localdisplay_getautologin(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``GetAutoLogin`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetAutoLogin``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'GetAutoLogin', 1,
                             **params)

    def ss_localdisplay_setautologin(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``SetAutoLogin`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetAutoLogin``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'SetAutoLogin', 1,
                             **params)

    def ss_localdisplay_checklogin(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``CheckLogin`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckLogin``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'CheckLogin', 1,
                             **params)

    def ss_localdisplay_getsettings(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``GetSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'GetSettings', 1,
                             **params)

    def ss_localdisplay_setsettings(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``SetSettings`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'SetSettings', 1,
                             **params)

    def ss_localdisplay_setdvafpslimit(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``SetDvaFpsLimit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.LocalDisplay``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetDvaFpsLimit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.LocalDisplay', 'SetDvaFpsLimit', 1,
                             **params)

    def ss_mobilecam_uploadedge(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``UploadEdge`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.MobileCam``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadEdge``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.MobileCam', 'UploadEdge', 1,
                             **params)

    def ss_notification_filter_get(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Get`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.Filter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Get``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Filter', 'Get', 2,
                             **params)

    def ss_notification_filter_set(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Set`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.Filter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Set``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Filter', 'Set', 2,
                             **params)

    def ss_notification_mobilesetting_settargetid(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``SetTargetId`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetTargetId``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'SetTargetId', 2,
                             **params)

    def ss_notification_mobilesetting_unpairtargetid(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Call ``UnpairTargetId`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UnpairTargetId``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'UnpairTargetId', 2,
                             **params)

    def ss_notification_mobilesetting_getschedule(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``GetSchedule`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSchedule``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'GetSchedule', 1,
                             **params)

    def ss_notification_mobilesetting_setschedule(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``SetSchedule`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSchedule``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'SetSchedule', 2,
                             **params)

    def ss_notification_mobilesetting_getsetting(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``GetSetting`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'GetSetting', 2,
                             **params)

    def ss_notification_mobilesetting_setsetting(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``SetSetting`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Notification.MobileSetting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.MobileSetting', 'SetSetting', 2,
                             **params)

    def ss_notification_snapshot_getsnapshot(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``GetSnapshot`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Snapshot``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSnapshot``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Snapshot', 'GetSnapshot', 1,
                             **params)

    def ss_notification_webhook_list(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'List', 1,
                             **params)

    def ss_notification_webhook_create(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Create`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Create``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'Create', 1,
                             **params)

    def ss_notification_webhook_edit(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'Edit', 1,
                             **params)

    def ss_notification_webhook_delete(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'Delete', 1,
                             **params)

    def ss_notification_webhook_enable(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'Enable', 1,
                             **params)

    def ss_notification_webhook_sendtestreq(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``SendTestReq`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SendTestReq``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'SendTestReq', 1,
                             **params)

    def ss_notification_webhook_preview(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Preview`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Notification.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Preview``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification.Webhook', 'Preview', 1,
                             **params)

    def ss_personalsettings_image_list(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'List', 1,
                             **params)

    def ss_personalsettings_image_get(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Get`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Get``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'Get', 1,
                             **params)

    def ss_personalsettings_image_upload(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``Upload`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Upload``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'Upload', 1,
                             **params)

    def ss_personalsettings_image_getwallpaper(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``GetWallpaper`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetWallpaper``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'GetWallpaper', 1,
                             **params)

    def ss_personalsettings_image_load(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'Load', 1,
                             **params)

    def ss_personalsettings_image_save(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'Save', 1,
                             **params)

    def ss_personalsettings_image_reset(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Reset`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Reset``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'Reset', 1,
                             **params)

    def ss_personalsettings_image_clearall(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``ClearAll`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ClearAll``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'ClearAll', 1,
                             **params)

    def ss_personalsettings_image_uploadwatermark(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Call ``UploadWatermark`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UploadWatermark``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'UploadWatermark', 1,
                             **params)

    def ss_personalsettings_image_getwatermark(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``GetWatermark`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Image``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetWatermark``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Image', 'GetWatermark', 1,
                             **params)

    def ss_personalsettings_layout_savesetting(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``SaveSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Layout', 'SaveSetting', 1,
                             **params)

    def ss_personalsettings_layout_loadsetting(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``LoadSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Layout``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Layout', 'LoadSetting', 1,
                             **params)

    def ss_personalsettings_photo_load(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Load`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Photo``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Load``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Photo', 'Load', 1,
                             **params)

    def ss_personalsettings_photo_loadbase64(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``LoadBase64`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Photo``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadBase64``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Photo', 'LoadBase64', 1,
                             **params)

    def ss_personalsettings_photo_upload(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``Upload`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.PersonalSettings.Photo``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Upload``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.PersonalSettings.Photo', 'Upload', 1,
                             **params)

    def ss_player_enumevent(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``EnumEvent`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Player``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumEvent``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Player', 'EnumEvent', 1,
                             **params)

    def ss_player_searchavaildate(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``SearchAvailDate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Player``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SearchAvailDate``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Player', 'SearchAvailDate', 1,
                             **params)

    def ss_player_loadcamera(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``LoadCamera`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Player``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadCamera``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Player', 'LoadCamera', 1,
                             **params)

    def ss_player_liveviewsrc_play(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Play`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Player.LiveviewSrc``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Play``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Player.LiveviewSrc', 'Play', 1,
                             **params)

    def ss_preload_cammodelcappreload(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``CamModelCapPreload`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamModelCapPreload``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'CamModelCapPreload', 2,
                             **params)

    def ss_preload_preload(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Preload`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Preload``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'Preload', 2,
                             **params)

    def ss_preload_gblstorepreload(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``GblStorePreload`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GblStorePreload``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'GblStorePreload', 2,
                             **params)

    def ss_preload_initdata(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``InitData`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``InitData``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'InitData', 2,
                             **params)

    def ss_preload_camextrasettingsload(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``CamExtraSettingsLoad`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CamExtraSettingsLoad``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'CamExtraSettingsLoad', 2,
                             **params)

    def ss_preload_getsession(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``GetSession`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Preload``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSession``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Preload', 'GetSession', 2,
                             **params)

    def ss_recording_mount_wizard_save(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Save`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.Mount.Wizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Save``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.Mount.Wizard', 'Save', 1,
                             **params)

    def ss_recording_mount_wizard_backupenum(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``BackupEnum`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.Mount.Wizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BackupEnum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.Mount.Wizard', 'BackupEnum', 1,
                             **params)

    def ss_recording_reindex_start(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``Start`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.Reindex``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Start``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.Reindex', 'Start', 1,
                             **params)

    def ss_recording_reindex_stop(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Stop`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.Reindex``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Stop``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.Reindex', 'Stop', 1,
                             **params)

    def ss_recording_sharerecording_enableshare(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Call ``EnableShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.ShareRecording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnableShare``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.ShareRecording', 'EnableShare', 1,
                             **params)

    def ss_recording_sharerecording_download(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``Download`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.ShareRecording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Download``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.ShareRecording', 'Download', 1,
                             **params)

    def ss_recording_sharerecording_play(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``Play`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.ShareRecording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Play``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.ShareRecording', 'Play', 1,
                             **params)

    def ss_recording_sharerecording_playhtmlembedded(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Call ``PlayHtmlEmbedded`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Recording.ShareRecording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PlayHtmlEmbedded``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.ShareRecording', 'PlayHtmlEmbedded', 1,
                             **params)

    def ss_recordingpicker_enuminterval(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``EnumInterval`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.RecordingPicker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumInterval``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.RecordingPicker', 'EnumInterval', 1,
                             **params)

    def ss_recordingpicker_recordpartialinfo(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``RecordPartialInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.RecordingPicker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``RecordPartialInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.RecordingPicker', 'RecordPartialInfo', 1,
                             **params)

    def ss_recordingpicker_searchavaidate(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``SearchAvaiDate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.RecordingPicker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SearchAvaiDate``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.RecordingPicker', 'SearchAvaiDate', 1,
                             **params)

    def ss_recordingpicker_searchlatestdate(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``SearchLatestDate`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.RecordingPicker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SearchLatestDate``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.RecordingPicker', 'SearchLatestDate', 1,
                             **params)

    def ss_recordingpicker_instantsearch(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``InstantSearch`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.RecordingPicker``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``InstantSearch``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.RecordingPicker', 'InstantSearch', 1,
                             **params)

    def ss_reportcenter_camerareport(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CameraReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ReportCenter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CameraReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ReportCenter', 'CameraReport', 1,
                             **params)

    def ss_reportcenter_camerastorage(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``CameraStorage`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ReportCenter``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CameraStorage``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ReportCenter', 'CameraStorage', 1,
                             **params)

    def ss_share_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'List', 1,
                             **params)

    def ss_share_listrecshare(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``ListRecShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListRecShare``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'ListRecShare', 1,
                             **params)

    def ss_share_createrecshare(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``CreateRecShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CreateRecShare``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'CreateRecShare', 1,
                             **params)

    def ss_share_delrecshare(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``DelRecShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DelRecShare``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'DelRecShare', 1,
                             **params)

    def ss_share_editrecshare(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``EditRecShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EditRecShare``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'EditRecShare', 1,
                             **params)

    def ss_share_listusingcam(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``ListUsingCam`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListUsingCam``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'ListUsingCam', 1,
                             **params)

    def ss_share_checkstoragemigrating(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``CheckStorageMigrating`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckStorageMigrating``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'CheckStorageMigrating', 1,
                             **params)

    def ss_share_listmountedfolder(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``ListMountedFolder`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListMountedFolder``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'ListMountedFolder', 1,
                             **params)

    def ss_share_createremoterecshare(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``CreateRemoteRecShare`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CreateRemoteRecShare``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'CreateRemoteRecShare', 1,
                             **params)

    def ss_share_reconnetremotemount(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``ReconnetRemoteMount`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ReconnetRemoteMount``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'ReconnetRemoteMount', 1,
                             **params)

    def ss_share_decryptbyfile(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``DecryptByFile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DecryptByFile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'DecryptByFile', 1,
                             **params)

    def ss_share_listshareusage(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``ListShareUsage`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListShareUsage``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'ListShareUsage', 1,
                             **params)

    def ss_share_checksharepriv(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``CheckSharePriv`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckSharePriv``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'CheckSharePriv', 1,
                             **params)

    def ss_share_setsharepriv(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``SetSharePriv`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Share``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSharePriv``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Share', 'SetSharePriv', 1,
                             **params)

    def ss_sort_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Call ``Set`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Sort``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Set``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Sort', 'Set', 1,
                             **params)

    def ss_stream_videostreaming_stream(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Stream`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Stream.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Stream``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Stream.VideoStreaming', 'Stream', 1,
                             **params)

    def ss_stream_videostreaming_open(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Open`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Stream.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Open``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Stream.VideoStreaming', 'Open', 1,
                             **params)

    def ss_stream_videostreaming_close(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Close`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Stream.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Close``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Stream.VideoStreaming', 'Close', 1,
                             **params)

    def ss_stream_videostreaming_query(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``Query`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Stream.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Query``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Stream.VideoStreaming', 'Query', 1,
                             **params)

    def ss_system_reboot(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``Reboot`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Reboot``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'Reboot', 1,
                             **params)

    def ss_system_shutdown(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Shutdown`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Shutdown``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'Shutdown', 1,
                             **params)

    def ss_system_network(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Network`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Network``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'Network', 1,
                             **params)

    def ss_system_info(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Call ``Info`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Info``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'Info', 1,
                             **params)

    def ss_system_timeget(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``TimeGet`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TimeGet``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'TimeGet', 1,
                             **params)

    def ss_system_timeset(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``TimeSet`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TimeSet``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'TimeSet', 1,
                             **params)

    def ss_system_syncntp(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``SyncNtp`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SyncNtp``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'SyncNtp', 1,
                             **params)

    def ss_system_getfirmwareinfo(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``GetFirmwareInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetFirmwareInfo``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'GetFirmwareInfo', 1,
                             **params)

    def ss_system_checkupgradeenv(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``CheckUpgradeEnv`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckUpgradeEnv``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'CheckUpgradeEnv', 1,
                             **params)

    def ss_system_upgrade(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``Upgrade`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Upgrade``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'Upgrade', 1,
                             **params)

    def ss_system_getupgradeprogress(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``GetUpgradeProgress`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetUpgradeProgress``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'GetUpgradeProgress', 1,
                             **params)

    def ss_system_autoupdateenable(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``AutoUpdateEnable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``AutoUpdateEnable``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'AutoUpdateEnable', 1,
                             **params)

    def ss_system_autoupdatedisable(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``AutoUpdateDisable`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``AutoUpdateDisable``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'AutoUpdateDisable', 1,
                             **params)

    def ss_system_systemlanguage(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``SystemLanguage`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SystemLanguage``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'SystemLanguage', 1,
                             **params)

    def ss_system_gettlsprofile(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetTlsProfile`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetTlsProfile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'GetTlsProfile', 1,
                             **params)

    def ss_system_beeppause(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``BeepPause`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BeepPause``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'BeepPause', 1,
                             **params)

    def ss_system_getbeepstatus(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetBeepStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetBeepStatus``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'GetBeepStatus', 1,
                             **params)

    def ss_system_setwatermarkdata(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``SetWatermarkData`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetWatermarkData``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'SetWatermarkData', 1,
                             **params)

    def ss_system_setrecordencryptkey(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``SetRecordEncryptKey`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetRecordEncryptKey``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'SetRecordEncryptKey', 1,
                             **params)

    def ss_system_disablerecordencryptkey(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``DisableRecordEncryptKey`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DisableRecordEncryptKey``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'DisableRecordEncryptKey', 1,
                             **params)

    def ss_system_forcechangerecordencryptkey(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Call ``ForceChangeRecordEncryptKey`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ForceChangeRecordEncryptKey``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'ForceChangeRecordEncryptKey', 1,
                             **params)

    def ss_system_verifyrecordencryptkey(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``VerifyRecordEncryptKey`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``VerifyRecordEncryptKey``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'VerifyRecordEncryptKey', 1,
                             **params)

    def ss_system_exportrecordencryptkey(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``ExportRecordEncryptKey`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.System``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ExportRecordEncryptKey``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.System', 'ExportRecordEncryptKey', 1,
                             **params)

    def ss_taskqueue_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TaskQueue``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TaskQueue', 'List', 1,
                             **params)

    def ss_taskqueue_clear(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Call ``Clear`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TaskQueue``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Clear``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TaskQueue', 'Clear', 1,
                             **params)

    def ss_taskqueue_getsetting(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TaskQueue``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TaskQueue', 'GetSetting', 1,
                             **params)

    def ss_taskqueue_setsetting(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``SetSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TaskQueue``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TaskQueue', 'SetSetting', 1,
                             **params)

    def ss_taskqueue_longpolling(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``LongPolling`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TaskQueue``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LongPolling``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TaskQueue', 'LongPolling', 1,
                             **params)

    def ss_thirdparty_bookmark_create(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Create`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Create``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Bookmark', 'Create', 1,
                             **params)

    def ss_thirdparty_bookmark_list(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Bookmark', 'List', 1,
                             **params)

    def ss_thirdparty_bookmark_downloadrecording(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``DownloadRecording`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadRecording``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Bookmark', 'DownloadRecording', 1,
                             **params)

    def ss_thirdparty_bookmark_edit(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Bookmark', 'Edit', 1,
                             **params)

    def ss_thirdparty_bookmark_delete(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Bookmark', 'Delete', 1,
                             **params)

    def ss_thirdparty_camera_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'List', 1,
                             **params)

    def ss_thirdparty_camera_edit(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'Edit', 1,
                             **params)

    def ss_thirdparty_camera_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Get`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Get``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'Get', 1,
                             **params)

    def ss_thirdparty_camera_ptzcontrol(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``PTZControl`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PTZControl``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'PTZControl', 1,
                             **params)

    def ss_thirdparty_camera_presetcontrol(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``PresetControl`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PresetControl``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'PresetControl', 1,
                             **params)

    def ss_thirdparty_camera_docontrol(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``DOControl`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DOControl``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'DOControl', 1,
                             **params)

    def ss_thirdparty_camera_audioout(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``AudioOut`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``AudioOut``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Camera', 'AudioOut', 1,
                             **params)

    def ss_thirdparty_emap_changelocation(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``ChangeLocation`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Emap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ChangeLocation``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Emap', 'ChangeLocation', 1,
                             **params)

    def ss_thirdparty_license_add(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Add`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.License``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Add``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.License', 'Add', 1,
                             **params)

    def ss_thirdparty_license_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.License``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.License', 'Delete', 1,
                             **params)

    def ss_thirdparty_licenseplate_database_create(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``Create`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Create``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database', 'Create', 1,
                             **params)

    def ss_thirdparty_licenseplate_database_list(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database', 'List', 1,
                             **params)

    def ss_thirdparty_licenseplate_database_edit(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``Edit`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Edit``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database', 'Edit', 1,
                             **params)

    def ss_thirdparty_licenseplate_database_delete(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Database', 'Delete', 1,
                             **params)

    def ss_thirdparty_licenseplate_event_listevent(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``ListEvent`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListEvent``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event', 'ListEvent', 1,
                             **params)

    def ss_thirdparty_licenseplate_event_downloadrecording(self,
                                                           **params: object,
                                                           ) -> dict[str, object] | str:
        """
        Call ``DownloadRecording`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadRecording``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event', 'DownloadRecording', 1,
                             **params)

    def ss_thirdparty_licenseplate_event_downloadreport(self,
                                                        **params: object,
                                                        ) -> dict[str, object] | str:
        """
        Call ``DownloadReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.LicensePlate.Event', 'DownloadReport', 1,
                             **params)

    def ss_thirdparty_peoplecounting_downloadreport(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Call ``DownloadReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.PeopleCounting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.PeopleCounting', 'DownloadReport', 1,
                             **params)

    def ss_thirdparty_peoplevehicle_list(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.PeopleVehicle``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.PeopleVehicle', 'List', 1,
                             **params)

    def ss_thirdparty_peoplevehicle_downloadrecording(self,
                                                      **params: object,
                                                      ) -> dict[str, object] | str:
        """
        Call ``DownloadRecording`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.PeopleVehicle``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadRecording``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.PeopleVehicle', 'DownloadRecording', 1,
                             **params)

    def ss_thirdparty_recording_download(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``Download`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Download``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Recording', 'Download', 1,
                             **params)

    def ss_thirdparty_recording_downloadsnapshot(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``DownloadSnapshot`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadSnapshot``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.Recording', 'DownloadSnapshot', 1,
                             **params)

    def ss_thirdparty_snapshot_download(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Download`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.SnapShot``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Download``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.SnapShot', 'Download', 1,
                             **params)

    def ss_thirdparty_snapshot_take(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Take`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.SnapShot``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Take``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.SnapShot', 'Take', 1,
                             **params)

    def ss_thirdparty_synocamcounting_listresult(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Call ``ListResult`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.SynocamCounting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListResult``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.SynocamCounting', 'ListResult', 1,
                             **params)

    def ss_thirdparty_synocamcounting_downloadreport(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Call ``DownloadReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.SynocamCounting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.SynocamCounting', 'DownloadReport', 1,
                             **params)

    def ss_thirdparty_unknownfacegrouping_downloadreport(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        Call ``DownloadReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.UnknownFaceGrouping``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DownloadReport``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.UnknownFaceGrouping', 'DownloadReport', 1,
                             **params)

    def ss_thirdparty_unknownfacegrouping_dumpunknownface(self,
                                                          **params: object,
                                                          ) -> dict[str, object] | str:
        """
        Call ``DumpUnknownFace`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.ThirdParty.UnknownFaceGrouping``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DumpUnknownFace``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ThirdParty.UnknownFaceGrouping', 'DumpUnknownFace', 1,
                             **params)

    def ss_timelapse_savetask(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``SaveTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'SaveTask', 1,
                             **params)

    def ss_timelapse_listtask(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``ListTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'ListTask', 1,
                             **params)

    def ss_timelapse_deletetask(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``DeleteTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'DeleteTask', 1,
                             **params)

    def ss_timelapse_enabletask(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``EnableTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnableTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'EnableTask', 1,
                             **params)

    def ss_timelapse_disabletask(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``DisableTask`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DisableTask``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'DisableTask', 1,
                             **params)

    def ss_timelapse_testrecordingexist(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``TestRecordingExist`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestRecordingExist``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse', 'TestRecordingExist', 1,
                             **params)

    def ss_timelapse_recording_list(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'List', 1,
                             **params)

    def ss_timelapse_recording_countbycategory(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Call ``CountByCategory`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CountByCategory``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'CountByCategory', 1,
                             **params)

    def ss_timelapse_recording_lock(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``Lock`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Lock``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'Lock', 1,
                             **params)

    def ss_timelapse_recording_unlock(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Unlock`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Unlock``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'Unlock', 1,
                             **params)

    def ss_timelapse_recording_delete(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``Delete`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Delete``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'Delete', 1,
                             **params)

    def ss_timelapse_recording_lockfilter(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``LockFilter`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LockFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'LockFilter', 1,
                             **params)

    def ss_timelapse_recording_unlockfilter(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``UnlockFilter`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UnlockFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'UnlockFilter', 1,
                             **params)

    def ss_timelapse_recording_deletefilter(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``DeleteFilter`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteFilter``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'DeleteFilter', 1,
                             **params)

    def ss_timelapse_recording_deleteall(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``DeleteAll`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteAll``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'DeleteAll', 1,
                             **params)

    def ss_timelapse_recording_eventflushheader(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Call ``EventFlushHeader`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.TimeLapse.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EventFlushHeader``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.TimeLapse.Recording', 'EventFlushHeader', 1,
                             **params)

    def ss_userprivilege_enum(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``Enum`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enum``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Enum', 2,
                             **params)

    def ss_userprivilege_loadprofile(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``LoadProfile`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadProfile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'LoadProfile', 2,
                             **params)

    def ss_userprivilege_loadoptions(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``LoadOptions`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadOptions``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'LoadOptions', 2,
                             **params)

    def ss_userprivilege_detail(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Detail`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Detail``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Detail', 2,
                             **params)

    def ss_userprivilege_checkusername(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``CheckUsername`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckUsername``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CheckUsername', 2,
                             **params)

    def ss_userprivilege_checkpwdrules(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``CheckPwdrules`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckPwdrules``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CheckPwdrules', 2,
                             **params)

    def ss_userprivilege_checkuserexist(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``CheckUserExist`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckUserExist``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CheckUserExist', 2,
                             **params)

    def ss_userprivilege_saveoptions(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``SaveOptions`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveOptions``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'SaveOptions', 3,
                             **params)

    def ss_userprivilege_cancel(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Cancel`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Cancel``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Cancel', 3,
                             **params)

    def ss_userprivilege_deleteprofile(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``DeleteProfile`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteProfile``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'DeleteProfile', 3,
                             **params)

    def ss_userprivilege_edituser(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``EditUser`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EditUser``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'EditUser', 3,
                             **params)

    def ss_userprivilege_editprivilege(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``EditPrivilege`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EditPrivilege``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'EditPrivilege', 3,
                             **params)

    def ss_userprivilege_enable(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Enable`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Enable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Enable', 3,
                             **params)

    def ss_userprivilege_disable(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Disable`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Disable``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Disable', 3,
                             **params)

    def ss_userprivilege_deleteuser(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``DeleteUser`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteUser``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'DeleteUser', 3,
                             **params)

    def ss_userprivilege_createuser(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``CreateUser`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CreateUser``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CreateUser', 3,
                             **params)

    def ss_userprivilege_saveviewmode(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``SaveViewMode`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveViewMode``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'SaveViewMode', 3,
                             **params)

    def ss_userprivilege_checkhomeenable(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``CheckHomeEnable`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckHomeEnable``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CheckHomeEnable', 2,
                             **params)

    def ss_userprivilege_download(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``Download`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Download``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'Download', 3,
                             **params)

    def ss_userprivilege_setremindquickconnecttunnel(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Call ``SetRemindQuickConnectTunnel`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetRemindQuickConnectTunnel``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'SetRemindQuickConnectTunnel', 3,
                             **params)

    def ss_userprivilege_updatedomain(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``UpdateDomain`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``UpdateDomain``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'UpdateDomain', 3,
                             **params)

    def ss_userprivilege_deletegroup(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``DeleteGroup`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``DeleteGroup``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'DeleteGroup', 3,
                             **params)

    def ss_userprivilege_savegroup(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``SaveGroup`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SaveGroup``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'SaveGroup', 3,
                             **params)

    def ss_userprivilege_checkgroupexist(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``CheckGroupExist`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckGroupExist``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'CheckGroupExist', 2,
                             **params)

    def ss_userprivilege_setadvsettings(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``SetAdvSettings`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``SetAdvSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'SetAdvSettings', 3,
                             **params)

    def ss_userprivilege_getadvsettings(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``GetAdvSettings`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.UserPrivilege``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetAdvSettings``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.UserPrivilege', 'GetAdvSettings', 2,
                             **params)

    def ss_videostreaming_stream(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``Stream`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Stream``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.VideoStreaming', 'Stream', 1,
                             **params)

    def ss_videostreaming_query(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``Query`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.VideoStreaming``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Query``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.VideoStreaming', 'Query', 1,
                             **params)

    def ss_webhook_generatetoken(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GenerateToken`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GenerateToken``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Webhook', 'GenerateToken', 1,
                             **params)

    def ss_webhook_checktokenexist(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``CheckTokenExist`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckTokenExist``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Webhook', 'CheckTokenExist', 1,
                             **params)

    def ss_webhook_incoming(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``Incoming`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Incoming``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Webhook', 'Incoming', 1,
                             **params)

    def ss_webhook_getthumbnail(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetThumbnail`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Webhook``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetThumbnail``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Webhook', 'GetThumbnail', 1,
                             **params)

    def ss_actionrule_getsampleingredient(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetSampleIngredient`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.ActionRule``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetSampleIngredient``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ActionRule', 'GetSampleIngredient', 3,
                             **params)

    def ss_actionrule_listviewertriggerrule(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Call ``ListViewerTriggerRule`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.ActionRule``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListViewerTriggerRule``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.ActionRule', 'ListViewerTriggerRule', 3,
                             **params)

    def ss_alert_setting_getadvsetting(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``GetAdvSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Alert.Setting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetAdvSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Alert.Setting', 'GetAdvSetting', 1,
                             **params)

    def ss_alert_setting_getcamextsetting(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``GetCamExtSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Alert.Setting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCamExtSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Alert.Setting', 'GetCamExtSetting', 1,
                             **params)

    def ss_alert_setting_getcamsetting(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``GetCamSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Alert.Setting``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCamSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Alert.Setting', 'GetCamSetting', 1,
                             **params)

    def ss_cms_getupgradestatus(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Call ``GetUpgradeStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetUpgradeStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS', 'GetUpgradeStatus', 1,
                             **params)

    def ss_cms_getdsstatus_testhostds(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``TestHostDs`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.GetDsStatus``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestHostDs``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.GetDsStatus', 'TestHostDs', 1,
                             **params)

    def ss_cms_slavedslist_checkcms(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Call ``CheckCMS`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.CMS.SlavedsList``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckCMS``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.CMS.SlavedsList', 'CheckCMS', 1,
                             **params)

    def ss_camera_enumfilterdata(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``EnumFilterData`` on Surveillance Station.

        Version 8 of ``SYNO.SurveillanceStation.Camera``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumFilterData``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera', 'EnumFilterData', 8,
                             **params)

    def ss_camera_wizard_checksdcardsize(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Call ``CheckSDCardSize`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Camera.Wizard``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckSDCardSize``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Camera.Wizard', 'CheckSDCardSize', 1,
                             **params)

    def ss_emap_getcommonsetting(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GetCommonSetting`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Emap``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCommonSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Emap', 'GetCommonSetting', 2,
                             **params)

    def ss_eventcenter_event_capability(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``Capability`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.EventCenter.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``Capability``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.EventCenter.Event', 'Capability', 1,
                             **params)

    def ss_face_loaddeeplearningmodel(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``LoadDeepLearningModel`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Face``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadDeepLearningModel``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Face', 'LoadDeepLearningModel', 1,
                             **params)

    def ss_hybrid_getlogininfo(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``GetLoginInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Hybrid``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLoginInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Hybrid', 'GetLoginInfo', 1,
                             **params)

    def ss_iomodule_enumlog(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Call ``EnumLog`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IOModule``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``EnumLog``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IOModule', 'EnumLog', 1,
                             **params)

    def ss_iomodule_getarchivesetting(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Call ``GetArchiveSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IOModule``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetArchiveSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IOModule', 'GetArchiveSetting', 1,
                             **params)

    def ss_iva_getpplcnt(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``GetPplCnt`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetPplCnt``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA', 'GetPplCnt', 1,
                             **params)

    def ss_iva_listcountingsetting(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Call ``ListCountingSetting`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListCountingSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA', 'ListCountingSetting', 1,
                             **params)

    def ss_iva_report_getcountingreport(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``GetCountingReport`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.IVA.Report``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCountingReport``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.IVA.Report', 'GetCountingReport', 1,
                             **params)

    def ss_info_getlogininfo(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``GetLoginInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Info``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLoginInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info', 'GetLoginInfo', 1,
                             **params)

    def ss_info_loadrestrictconnection(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``LoadRestrictConnection`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Info``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``LoadRestrictConnection``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Info', 'LoadRestrictConnection', 1,
                             **params)

    def ss_license_batcheckquota(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``BatCheckQuota`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.License``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatCheckQuota``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.License', 'BatCheckQuota', 1,
                             **params)

    def ss_license_testactivation(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``TestActivation`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.License``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``TestActivation``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.License', 'TestActivation', 1,
                             **params)

    def ss_log_batsetsetting(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``BatSetSetting`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``BatSetSetting``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'BatSetSetting', 3,
                             **params)

    def ss_log_checkdownloadeventlogalive(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Call ``CheckDownLoadEventlogAlive`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckDownLoadEventlogAlive``, or a string with
            error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'CheckDownLoadEventlogAlive', 1,
                             **params)

    def ss_log_checkdownloadlogalive(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``CheckDownLoadLogAlive`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckDownLoadLogAlive``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'CheckDownLoadLogAlive', 1,
                             **params)

    def ss_log_checklogvalid(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``CheckLogValid`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``CheckLogValid``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'CheckLogValid', 3,
                             **params)

    def ss_log_getarchivesetting(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GetArchiveSetting`` on Surveillance Station.

        Version 3 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetArchiveSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'GetArchiveSetting', 3,
                             **params)

    def ss_log_listevent(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Call ``ListEvent`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListEvent``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Log', 'ListEvent', 1,
                             **params)

    def ss_notification_getnotiservicestatus(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Call ``GetNotiServiceStatus`` on Surveillance Station.

        Version 8 of ``SYNO.SurveillanceStation.Notification``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetNotiServiceStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Notification', 'GetNotiServiceStatus', 8,
                             **params)

    def ss_recording_getlabelsetting(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Call ``GetLabelSetting`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetLabelSetting``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording', 'GetLabelSetting', 5,
                             **params)

    def ss_recording_getthumbnail(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``GetThumbnail`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetThumbnail``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording', 'GetThumbnail', 5,
                             **params)

    def ss_recording_playergetprogress(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Call ``PlayerGetProgress`` on Surveillance Station.

        Version 5 of ``SYNO.SurveillanceStation.Recording``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``PlayerGetProgress``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording', 'PlayerGetProgress', 5,
                             **params)

    def ss_recording_bookmark_listbookmark(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Call ``ListBookmark`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Recording.Bookmark``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``ListBookmark``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Recording.Bookmark', 'ListBookmark', 2,
                             **params)

    def ss_switch_devices_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Switch.Devices``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Switch.Devices', 'List', 1,
                             **params)

    def ss_switch_event_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Switch.Event``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Switch.Event', 'List', 1,
                             **params)

    def ss_switch_search_getinfo(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Call ``GetInfo`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Switch.Search``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetInfo``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Switch.Search', 'GetInfo', 1,
                             **params)

    def ss_switch_switch_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Switch.Switch``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Switch.Switch', 'List', 1,
                             **params)

    def ss_switch_switch_log_list(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``List`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Switch.Switch.Log``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``List``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Switch.Switch.Log', 'List', 1,
                             **params)

    def ss_transactions_transaction_getadvancedconf(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Call ``GetAdvancedConf`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.Transactions.Transaction``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetAdvancedConf``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Transactions.Transaction', 'GetAdvancedConf', 1,
                             **params)

    def ss_transactions_transaction_getarchiveconf(self,
                                                   **params: object,
                                                   ) -> dict[str, object] | str:
        """
        Call ``GetArchiveConf`` on Surveillance Station.

        Version 2 of ``SYNO.SurveillanceStation.Transactions.Transaction``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetArchiveConf``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.Transactions.Transaction', 'GetArchiveConf', 2,
                             **params)

    def ss_vlm_caption_getcaption(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Call ``GetCaption`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.VLM.Caption``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetCaption``, or a string with error details.
        """
        return self._ss_call('SYNO.SurveillanceStation.VLM.Caption', 'GetCaption', 1,
                             **params)

    def ss_youtubelive_getconnectstatus(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Call ``GetConnectStatus`` on Surveillance Station.

        Version 1 of ``SYNO.SurveillanceStation.YoutubeLive``.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from ``GetConnectStatus``, or a string with error
            details.
        """
        return self._ss_call('SYNO.SurveillanceStation.YoutubeLive', 'GetConnectStatus', 1,
                             **params)
