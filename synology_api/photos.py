"""
Photos API wrapper for Synology DSM.

This module provides a class to interact with the Synology Photos API.
"""

from __future__ import annotations
from typing import Optional, Any
from . import base_api
import json


class Photos(base_api.BaseApi):
    """
    Interface for Synology Photos API.

    Provides methods to interact with Photos features such as retrieving user info,
    folders, albums, sharing, and items.

    Parameters
    ----------
    ip_address : str
        The IP address or hostname of the Synology NAS.
    port : str
        The port number to connect to.
    username : str
        The username for authentication.
    password : str
        The password for authentication.
    secure : bool, optional
        Whether to use HTTPS. Default is False.
    cert_verify : bool, optional
        Whether to verify SSL certificates. Default is False.
    dsm_version : int, optional
        DSM version. Default is 7.
    debug : bool, optional
        Enable debug output. Default is True.
    otp_code : str, optional
        One-time password for 2FA, if required.
    device_id : str, optional
        Device ID for the session.
    device_name : str, optional
        Device name for the session.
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
                 quickconnect_id: Optional[str] = None
                 ) -> None:
        """
        Initialize the Photos API interface.

        Parameters
        ----------
        ip_address : str
            The IP address or hostname of the Synology NAS.
        port : str
            The port number to connect to.
        username : str
            The username for authentication.
        password : str
            The password for authentication.
        secure : bool, optional
            Whether to use HTTPS. Default is False.
        cert_verify : bool, optional
            Whether to verify SSL certificates. Default is False.
        dsm_version : int, optional
            DSM version. Default is 7.
        debug : bool, optional
            Enable debug output. Default is True.
        otp_code : str, optional
            One-time password for 2FA, if required.
        device_id : str, optional
            Device ID for the session.
        device_name : str, optional
            Device name for the session.
        quickconnect_id : str, optional
            QuickConnect ID for relay-based access. When provided, `ip_address`
            and `port` are not required.
        """

        super(Photos, self).__init__(ip_address, port, username, password, secure, cert_verify,
                                     dsm_version, debug, otp_code, device_id, device_name, 'Foto',
                                     quickconnect_id=quickconnect_id)

        self.session.get_api_list('Foto')

        self.request_data: Any = self.session.request_data
        self.photos_list: Any = self.session.app_api_list
        self.base_url: str = self.session.base_url

        self._userinfo: Any = None

    def get_userinfo(self) -> Any:
        """
        Retrieve user information for the current session.

        Returns
        -------
        Any
            The user information data.
        """
        if self._userinfo is not None:
            return self._userinfo

        api_name = 'SYNO.Foto.UserInfo'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'me'}
        self._userinfo = self.request_data(api_name, api_path, req_param)

        return self._userinfo

    def get_folder(self, folder_id: int = 0) -> dict[str, object] | str:
        """
        Retrieve information about a specific folder.

        Parameters
        ----------
        folder_id : int, optional
            The ID of the folder. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The information about a specific folder under ``data``
            (``folder``).
        """
        api_name = 'SYNO.Foto.Browse.Folder'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'get', 'id': folder_id}

        return self.request_data(api_name, api_path, req_param)

    def list_folders(self,
                     folder_id: int = 0,
                     limit: int = 1000,
                     offset: int = 0,
                     additional: str | list[str] = None
                     ) -> dict[str, object] | str:
        """
        List folders in Personal Space.

        Parameters
        ----------
        folder_id : int, optional
            The parent folder ID. Default is 0.
        limit : int, optional
            Maximum number of folders to return. Default is 1000.
        offset : int, optional
            Number of folders to skip. Default is 0.
        additional : str or list of str, optional
            Additional fields to include.

        Returns
        -------
        dict[str, object] or str
            The folders in Personal Space under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Folder'
        return self._list_folders(folder_id, limit, offset, additional, api_name)

    def list_teams_folders(self,
                           folder_id: int = 0,
                           limit: int = 2000,
                           offset: int = 0,
                           additional: Optional[str | list[str]] = None
                           ) -> dict[str, object] | str:
        """
        List folders in Team Space.

        Parameters
        ----------
        folder_id : int, optional
            The parent folder ID. Default is 0.
        limit : int, optional
            Maximum number of folders to return. Default is 2000.
        offset : int, optional
            Number of folders to skip. Default is 0.
        additional : str or list of str, optional
            Additional fields to include.

        Returns
        -------
        dict[str, object] or str
            The folders in Team Space.
        """
        api_name = 'SYNO.FotoTeam.Browse.Folder'
        return self._list_folders(folder_id, limit, offset, additional, api_name)

    def _list_folders(self, folder_id: int, limit: int, offset: int, additional: Optional[str | list[str]],
                      api_name: str) -> Any:
        """
        Internal method to list folders.

        Parameters
        ----------
        folder_id : int
            The parent folder ID.
        limit : int
            Maximum number of folders to return.
        offset : int
            Number of folders to skip.
        additional : str or list of str, optional
            Additional fields to include.
        api_name : str
            API name to use.

        Returns
        -------
        Any
            The result of the internal helper to list folders.
        """
        if additional is None:
            additional = []
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'id': folder_id, 'limit': limit, 'offset': offset,
                     'additional': json.dumps(additional)}

        return self.request_data(api_name, api_path, req_param)

    def count_folders(self, folder_id: int = 0) -> dict[str, object] | str:
        """
        Count folders in Personal Space.

        Parameters
        ----------
        folder_id : int, optional
            The parent folder ID. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The number of folders in Personal Space under ``data`` (``count``).
        """
        api_name = 'SYNO.Foto.Browse.Folder'
        return self._count_folders(folder_id, api_name)

    def count_team_folders(self, folder_id: int = 0) -> dict[str, object] | str:
        """
        Count folders in Team Space.

        Parameters
        ----------
        folder_id : int, optional
            The parent folder ID. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The number of folders in Team Space.
        """
        api_name = 'SYNO.FotoTeam.Browse.Folder'
        return self._count_folders(folder_id, api_name)

    def _count_folders(self, folder_id: int, api_name: str) -> Any:
        """
        Internal method to count folders.

        Parameters
        ----------
        folder_id : int
            The parent folder ID.
        api_name : str
            API name to use.

        Returns
        -------
        Any
            The result of the internal helper to count folders.
        """
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'count', 'id': folder_id}

        return self.request_data(api_name, api_path, req_param)

    def lookup_folder(self, path: str) -> dict[str, object] | str:
        """
        Lookup a folder by path in Personal Space.

        Parameters
        ----------
        path : str
            The folder path.

        Returns
        -------
        dict[str, object] or str
            The folder information or None if not found.
        """
        return self._lookup_folder(path, 'SYNO.Foto.Browse.Folder', 'SYNO.Foto.Browse.Folder')

    def lookup_team_folder(self, path: str) -> dict[str, object] | str:
        """
        Lookup a folder by path in Team Space.

        Parameters
        ----------
        path : str
            The folder path.

        Returns
        -------
        dict[str, object] or str
            The folder information or None if not found.
        """
        return self._lookup_folder(path, 'SYNO.FotoTeam.Browse.Folder', 'SYNO.FotoTeam.Browse.Folder')

    def _lookup_folder(self, path: str, api_name_count: str, api_name_list: str) -> Optional[dict[str, object]]:
        """
        Internal method to lookup a folder by path.

        Parameters
        ----------
        path : str
            The folder path.
        api_name_count : str
            API name for counting folders.
        api_name_list : str
            API name for listing folders.

        Returns
        -------
        dict[str, object] or None
            The folder information or None if not found.
        """
        parent = 0
        found_path = ''
        folder = ''
        for part in path.strip('/').split('/'):
            count_response = self._count_folders(parent, api_name_count)
            if not count_response['success']:
                return
            count = count_response['data']['count']
            for offset in range(0, count, 1000):
                folders_response = self._list_folders(parent, limit=1000, offset=offset, additional=None,
                                                      api_name=api_name_list)
                if not folders_response['success']:
                    return
                folder = next(filter(lambda elem: elem['name'] == '%s/%s' % (found_path, part),
                                     folders_response['data']['list']), None)
                if folder:
                    parent = folder['id']
                    found_path = folder['name']
                    break
            else:
                return
        return folder

    def get_album(self, album_id: str | int | list[str] | list[int], additional: Optional[str | list[str]] = None) -> dict[str, object] | str:
        """
        Retrieve information about a specific album.

        Parameters
        ----------
        album_id : str
            The album ID.
        additional : str or list of str, optional
            Additional fields to include.

        Returns
        -------
        dict[str, object] or str
            The information about a specific album.
        """
        if not isinstance(album_id, list):
            album_id = [int(album_id)]
        else:
            album_id = [int(x) for x in album_id]
        if additional is None:
            additional = []
        api_name = 'SYNO.Foto.Browse.Album'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get', 'id': json.dumps(album_id),
                     'additional': json.dumps(additional)}

        return self.request_data(api_name, api_path, req_param)

    def list_albums(self, offset: int = 0, limit: int = 100) -> dict[str, object] | str:
        """
        List albums.

        Parameters
        ----------
        offset : int, optional
            Number of albums to skip. Default is 0.
        limit : int, optional
            Maximum number of albums to return. Default is 100.

        Returns
        -------
        dict[str, object] or str
            The albums under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Album'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'list', 'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    def suggest_condition(self,
                          keyword: str,
                          condition: Optional[list[str]] = None,
                          user_id: Optional[str] = None
                          ) -> dict[str, object] | str:
        """
        Suggest album conditions based on a keyword.

        Parameters
        ----------
        keyword : str
            The keyword to suggest conditions for.
        condition : list of str, optional
            List of conditions to use. Default is ['general_tag'].
        user_id : str, optional
            User ID to use. If None, uses the current user.

        Returns
        -------
        dict[str, object] or str
            The suggest result for the album conditions based on a keyword.
        """
        if condition is None:
            condition = ['general_tag']
        if user_id is None:
            user_id = self.get_userinfo()['data']['id']

        api_name = 'SYNO.Foto.Browse.ConditionAlbum'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'suggest', 'user_id': user_id, 'keyword': keyword,
                     'condition': json.dumps(condition)}

        return self.request_data(api_name, api_path, req_param)

    def create_album(self, name: str, condition: list[str]) -> dict[str, object] | str:
        """
        Create a new album with the specified condition.

        Parameters
        ----------
        name : str
            The name of the album.
        condition : list of str
            The condition for the album.

        Returns
        -------
        dict[str, object] or str
            The create result for the new album with the specified condition.
        """
        api_name = 'SYNO.Foto.Browse.ConditionAlbum'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'create', 'name': '"'+name+'"',
                     'condition': json.dumps(condition)}

        return self.request_data(api_name, api_path, req_param)

    def delete_album(self, album_id: str | int | list[str] | list[int]) -> dict[str, object] | str:
        """
        Delete an album by ID.

        Parameters
        ----------
        album_id : str or int or list of str or int
            The album ID or list of album IDs.

        Returns
        -------
        dict[str, object] or str
            The delete result for the album by ID.
        """
        if not isinstance(album_id, list):
            album_id = [int(album_id)]
        else:
            album_id = [int(x) for x in album_id]
        api_name = 'SYNO.Foto.Browse.Album'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'delete', 'id': json.dumps(album_id)}

        return self.request_data(api_name, api_path, req_param)

    def create_normal_album(self, name: str, item_ids: list[int]) -> dict[str, object] | str:
        """
        Create a normal (manual) album with the specified items.

        Parameters
        ----------
        name : str
            The name of the album.
        item_ids : list of int
            List of item IDs to add to the album.

        Returns
        -------
        dict[str, object] or str
            The create result for the normal (manual) album with the specified
            items.
        """
        api_name = 'SYNO.Foto.Browse.NormalAlbum'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': 1, 'method': 'create',
                     'name': '"' + name + '"',
                     'item': json.dumps(item_ids)}

        return self.request_data(api_name, api_path, req_param)

    def rename_album(self, album_id: int, name: str) -> dict[str, object] | str:
        """
        Rename an album.

        Parameters
        ----------
        album_id : int
            The ID of the album to rename.
        name : str
            The new name for the album.

        Returns
        -------
        dict[str, object] or str
            The rename result for the album.
        """
        api_name = 'SYNO.Foto.Browse.Album'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': 1, 'method': 'set_name', 'id': album_id,
                     'name': name}

        return self.request_data(api_name, api_path, req_param)

    def get_normal_album(self, album_id: int) -> dict[str, object] | str:
        """
        Retrieve information about a normal (manual) album.

        Parameters
        ----------
        album_id : int
            The album ID.

        Returns
        -------
        dict[str, object] or str
            The information about a normal (manual) album.
        """
        api_name = 'SYNO.Foto.Browse.NormalAlbum'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'get', 'id': album_id}

        return self.request_data(api_name, api_path, req_param)

    def list_categories(self) -> dict[str, object] | str:
        """
        List photo categories (recently added, geocoding, general tag, video).

        Returns
        -------
        dict[str, object] or str
            The photo categories (recently added, geocoding, general tag,
            video) under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Category'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def list_concepts(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List AI-detected concepts (tags, objects, scenes).

        Parameters
        ----------
        offset : int, optional
            Number of concepts to skip. Default is 0.
        limit : int, optional
            Maximum number of concepts to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The AI-detected concepts (tags, objects, scenes) under ``data``
            (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Concept'
        return self._list_tags(api_name, offset, limit)

    def list_team_concepts(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List AI-detected concepts in Team Space.

        Parameters
        ----------
        offset : int, optional
            Number of concepts to skip. Default is 0.
        limit : int, optional
            Maximum number of concepts to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The AI-detected concepts in Team Space.
        """
        return self._list_tags('SYNO.FotoTeam.Browse.Concept', offset, limit)

    def count_concepts(self) -> dict[str, object] | str:
        """
        Count AI-detected concepts.

        Returns
        -------
        dict[str, object] or str
            The number of AI-detected concepts under ``data`` (``count``).
        """
        return self._count_tags('SYNO.Foto.Browse.Concept')

    def count_team_concepts(self) -> dict[str, object] | str:
        """
        Count AI-detected concepts in Team Space.

        Returns
        -------
        dict[str, object] or str
            The number of AI-detected concepts in Team Space.
        """
        return self._count_tags('SYNO.FotoTeam.Browse.Concept')

    def list_general_tags(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List general tags.

        Parameters
        ----------
        offset : int, optional
            Number of tags to skip. Default is 0.
        limit : int, optional
            Maximum number of tags to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The general tags under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.GeneralTag'
        return self._list_tags(api_name, offset, limit)

    def list_team_general_tags(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List general tags in Team Space.

        Parameters
        ----------
        offset : int, optional
            Number of tags to skip. Default is 0.
        limit : int, optional
            Maximum number of tags to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The general tags in Team Space.
        """
        return self._list_tags('SYNO.FotoTeam.Browse.GeneralTag', offset, limit)

    def count_general_tags(self) -> dict[str, object] | str:
        """
        Count general tags.

        Returns
        -------
        dict[str, object] or str
            The number of general tags under ``data`` (``count``).
        """
        return self._count_tags('SYNO.Foto.Browse.GeneralTag')

    def count_team_general_tags(self) -> dict[str, object] | str:
        """
        Count general tags in Team Space.

        Returns
        -------
        dict[str, object] or str
            The number of general tags in Team Space.
        """
        return self._count_tags('SYNO.FotoTeam.Browse.GeneralTag')

    def list_geocoding(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List geocoding locations from all photos.

        Parameters
        ----------
        offset : int, optional
            Number of locations to skip. Default is 0.
        limit : int, optional
            Maximum number of locations to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The geocoding locations from all photos under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Geocoding'
        return self._list_tags(api_name, offset, limit)

    def list_team_geocoding(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List geocoding locations in Team Space.

        Parameters
        ----------
        offset : int, optional
            Number of locations to skip. Default is 0.
        limit : int, optional
            Maximum number of locations to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The geocoding locations in Team Space.
        """
        return self._list_tags('SYNO.FotoTeam.Browse.Geocoding', offset, limit)

    def count_geocoding(self) -> dict[str, object] | str:
        """
        Count geocoding locations.

        Returns
        -------
        dict[str, object] or str
            The number of geocoding locations under ``data`` (``count``).
        """
        return self._count_tags('SYNO.Foto.Browse.Geocoding')

    def count_team_geocoding(self) -> dict[str, object] | str:
        """
        Count geocoding locations in Team Space.

        Returns
        -------
        dict[str, object] or str
            The number of geocoding locations in Team Space.
        """
        return self._count_tags('SYNO.FotoTeam.Browse.Geocoding')

    def list_persons(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List detected persons (face recognition).

        Parameters
        ----------
        offset : int, optional
            Number of persons to skip. Default is 0.
        limit : int, optional
            Maximum number of persons to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The detected persons (face recognition) under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.Person'
        return self._list_tags(api_name, offset, limit)

    def list_team_persons(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List detected persons in Team Space.

        Parameters
        ----------
        offset : int, optional
            Number of persons to skip. Default is 0.
        limit : int, optional
            Maximum number of persons to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The detected persons in Team Space.
        """
        return self._list_tags('SYNO.FotoTeam.Browse.Person', offset, limit)

    def count_persons(self) -> dict[str, object] | str:
        """
        Count detected persons.

        Returns
        -------
        dict[str, object] or str
            The number of detected persons under ``data`` (``count``).
        """
        return self._count_tags('SYNO.Foto.Browse.Person')

    def count_team_persons(self) -> dict[str, object] | str:
        """
        Count detected persons in Team Space.

        Returns
        -------
        dict[str, object] or str
            The number of detected persons in Team Space.
        """
        return self._count_tags('SYNO.FotoTeam.Browse.Person')

    def get_person(self, person_id: int) -> dict[str, object] | str:
        """
        Get information about a detected person.

        Parameters
        ----------
        person_id : int
            The person ID (from ``list_persons()``).

        Returns
        -------
        dict[str, object] or str
            The information about a detected person.
        """
        api_name = 'SYNO.Foto.Browse.Person'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': person_id}

        return self.request_data(api_name, api_path, req_param)

    def rename_person(self, person_id: int, name: str
                      ) -> dict[str, object] | str:
        """
        Rename a detected person.

        Parameters
        ----------
        person_id : int
            The person ID (from ``list_persons()``).
        name : str
            The new name for the person. Use ``'Unnamed'`` to clear.

        Returns
        -------
        dict[str, object] or str
            The rename result for the detected person.
        """
        api_name = 'SYNO.Foto.Browse.Person'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'id': person_id, 'name': name}

        return self.request_data(api_name, api_path, req_param)

    def list_items_by_person(self, person_id: int, offset: int = 0,
                             limit: int = 1000,
                             additional: Optional[list[str]] = None
                             ) -> dict[str, object] | str:
        """
        List photos of a specific person.

        Parameters
        ----------
        person_id : int
            The person ID (from ``list_persons()``).
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.
        additional : list of str, optional
            Additional fields to include (e.g., ``['thumbnail', 'person']``).

        Returns
        -------
        dict[str, object] or str
            The photos of a specific person.
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit,
                     'person_id': person_id}

        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def get_team_person(self, person_id: int) -> dict[str, object] | str:
        """
        Get information about a detected person in Team Space.

        Parameters
        ----------
        person_id : int
            The person ID (from ``list_team_persons()``).

        Returns
        -------
        dict[str, object] or str
            The information about a detected person in Team Space.
        """
        api_name = 'SYNO.FotoTeam.Browse.Person'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': person_id}

        return self.request_data(api_name, api_path, req_param)

    def list_items_by_team_person(self, person_id: int, offset: int = 0,
                                  limit: int = 1000,
                                  additional: Optional[list[str]] = None
                                  ) -> dict[str, object] | str:
        """
        List Team Space photos of a specific person.

        Parameters
        ----------
        person_id : int
            The person ID (from ``list_team_persons()``).
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.
        additional : list of str, optional
            Additional fields to include.

        Returns
        -------
        dict[str, object] or str
            The Team Space photos of a specific person.
        """
        api_name = 'SYNO.FotoTeam.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit,
                     'person_id': person_id}

        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def list_recently_added(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List recently added items.

        Parameters
        ----------
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The recently added items under ``data`` (``list``).
        """
        api_name = 'SYNO.Foto.Browse.RecentlyAdded'
        return self._list_tags(api_name, offset, limit)

    def list_team_recently_added(self, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List recently added items in Team Space.

        Parameters
        ----------
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The recently added items in Team Space.
        """
        return self._list_tags('SYNO.FotoTeam.Browse.RecentlyAdded', offset, limit)

    def count_recently_added(self) -> dict[str, object] | str:
        """
        Count recently added items.

        Returns
        -------
        dict[str, object] or str
            The number of recently added items under ``data`` (``count``).
        """
        return self._count_tags('SYNO.Foto.Browse.RecentlyAdded')

    def count_team_recently_added(self) -> dict[str, object] | str:
        """
        Count recently added items in Team Space.

        Returns
        -------
        dict[str, object] or str
            The number of recently added items in Team Space.
        """
        return self._count_tags('SYNO.FotoTeam.Browse.RecentlyAdded')

    def get_timeline(self) -> dict[str, object] | str:
        """
        Get the timeline sections.

        Returns
        -------
        dict[str, object] or str
            The timeline sections under ``data`` (``section``).
        """
        api_name = 'SYNO.Foto.Browse.Timeline'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_team_timeline(self) -> dict[str, object] | str:
        """
        Get the Team Space timeline sections.

        Returns
        -------
        dict[str, object] or str
            The Team Space timeline sections.
        """
        api_name = 'SYNO.FotoTeam.Browse.Timeline'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_similar_timeline(self) -> dict[str, object] | str:
        """
        Get the similar-items timeline.

        Returns
        -------
        dict[str, object] or str
            The similar-items timeline under ``data`` (``section``).
        """
        api_name = 'SYNO.Foto.Browse.SimilarTimeline'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_team_similar_timeline(self) -> dict[str, object] | str:
        """
        Get the Team Space similar-items timeline.

        Returns
        -------
        dict[str, object] or str
            The Team Space similar-items timeline.
        """
        api_name = 'SYNO.FotoTeam.Browse.SimilarTimeline'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def list_similar_items(self, item_id: int, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List items similar to the specified item.

        Parameters
        ----------
        item_id : int
            The ID of the reference item.
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The items similar to the specified item.
        """
        api_name = 'SYNO.Foto.Browse.SimilarItem'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit, 'id': item_id}

        return self.request_data(api_name, api_path, req_param)

    def list_team_similar_items(self, item_id: int, offset: int = 0, limit: int = 1000) -> dict[str, object] | str:
        """
        List items similar to the specified item in Team Space.

        Parameters
        ----------
        item_id : int
            The ID of the reference item.
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.

        Returns
        -------
        dict[str, object] or str
            The items similar to the specified item in Team Space.
        """
        api_name = 'SYNO.FotoTeam.Browse.SimilarItem'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit, 'id': item_id}

        return self.request_data(api_name, api_path, req_param)

    def _list_tags(self, api_name: str, offset: int = 0, limit: int = 1000) -> Any:
        """
        Internal method to list tag-like entities (concepts, tags, persons, etc.).

        Parameters
        ----------
        api_name : str
            API name to use.
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Maximum number of items to return. Default is 1000.

        Returns
        -------
        Any
            The result of the internal helper to list tag-like entities
            (concepts, tags, persons, etc.).
        """
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    def _count_tags(self, api_name: str) -> Any:
        """
        Internal method to count tag-like entities.

        Parameters
        ----------
        api_name : str
            API name to use.

        Returns
        -------
        Any
            The result of the internal helper to count tag-like entities.
        """
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'count'}

        return self.request_data(api_name, api_path, req_param)

    def set_album_condition(self, folder_id: int, condition: list[str]) -> dict[str, object] | str:
        """
        Set the condition for an album.

        Parameters
        ----------
        folder_id : int
            The folder ID.
        condition : list of str
            The condition to set.

        Returns
        -------
        dict[str, object] or str
            The save result for the condition for an album.
        """
        api_name = 'SYNO.Foto.Browse.ConditionAlbum'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set_condition', 'id': folder_id,
                     'condition': json.dumps(condition)}

        return self.request_data(api_name, api_path, req_param)

    def share_album(self,
                    album_id: str,
                    permission: Optional[str | list[str]] = None,
                    enabled: bool = True,
                    expiration: int | str = 0
                    ) -> Any:
        """
        Share an album with specified permissions.

        Parameters
        ----------
        album_id : str
            The album ID.
        permission : str or list of str, optional
            Permissions to set.
        enabled : bool, optional
            Whether sharing is enabled. Default is True.
        expiration : int or str, optional
            Expiration time for the share. Default is 0.

        Returns
        -------
        Any
            The share result for the album with specified permissions.
        """
        api_name = 'SYNO.Foto.Sharing.Passphrase'
        return self._share(api_name, policy='album', permission=permission, album_id=album_id,
                           enabled=enabled, expiration=expiration)

    def share_team_folder(self,
                          folder_id: int,
                          permission: Optional[str] = None,
                          enabled: bool = True,
                          expiration: int | str = 0
                          ) -> Any:
        """
        Share a team folder with specified permissions.

        Parameters
        ----------
        folder_id : int
            The folder ID.
        permission : str, optional
            Permissions to set.
        enabled : bool, optional
            Whether sharing is enabled. Default is True.
        expiration : int or str, optional
            Expiration time for the share. Default is 0.

        Returns
        -------
        Any
            The share result for the team folder with specified permissions.
        """
        api_name = 'SYNO.FotoTeam.Sharing.Passphrase'
        return self._share(api_name, policy='folder', permission=permission, folder_id=folder_id,
                           enabled=enabled, expiration=expiration)

    def _share(self,
               api_name: str,
               policy: str,
               permission: str,
               expiration: int | str,
               **kwargs
               ) -> dict[str, object] | Any:
        """
        Internal method to share an album or folder.

        Parameters
        ----------
        api_name : str
            API name to use.
        policy : str
            Sharing policy.
        permission : str
            Permissions to set.
        expiration : int or str
            Expiration time for the share.
        **kwargs
            Additional keyword arguments.

        Returns
        -------
        dict[str, object] or Any
            The result of the internal helper to share an album or folder.
        """
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'set_shared', 'policy': policy, **kwargs}

        shared_response = self.request_data(api_name, api_path, req_param)
        if not shared_response['success']:
            return

        if not permission:
            return shared_response

        passphrase = shared_response['data']['passphrase']

        req_param = {'version': info['maxVersion'], 'method': 'update', 'passphrase': passphrase,
                     'expiration': expiration, 'permission': json.dumps(permission)}
        return self.request_data(api_name, api_path, req_param)

    def list_shareable_users_and_groups(self, team_space_sharable_list: bool = False) -> dict[str, object] | str:
        """
        List users and groups that can be shared with.

        Parameters
        ----------
        team_space_sharable_list : bool, optional
            Whether to include team space sharable list. Default is False.

        Returns
        -------
        dict[str, object] or str
            The users and groups that can be shared with under ``data``
            (``list``).
        """
        api_name = 'SYNO.Foto.Sharing.Misc'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list_user_group',
                     'team_space_sharable_list': team_space_sharable_list}

        return self.request_data(api_name, api_path, req_param)

    def list_item_in_folders(self, offset: int = 0, limit: int = 1000, folder_id: Optional[int] = None,
                             sort_by: str = 'filename', sort_direction: str = 'desc', type: str = None,
                             passphrase: str = None, additional: Optional[list[str]] = None
                             ) -> dict[str, object] | str:
        """
        List items in a Personal Space folder.

        Parameters
        ----------
        offset : int
            Specify how many items are skipped before beginning to return listed items.
        limit : int
            Number of items requested. Default is 1000.
        folder_id : int, required
            ID of the folder returned by ``list_folders``.
        sort_by : str, optional
            Possible values: 'filename', 'filesize', 'takentime', 'item_type'.
        sort_direction : str, optional
            Possible values: 'asc' or 'desc'. Defaults to: 'desc'.
        type : str, optional
            Possible values: 'photo', 'video', 'live'.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.
            Possible values:
                `["thumbnail","resolution", "orientation", "video_convert", "video_meta", "provider_user_id", "exif", "tag", "description", "gps", "geocoding_id", "address", "person"]`.

        Returns
        -------
        dict[str, object] or str
            The items in a Personal Space folder.
        """
        return self._list_items_in_folder(
            'SYNO.Foto.Browse.Item', offset, limit, folder_id, sort_by, sort_direction, type, passphrase, additional)

    def list_item_in_team_folders(self, offset: int = 0, limit: int = 1000, folder_id: Optional[int] = None,
                                  sort_by: str = 'filename', sort_direction: str = 'desc', type: str = None,
                                  passphrase: str = None, additional: Optional[list[str]] = None
                                  ) -> dict[str, object] | str:
        """
        List items in a Team Space folder.

        Parameters
        ----------
        offset : int
            Specify how many items are skipped before beginning to return listed items.
        limit : int
            Number of items requested. Default is 1000.
        folder_id : int, required
            ID of the folder returned by ``list_teams_folders``.
        sort_by : str, optional
            Possible values: 'filename', 'filesize', 'takentime', 'item_type'.
        sort_direction : str, optional
            Possible values: 'asc' or 'desc'. Defaults to: 'desc'.
        type : str, optional
            Possible values: 'photo', 'video', 'live'.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.
            Possible values:
                `["thumbnail","resolution", "orientation", "video_convert", "video_meta", "provider_user_id", "exif", "tag", "description", "gps", "geocoding_id", "address", "person"]`.

        Returns
        -------
        dict[str, object] or str
            The items in a Team Space folder.
        """
        return self._list_items_in_folder(
            'SYNO.FotoTeam.Browse.Item', offset, limit, folder_id, sort_by, sort_direction, type, passphrase, additional)

    def list_items_in_album(self, album_id: int, offset: int = 0, limit: int = 1000,
                            sort_by: str = 'filename', sort_direction: str = 'desc',
                            type: str = None, passphrase: str = None,
                            additional: Optional[list[str]] = None
                            ) -> dict[str, object] | str:
        """
        List items in an album.

        Parameters
        ----------
        album_id : int, required
            The ID of the album (from ``list_albums()``).
        offset : int, optional
            Specify how many items are skipped before beginning to return listed items.
        limit : int, optional
            Number of items requested. Default is 1000.
        sort_by : str, optional
            Possible values: ``'filename'``, ``'filesize'``, ``'takentime'``, ``'item_type'``.
        sort_direction : str, optional
            Possible values: ``'asc'`` or ``'desc'``. Defaults to ``'desc'``.
        type : str, optional
            Possible values: ``'photo'``, ``'video'``, ``'live'``.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.
            Possible values:
                ``["thumbnail", "resolution", "orientation", "video_convert", "video_meta", "provider_user_id", "exif", "tag", "description", "gps", "geocoding_id", "address", "person"]``.

        Returns
        -------
        dict[str, object] or str
            The items in an album.
        """
        return self._list_items_in_album(
            album_id, offset, limit, sort_by, sort_direction, type, passphrase, additional)

    def count_items_in_album(self, album_id: int) -> dict[str, object] | str:
        """
        Count items in an album.

        Parameters
        ----------
        album_id : int
            The ID of the album.

        Returns
        -------
        dict[str, object] or str
            The number of items in an album.
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'count', 'id': album_id}

        return self.request_data(api_name, api_path, req_param)

    def _list_items_in_album(self, album_id: int, offset: int, limit: int, sort_by: str,
                             sort_direction: str, item_type: Optional[str],
                             passphrase: Optional[str], additional: Optional[list[str]]) -> Any:
        """
        Internal method to list items in an album.

        Parameters
        ----------
        album_id : int
            The ID of the album.
        offset : int
            Specify how many items are skipped before beginning to return listed items.
        limit : int
            Number of items requested.
        sort_by : str
            Sort field.
        sort_direction : str
            Sort direction.
        item_type : str, optional
            Item type filter.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.

        Returns
        -------
        Any
            The result of the internal helper to list items in an album.
        """
        if limit <= 0:
            raise ValueError(
                'limit must be greater than 0 for Synology Photos item listing.')

        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'offset': offset, 'limit': limit,
                     'id': album_id, 'sort_by': sort_by, 'sort_direction': sort_direction}

        if item_type:
            req_param['type'] = item_type
        if passphrase:
            req_param['passphrase'] = passphrase
        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def list_items_in_team_album(self, album_id: int, offset: int = 0, limit: int = 1000,
                                 sort_by: str = 'filename', sort_direction: str = 'desc',
                                 type: str = None, passphrase: str = None,
                                 additional: Optional[list[str]] = None
                                 ) -> dict[str, object] | str:
        """
        List items in a Team Space album.

        Parameters
        ----------
        album_id : int, required
            The ID of the Team Space album (from ``list_albums()``).
        offset : int, optional
            Specify how many items are skipped before beginning to return listed items.
        limit : int, optional
            Number of items requested. Default is 1000.
        sort_by : str, optional
            Possible values: ``'filename'``, ``'filesize'``, ``'takentime'``, ``'item_type'``.
        sort_direction : str, optional
            Possible values: ``'asc'`` or ``'desc'``. Defaults to ``'desc'``.
        type : str, optional
            Possible values: ``'photo'``, ``'video'``, ``'live'``.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.
            Possible values:
                ``["thumbnail", "resolution", "orientation", "video_convert", "video_meta", "provider_user_id", "exif", "tag", "description", "gps", "geocoding_id", "address", "person"]``.

        Returns
        -------
        dict[str, object] or str
            The items in a Team Space album.
        """
        return self._list_items_in_album_team(
            album_id, offset, limit, sort_by, sort_direction, type, passphrase, additional)

    def count_items_in_team_album(self, album_id: int) -> dict[str, object] | str:
        """
        Count items in a Team Space album.

        Parameters
        ----------
        album_id : int
            The ID of the Team Space album.

        Returns
        -------
        dict[str, object] or str
            The number of items in a Team Space album.
        """
        api_name = 'SYNO.FotoTeam.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'count', 'id': album_id}

        return self.request_data(api_name, api_path, req_param)

    def _list_items_in_album_team(self, album_id: int, offset: int, limit: int, sort_by: str,
                                  sort_direction: str, item_type: Optional[str],
                                  passphrase: Optional[str], additional: Optional[list[str]]) -> Any:
        """
        Internal method to list items in a Team Space album.

        Parameters
        ----------
        album_id : int
            The ID of the Team Space album.
        offset : int
            Specify how many items are skipped before beginning to return listed items.
        limit : int
            Number of items requested.
        sort_by : str
            Sort field.
        sort_direction : str
            Sort direction.
        item_type : str, optional
            Item type filter.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.

        Returns
        -------
        Any
            The result of the internal helper to list items in a Team Space
            album.
        """
        if limit <= 0:
            raise ValueError(
                'limit must be greater than 0 for Synology Photos item listing.')

        api_name = 'SYNO.FotoTeam.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'offset': offset, 'limit': limit,
                     'id': album_id, 'sort_by': sort_by, 'sort_direction': sort_direction}

        if item_type:
            req_param['type'] = item_type
        if passphrase:
            req_param['passphrase'] = passphrase
        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def _list_items_in_folder(self, api_name: str, offset: int, limit: int, folder_id: Optional[int], sort_by: str,
                              sort_direction: str, item_type: Optional[str], passphrase: Optional[str],
                              additional: Optional[list[str]]) -> Any:
        """
        Internal method to list items in a Photos folder.

        Parameters
        ----------
        api_name : str
            API name to use.
        offset : int
            Specify how many items are skipped before beginning to return listed items.
        limit : int
            Number of items requested.
        folder_id : int
            ID of the folder.
        sort_by : str
            Sort field.
        sort_direction : str
            Sort direction.
        item_type : str, optional
            Item type filter.
        passphrase : str, optional
            Passphrase for a shared album.
        additional : list, optional
            Additional fields to include.

        Returns
        -------
        Any
            The result of the internal helper to list items in a Photos folder.
        """
        if folder_id is None:
            raise ValueError(
                'folder_id is required; call list_folders() or list_teams_folders() first to find it.')
        if limit <= 0:
            raise ValueError(
                'limit must be greater than 0 for Synology Photos item listing.')

        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'offset': offset, 'limit': limit,
                     'folder_id': folder_id, 'sort_by': sort_by, 'sort_direction': sort_direction}

        if item_type:
            req_param['type'] = item_type
        if passphrase:
            req_param['passphrase'] = passphrase
        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def list_search_filters(self) -> dict[str, object] | str:
        """
        List available search filters.

        Returns
        -------
        dict[str, object] or str
            The available search filters under ``data`` (``aperture``,
            ``camera``, ``exposure_time_group``, ``favorite``, ``flash``,
            ``focal_length_group``, ``folder_filter``, ``general_tag``,
            ``geocoding``, ``iso``).
        """
        api_name = 'SYNO.Foto.Search.Filter'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def get_guest_settings(self) -> dict[str, object] | str:
        """
        Retrieve guest settings for Photos.

        Returns
        -------
        dict[str, object] or str
            The guest settings for Photos under ``data`` (``alias``,
            ``default_thumbnail_size``, ``display_photo_info_to_guest``,
            ``enable_converted_original_jpeg``, ``enable_home_service``,
            ``enable_team_space``, ``has_h264``, ``has_hevc``, ``has_vc1``).
        """
        api_name = 'SYNO.Foto.Setting.Guest'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_index_status(self) -> dict[str, object] | str:
        """
        Get the indexing status for photos.

        Returns
        -------
        dict[str, object] or str
            The indexing status for photos under ``data`` (``basic``,
            ``concept_detection``, ``face_extraction``, ``geo_coding``,
            ``metadata``, ``metadata_updating``, ``person_clustering``,
            ``thumbnail``).
        """
        api_name = 'SYNO.Foto.Index'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_team_index_status(self) -> dict[str, object] | str:
        """
        Get the Team Space indexing status for photos.

        Returns
        -------
        dict[str, object] or str
            The Team Space indexing status for photos.
        """
        api_name = 'SYNO.FotoTeam.Index'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_admin_settings(self) -> dict[str, object] | str:
        """
        Get the admin settings for Photos.

        Returns
        -------
        dict[str, object] or str
            The admin settings for Photos under ``data``
            (``default_thumbnail_size``, ``display_photo_info_to_guest``,
            ``enable_concept``, ``enable_converted_original_jpeg``,
            ``enable_person``, ``enable_personal_dsm_recycle_bin``,
            ``enable_shared_dsm_recycle_bin``, ``enable_similar``,
            ``enable_user_sharing``, ``exclude_extension``).
        """
        api_name = 'SYNO.Foto.Setting.Admin'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def set_admin_settings(self, **kwargs) -> dict[str, object] | str:
        """
        Set admin settings for Photos.

        Parameters
        ----------
        **kwargs : dict
            Admin settings key-value pairs to set.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the admin settings for Photos are saved.
        """
        api_name = 'SYNO.Foto.Setting.Admin'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set', **kwargs}

        return self.request_data(api_name, api_path, req_param)

    def get_user_settings(self) -> dict[str, object] | str:
        """
        Get the user settings for Photos.

        Returns
        -------
        dict[str, object] or str
            The user settings for Photos under ``data`` (``alias``,
            ``ame_status``, ``auto_generate_thumbnail``,
            ``copy_move_default_action``, ``date_format``, ``enable_concept``,
            ``enable_home_service``, ``enable_person``,
            ``enable_regenerate_previews_by_nas``, ``enable_similar``).
        """
        api_name = 'SYNO.Foto.Setting.User'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def set_user_settings(self, **kwargs) -> dict[str, object] | str:
        """
        Set user settings for Photos.

        Parameters
        ----------
        **kwargs : dict
            User settings key-value pairs to set.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the user settings for Photos are saved.
        """
        api_name = 'SYNO.Foto.Setting.User'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set', **kwargs}

        return self.request_data(api_name, api_path, req_param)

    def get_team_space_settings(self) -> dict[str, object] | str:
        """
        Get Team Space settings.

        Returns
        -------
        dict[str, object] or str
            The Team Space settings under ``data`` (``enabled``,
            ``team_space_disabled_by_share_folder_disabled``).
        """
        api_name = 'SYNO.Foto.Setting.TeamSpace'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def set_team_space_settings(self, **kwargs) -> dict[str, object] | str:
        """
        Set Team Space settings.

        Parameters
        ----------
        **kwargs : dict
            Team Space settings key-value pairs to set.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Team Space settings are saved.
        """
        api_name = 'SYNO.Foto.Setting.TeamSpace'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set', **kwargs}

        return self.request_data(api_name, api_path, req_param)

    def get_wizard_settings(self) -> dict[str, object] | str:
        """
        Get the wizard (first-time setup) settings for Photos.

        Returns
        -------
        dict[str, object] or str
            The wizard (first-time setup) settings for Photos under ``data``
            (``hint``, ``info``, ``interactive_box``, ``prompt``, ``tip``,
            ``wizard``).
        """
        api_name = 'SYNO.Foto.Setting.Wizard'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def set_wizard_settings(self, **kwargs) -> dict[str, object] | str:
        """
        Set wizard (first-time setup) settings for Photos.

        Parameters
        ----------
        **kwargs : dict
            Wizard settings key-value pairs to set.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the wizard (first-time setup) settings for
            Photos are saved.
        """
        api_name = 'SYNO.Foto.Setting.Wizard'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set', **kwargs}

        return self.request_data(api_name, api_path, req_param)

    def get_mobile_compatibility(self) -> dict[str, object] | str:
        """
        Get mobile version compatibility info.

        Returns
        -------
        dict[str, object] or str
            The mobile version compatibility info under ``data``
            (``mobile_compatibility``).
        """
        api_name = 'SYNO.Foto.Setting.MobileCompatibility'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_item_info(self, item_id: int, additional: Optional[list[str]] = None
                      ) -> dict[str, object] | str:
        """
        Get detailed information about a photo item.

        Parameters
        ----------
        item_id : int
            The item ID (from ``list_items_in_album()`` or ``list_item_in_folders()``).
        additional : list of str, optional
            Additional fields to include.
            Possible values:
                ``["exif", "gps", "tag", "description", "person", "address",
                "thumbnail", "resolution", "orientation"]``.

        Returns
        -------
        dict[str, object] or str
            The item information. Detail fields are in ``data['list'][0]['additional']``.
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'id': json.dumps([item_id])}

        if additional:
            req_param['additional'] = json.dumps(additional)

        return self.request_data(api_name, api_path, req_param)

    def set_item_description(self, item_id: int, description: str
                             ) -> dict[str, object] | str:
        """
        Set the description of a photo item.

        Parameters
        ----------
        item_id : int
            The item ID.
        description : str
            The new description. Pass an empty string to clear it.

        Returns
        -------
        dict[str, object] or str
            The save result for the description of a photo item.
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'id': json.dumps([item_id]),
                     'description': '"' + description + '"'}

        return self.request_data(api_name, api_path, req_param)

    def set_item_favorite(self, item_id: int, favorite: bool = True
                          ) -> dict[str, object] | str:
        """
        Set or unset the favorite flag on a photo item.

        Parameters
        ----------
        item_id : int
            The item ID.
        favorite : bool, optional
            ``True`` to mark as favorite, ``False`` to unmark. Default is ``True``.

        Returns
        -------
        dict[str, object] or str
            The save result for the or unset the favorite flag on a photo item.
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set_favorite',
                     'id': json.dumps([item_id]),
                     'favorite': favorite}

        return self.request_data(api_name, api_path, req_param)

    def set_item_rating(self, item_id: int, rating: int = 0
                        ) -> dict[str, object] | str:
        """
        Set the star rating of a photo item (0-5).

        Parameters
        ----------
        item_id : int
            The item ID.
        rating : int, optional
            Star rating from 0 to 5. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The save result for the star rating of a photo item (0-5).
        """
        api_name = 'SYNO.Foto.Browse.Item'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'set',
                     'id': json.dumps([item_id]),
                     'rating': rating}

        return self.request_data(api_name, api_path, req_param)

    def search_suggestions(self, keyword: str) -> dict[str, object] | str:
        """
        Get search suggestions for a keyword.

        Parameters
        ----------
        keyword : str
            The search keyword.

        Returns
        -------
        dict[str, object] or str
            The search suggestions for a keyword.
        """
        api_name = 'SYNO.Foto.Search.Search'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'suggest',
                     'keyword': keyword}

        return self.request_data(api_name, api_path, req_param)

    def download_item(self, item_id: int, dest_path: str = None
                      ) -> Optional[str]:
        """
        Download a photo item to a file.

        Parameters
        ----------
        item_id : int
            The item ID to download.
        dest_path : str, optional
            The destination file path. If not provided, saves to the current
            directory using the item's filename.

        Returns
        -------
        str or None
            The path to the downloaded file, or ``None`` if the download failed.
        """
        import os

        api_name = 'SYNO.Foto.Download'
        info = self.photos_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'download',
                     'unit_id': json.dumps([item_id])}

        response = self.request_data(api_name, api_path, req_param,
                                     response_json=False)

        if response.status_code == 200 and len(response.content) > 100:
            if dest_path is None:
                dest_path = os.path.basename(str(item_id)) + '.jpg'
            with open(dest_path, 'wb') as f:
                f.write(response.content)
            return dest_path

        return None

    def _foto_upload_headers(self) -> dict[str, str]:
        """
        Build headers required for Foto upload endpoints.

        Returns
        -------
        dict[str, str]
            Headers with ``X-Syno-Token`` and ``Cookie`` fields.
        """
        token = self.session._syno_token
        sid = self.session._sid
        if not token or not sid:
            raise RuntimeError(
                "Not logged in. Call a method that triggers auth first "
                "(e.g. get_userinfo())."
            )
        return {
            "X-Syno-Token": token,
            "Cookie": "id=%s" % sid,
        }

    def _foto_get(
        self, api_name: str, api_path: str, req_param: dict[str, object]
    ) -> dict[str, object]:
        """
        GET request with Foto auth headers (X-Syno-Token + Cookie).

        Use this for Foto API endpoints that require the mixed-case
        ``X-Syno-Token`` header and ``Cookie: id={sid}`` instead of
        the standard ``X-SYNO-TOKEN`` header used by other DSM APIs.

        Parameters
        ----------
        api_name : str
            The Foto API name (e.g. ``"SYNO.Foto.Browse.Unit"``).
        api_path : str
            The API path (from ``photos_list[api_name]["path"]``).
        req_param : dict
            Request parameters (version, method, ...).

        Returns
        -------
        dict
            JSON-decoded response body.
        """
        url = "%s%s?api=%s" % (self.base_url, api_path, api_name)
        req_param["_sid"] = self.session._sid
        headers = self._foto_upload_headers()

        resp = self.session._get(
            url, params=req_param, headers=headers, verify=self.session._verify
        )
        resp.raise_for_status()

        data = resp.json()
        if not data.get("success"):
            from synology_api.exceptions import PhotosError

            raise PhotosError(error_code=data.get("error", {}).get("code", -1))
        return data

    def upload_personal(
        self,
        file_path: str,
        folder: str | list[str] = "PhotoLibrary",
        duplicate: str = "ignore",
        upload_destination: str | None = None,
    ) -> dict[str, object] | str:
        """
        Upload a file to Synology Photos Personal Space.

        Parameters
        ----------
        file_path : str
            Path to the local file to upload.
        folder : str or list of str, optional
            Target folder(s). Pass a string like ``"PhotoLibrary"`` or a
            list like ``["PhotoLibrary", "MyAlbum"]``.
            Default is ``"PhotoLibrary"``.
        duplicate : str, optional
            How to handle duplicate filenames. ``"ignore"`` (skip),
            ``"rename"`` (auto-rename), or ``"overwrite"``.
            Default is ``"ignore"``.
        upload_destination : str or None, optional
            Where to place the photo. ``"timeline"`` (add to timeline),
            ``"folder"`` (folder only), or ``None`` (default behaviour).
            Default is ``None``.

        Returns
        -------
        dict[str, object] or str
            The upload result for the file to Synology Photos Personal Space.
        """
        return self._upload(
            api_name="SYNO.Foto.Upload.Item",
            file_path=file_path,
            folder=folder,
            duplicate=duplicate,
            upload_destination=upload_destination,
        )

    def upload_team(
        self,
        file_path: str,
        folder: str | list[str] = "PhotoLibrary",
        duplicate: str = "ignore",
        upload_destination: str | None = None,
    ) -> dict[str, object] | str:
        """
        Upload a file to Synology Photos Team Space.

        Parameters
        ----------
        file_path : str
            Path to the local file to upload.
        folder : str or list of str, optional
            Target folder(s). Pass a string like ``"PhotoLibrary"`` or a
            list like ``["PhotoLibrary", "TeamAlbum"]``.
            Default is ``"PhotoLibrary"``.
        duplicate : str, optional
            How to handle duplicate filenames. ``"ignore"`` (skip),
            ``"rename"`` (auto-rename), or ``"overwrite"``.
            Default is ``"ignore"``.
        upload_destination : str or None, optional
            Where to place the photo. ``"timeline"`` (add to timeline),
            ``"folder"`` (folder only), or ``None`` (default behaviour).
            Default is ``None``.

        Returns
        -------
        dict[str, object] or str
            The upload result for the file to Synology Photos Team Space.
        """
        return self._upload(
            api_name="SYNO.FotoTeam.Upload.Item",
            file_path=file_path,
            folder=folder,
            duplicate=duplicate,
            upload_destination=upload_destination,
        )

    def _upload(
        self,
        api_name: str,
        file_path: str,
        folder: str | list[str],
        duplicate: str,
        upload_destination: str | None,
    ) -> dict[str, object] | str:
        """
        Internal upload helper shared by personal and team space.

        Parameters
        ----------
        api_name : str
            API name (``"SYNO.Foto.Upload.Item"`` or
            ``"SYNO.FotoTeam.Upload.Item"``).
        file_path : str
            Local path to the file to upload.
        folder : str or list of str
            Destination folder(s) in Synology Photos.
        duplicate : str
            Duplicate handling (``"ignore"``, ``"rename"``, etc.).
        upload_destination : str or None, optional
            Upload target. ``None`` for default.

        Returns
        -------
        dict[str, object] or str
            The result of the internal upload helper.
        """
        import os

        filename = os.path.basename(file_path)

        # Build payload - note JSON-wrapped string values
        payload: dict[str, str] = {
            "api": api_name,
            "version": "1",
            "method": "upload",
            "name": '"%s"' % filename,
            "duplicate": '"%s"' % duplicate,
        }

        if isinstance(folder, list):
            payload["folder"] = json.dumps(folder)
        else:
            payload["folder"] = '["%s"]' % folder

        if upload_destination:
            payload["uploadDestination"] = upload_destination

        info = self.photos_list[api_name]
        api_path = info["path"]
        url = "%s%s" % (self.base_url, api_path)

        headers = self._foto_upload_headers()

        with open(file_path, "rb") as fh:
            files = [("file", (filename, fh, ""))]
            response = self.session._post(
                url,
                headers=headers,
                data=payload,
                files=files,
                verify=self.session._verify,
                timeout=120,
            )

        response.raise_for_status()
        return response.json()

    def get_thumbnail(
        self,
        item_id: int,
        size: str = "sm",
        dest_path: str | None = None,
    ) -> str | None:
        """
        Download a photo thumbnail.

        Parameters
        ----------
        item_id : int
            The photo unit ID.
        size : str, optional
            Thumbnail size: ``"sm"`` (small), ``"m"`` (medium),
            ``"xl"`` (large). Default is ``"sm"``.
        dest_path : str or None, optional
            Where to save the thumbnail. If ``None``, saves as
            ``{item_id}_{size}.jpg`` in the current directory.

        Returns
        -------
        str or None
            Path to the saved thumbnail, or ``None`` on failure.
        """

        # Thumbnail requires Foto auth headers (X-Syno-Token + Cookie)
        api_name = "SYNO.Foto.Thumbnail"
        info = self.photos_list[api_name]
        url = "%s%s" % (self.base_url, info["path"])
        req_param = {
            "api": api_name,
            "version": info["maxVersion"],
            "method": "get",
            "id": item_id,
            "type": "unit",
            "size": size,
        }
        headers = self._foto_upload_headers()

        response = self.session._get(
            url, params=req_param, headers=headers, verify=self.session._verify
        )
        response.raise_for_status()

        if response.status_code == 200 and len(response.content) > 100:
            if dest_path is None:
                dest_path = f"{item_id}_{size}.jpg"
            with open(dest_path, "wb") as f:
                f.write(response.content)
            return dest_path

        return None

    def count_units(self, folder_id: int = 0) -> dict[str, object] | str:
        """
        Count all photo/video units in a folder.

        Parameters
        ----------
        folder_id : int, optional
            The folder ID. Default is 0 (root).

        Returns
        -------
        dict[str, object] or str
            The number of photo/video units in a folder.

        Notes
        -----
        ``SYNO.Foto.Browse.Unit`` ``count`` is not usable for this: on DSM 7 it
        returns 0 in folders that do hold items. The working endpoint is
        ``SYNO.Foto.Browse.Item`` ``count`` with a ``folder_id``. That endpoint
        rejects 0 with error 642: pass the root folder ID, the ``parent`` field
        of the folders returned by ``list_folders(folder_id=0)`` (3115 on the
        NAS tested).
        """
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "count",
            "folder_id": folder_id,
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_unit(
        self,
        unit_id: int,
        folder_id: int = 0,
        additional: str | list[str] | None = None,
    ) -> dict[str, object] | str:
        """
        Get a single photo/video unit by ID.

        Parameters
        ----------
        unit_id : int
            The unit ID.
        folder_id : int, optional
            The folder ID containing the unit. Default is 0.
        additional : str or list of str, optional
            Extra fields to return (e.g. ``["thumbnail"]``).

        Returns
        -------
        dict[str, object] or str
            The single photo/video unit by ID.
        """
        if additional is None:
            additional = []
        api_name = "SYNO.Foto.Browse.Unit"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get",
            "id": json.dumps([unit_id]),
            "id_item": folder_id,
            "additional": json.dumps(additional),
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_thumbnail_status(
        self,
        folder_id: int = 0,
    ) -> dict[str, object] | str:
        """
        Get thumbnail generation status queue.

        Shows how many thumbnails are pending generation.

        Parameters
        ----------
        folder_id : int, optional
            The folder ID. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The thumbnail generation status queue under ``data`` (``list``).
        """
        api_name = "SYNO.Foto.Browse.Unit"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_thumbnail_status",
            "id": folder_id,
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_diff(
        self,
        diff_version: int = 0,
        limit: int = 200,
        version_time: int = 0,
    ) -> dict[str, object] | str:
        """
        Get incremental changes since a given diff version.

        Useful for keeping a local index in sync with the NAS
        without re-scanning the entire library.

        Parameters
        ----------
        diff_version : int, optional
            Last known diff version. Pass 0 to get everything.
            Default is 0.
        limit : int, optional
            Max items to return. Default is 200.
        version_time : int, optional
            Timestamp for diff versioning. Default is 0.

        Returns
        -------
        dict[str, object] or str
            The incremental changes since a given diff version under ``data``
            (``diff_version``, ``version_time``, ``item``, ``album``).
        """
        api_name = "SYNO.Foto.Browse.Diff"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get",
            "diff_version": diff_version,
            "limit": limit,
            "version_time": version_time,
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_diff_version(self) -> dict[str, object] | str:
        """
        Get the current diff version.

        Store this value and pass it to ``get_diff()`` next time
        to receive only changes since this point.

        Returns
        -------
        dict[str, object] or str
            The current diff version under ``data`` (``diff_version``,
            ``version_time``).
        """
        api_name = "SYNO.Foto.Browse.Diff"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"], "method": "get_version"}
        return self._foto_get(api_name, api_path, req_param)

    def merge_persons(
        self,
        source_person_ids: list[int],
        target_person_id: int,
    ) -> dict[str, object] | str:
        """
        Merge one or more persons into a target person.

        All faces assigned to the source persons will be reassigned
        to the target person.

        Parameters
        ----------
        source_person_ids : list of int
            Person IDs to merge *from*.
        target_person_id : int
            Person ID to merge *into*.

        Returns
        -------
        dict[str, object] or str
            The merge result for the one or more persons into a target person.
        """
        api_name = "SYNO.Foto.Browse.Person"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "merge",
            "source_ids": json.dumps(source_person_ids),
            "target_id": target_person_id,
        }
        return self.request_data(api_name, api_path, req_param)

    def separate_person(
        self,
        person_id: int,
        face_ids: list[int],
    ) -> dict[str, object] | str:
        """
        Separate faces from a person into a new person.

        Parameters
        ----------
        person_id : int
            The person to separate faces from.
        face_ids : list of int
            Face IDs to move to a new person.

        Returns
        -------
        dict[str, object] or str
            The separate result for the faces from a person into a new person.
        """
        api_name = "SYNO.Foto.Browse.Person"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "separate",
            "id": person_id,
            "face_id": json.dumps(face_ids),
        }
        return self.request_data(api_name, api_path, req_param)

    def list_faces(
        self,
        person_id: int,
        offset: int = 0,
        limit: int = 100,
    ) -> dict[str, object] | str:
        """
        List faces assigned to a person.

        Parameters
        ----------
        person_id : int
            The person ID.
        offset : int, optional
            Results offset. Default 0.
        limit : int, optional
            Max results. Default 100.

        Returns
        -------
        dict[str, object] or str
            The faces assigned to a person.
        """
        api_name = "SYNO.Foto.Browse.Person"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "list_face",
            "id": person_id,
            "offset": offset,
            "limit": limit,
        }
        return self.request_data(api_name, api_path, req_param)

    def get_general_tag(
        self,
        tag_id: int,
    ) -> dict[str, object] | str:
        """
        Get a single general tag by ID.

        Parameters
        ----------
        tag_id : int
            The tag ID.

        Returns
        -------
        dict[str, object] or str
            The single general tag by ID.
        """
        api_name = "SYNO.Foto.Browse.GeneralTag"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"],
                     "method": "get", "id": tag_id}
        return self.request_data(api_name, api_path, req_param)

    def create_general_tag(
        self,
        name: str,
    ) -> dict[str, object] | str:
        """
        Create a new general tag.

        Parameters
        ----------
        name : str
            Tag name.

        Returns
        -------
        dict[str, object] or str
            The create result for the new general tag.
        """
        api_name = "SYNO.Foto.Browse.GeneralTag"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"],
                     "method": "create", "name": name}
        return self.request_data(api_name, api_path, req_param)

    def list_favorites(
        self,
        offset: int = 0,
        limit: int = 200,
    ) -> dict[str, object] | str:
        """
        List favorite items in Personal Space.

        .. note::
           This API endpoint (``SYNO.Foto.Favorite``) may not be available
           on all DSM versions. On DSM 7.3 it returns error 103
           (method not found). Use ``list_items`` with appropriate filters
           as a fallback.

        Parameters
        ----------
        offset : int, optional
            Number of items to skip. Default is 0.
        limit : int, optional
            Max items to return. Default is 200.

        Returns
        -------
        dict[str, object] or str
            The favorite items in Personal Space.
        """
        api_name = "SYNO.Foto.Favorite"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "list",
            "offset": offset,
            "limit": limit,
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_shared_passphrase(
        self,
        shared_id: str,
    ) -> dict[str, object] | str:
        """
        Get passphrase info for a shared item.

        Parameters
        ----------
        shared_id : str
            The shared item ID.

        Returns
        -------
        dict[str, object] or str
            The passphrase info for a shared item.
        """
        api_name = "SYNO.Foto.Sharing.Passphrase"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"],
                     "method": "get", "id": shared_id}
        return self.request_data(api_name, api_path, req_param)

    def get_shared_permission(
        self,
        shared_id: str,
        passphrase: str = "",
    ) -> dict[str, object] | str:
        """
        Check permissions for a passphrase-protected share.

        Parameters
        ----------
        shared_id : str
            The shared item ID.
        passphrase : str, optional
            The passphrase to check.

        Returns
        -------
        dict[str, object] or str
            The check result for the permissions for a passphrase-protected
            share.
        """
        api_name = "SYNO.Foto.Sharing.Passphrase"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_permission",
            "id": shared_id,
            "passphrase": passphrase,
        }
        return self.request_data(api_name, api_path, req_param)

    def set_shared_passphrase(
        self,
        shared_id: str,
        passphrase: str = "",
        enable_passphrase: bool = True,
    ) -> dict[str, object] | str:
        """
        Set or update a passphrase on a shared item.

        Parameters
        ----------
        shared_id : str
            The shared item ID.
        passphrase : str, optional
            The passphrase. Empty string disables it.
        enable_passphrase : bool, optional
            Whether passphrase protection is active.
            Default is ``True``.

        Returns
        -------
        dict[str, object] or str
            The save result for the or update a passphrase on a shared item.
        """
        api_name = "SYNO.Foto.Sharing.Passphrase"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "set_shared",
            "id": shared_id,
            "passphrase": passphrase,
            "enable_passphrase": enable_passphrase,
        }
        return self.request_data(api_name, api_path, req_param)

    def list_background_tasks(
        self,
    ) -> dict[str, object] | str:
        """
        List all user background tasks (indexing, thumbnail gen).

        Returns
        -------
        dict[str, object] or str
            The user background tasks (indexing, thumbnail gen) under ``data``
            (``list``).
        """
        api_name = "SYNO.Foto.BackgroundTask.Info"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "list_user_task",
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_background_task_status(
        self,
        task_ids: list[str],
    ) -> dict[str, object] | str:
        """
        Get status for specific background tasks.

        Parameters
        ----------
        task_ids : list of str
            Task IDs to query.

        Returns
        -------
        dict[str, object] or str
            The status for specific background tasks.
        """
        api_name = "SYNO.Foto.BackgroundTask.Info"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_status",
            "id": json.dumps(task_ids),
        }
        return self._foto_get(api_name, api_path, req_param)

    def get_background_task_error(
        self,
        task_ids: list[str],
    ) -> dict[str, object] | str:
        """
        Get error details for failed background tasks.

        Parameters
        ----------
        task_ids : list of str
            Task IDs to query.

        Returns
        -------
        dict[str, object] or str
            The error details for failed background tasks.
        """
        api_name = "SYNO.Foto.BackgroundTask.Info"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_error_detail",
            "id": json.dumps(task_ids),
        }
        return self._foto_get(api_name, api_path, req_param)

    def abort_background_task(
        self,
        task_ids: list[str],
    ) -> dict[str, object] | str:
        """
        Abort running background tasks.

        Parameters
        ----------
        task_ids : list of str
            Task IDs to abort.

        Returns
        -------
        dict[str, object] or str
            The abort result for the running background tasks.
        """
        api_name = "SYNO.Foto.BackgroundTask.Info"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {
            "version": info["maxVersion"],
            "method": "abort_task",
            "id": json.dumps(task_ids),
        }
        return self._foto_get(api_name, api_path, req_param)

    def clear_completed_background_tasks(
        self,
    ) -> dict[str, object] | str:
        """
        Remove all completed/failed background tasks from the list.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the completed/failed background tasks from
            the list is removed.
        """
        api_name = "SYNO.Foto.BackgroundTask.Info"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"],
                     "method": "clear_completed_task"}
        return self._foto_get(api_name, api_path, req_param)

    def get_migration_status(self) -> dict[str, object] | str:
        """
        Get Photo Station → Synology Photos migration status.

        Returns
        -------
        dict[str, object] or str
            The Photo Station → Synology Photos migration status under ``data``
            (``current``, ``status``, ``title_key``, ``total``).
        """
        api_name = "SYNO.Foto.Migration"
        info = self.photos_list[api_name]
        api_path = info["path"]
        req_param = {"version": info["maxVersion"], "method": "get_status"}
        return self._foto_get(api_name, api_path, req_param)

    def stream_video(
        self,
        unit_id: int,
        quality: str = "original",
        dest_path: str | None = None,
    ) -> bytes | str | None:
        """
        Stream a transcoded version of a video (HLS/adaptive).

        Uses ``SYNO.Foto.Streaming``. Requires the NAS to have
        finished transcoding the video - if the requested quality
        is not yet available, this will return ``None``.

        For a reliable way to get the raw file regardless of
        transcoding state, use :meth:`download_video`.

        Parameters
        ----------
        unit_id : int
            The video unit ID.
        quality : str, optional
            Quality level.  Known values: ``"low"``, ``"medium"``,
            ``"high"``, ``"original"``, ``"mobile"``.
            Default is ``"original"``.
        dest_path : str or None, optional
            Where to save the video stream. If ``None``, returns bytes.

        Returns
        -------
        bytes or str or None
            Video data, saved file path, or ``None`` on failure.
        """
        api_name = "SYNO.Foto.Streaming"
        info = self.photos_list[api_name]
        api_path = info["path"]
        url = "%s%s?api=%s" % (self.base_url, api_path, api_name)
        req_param = {
            "version": info["maxVersion"],
            "method": "streaming",
            "id": unit_id,
            "quality": quality,
            "_sid": self.session._sid,
        }
        headers = self._foto_upload_headers()

        response = self.session._get(
            url, params=req_param, headers=headers, verify=self.session._verify
        )

        # 404 = quality not available (not yet transcoded)
        # 200 + JSON error = quality condition failed
        if response.status_code == 404:
            return None
        response.raise_for_status()

        ct = response.headers.get("content-type", "")
        if "json" in ct:
            # Quality not available - the body is a JSON error
            return None

        if len(response.content) > 100:
            if dest_path is not None:
                with open(dest_path, "wb") as f:
                    f.write(response.content)
                return dest_path
            return response.content

        return None

    def download_video(
        self,
        unit_id: int,
        dest_path: str | None = None,
    ) -> bytes | str | None:
        """
        Download a video from Synology Photos.

        Uses ``SYNO.Foto.Download`` to retrieve the raw video file.
        This is the reliable way to get video content - the
        ``Streaming`` API requires server-side transcoding and
        may not be available for all videos.

        Parameters
        ----------
        unit_id : int
            The video unit ID.
        dest_path : str or None, optional
            Where to save the video. If ``None``, returns raw bytes.

        Returns
        -------
        bytes or str or None
            Raw video bytes, saved file path, or ``None`` on failure.
        """
        api_name = "SYNO.Foto.Download"
        info = self.photos_list[api_name]
        api_path = info["path"]
        url = "%s%s?api=%s" % (self.base_url, api_path, api_name)
        req_param = {
            "version": info["maxVersion"],
            "method": "download",
            "unit_id": json.dumps([unit_id]),
            "_sid": self.session._sid,
        }
        headers = self._foto_upload_headers()

        response = self.session._get(
            url, params=req_param, headers=headers, verify=self.session._verify
        )
        response.raise_for_status()

        if response.status_code == 200 and len(response.content) > 100:
            if dest_path is not None:
                with open(dest_path, "wb") as f:
                    f.write(response.content)
                return dest_path
            return response.content

        return None

    def create_folder(self,
                      name: str,
                      target_id: int = 0,
                      ) -> dict[str, object] | str:
        """
        Create a folder in the personal space.

        Parameters
        ----------
        name : str
            Folder name, without a leading slash.
        target_id : int, optional
            ID of the parent folder, as returned by ``list_folders()``.
            Default is 0 (root of the personal space).

        Returns
        -------
        dict[str, object] or str
            The create result for the folder in the personal space.

        Notes
        -----
        On DSM 7 ``target_id=0`` answers 120 ("Preserve for other purpose"):
        pass the root folder ID, that is the ``parent`` field of the folders
        returned by ``list_folders(folder_id=0)`` (3115 on the NAS tested).
        """
        api_name = "SYNO.Foto.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "create",
            "name": json.dumps(name),
            "target_id": target_id,
        }
        return self.request_data(api_name, info["path"], req_param)

    def rename_folder(self,
                      folder_id: int,
                      name: str,
                      ) -> dict[str, object] | str:
        """
        Rename a folder in the personal space.

        Parameters
        ----------
        folder_id : int
            The folder ID.
        name : str
            The new name, without a leading path.

        Returns
        -------
        dict[str, object] or str
            The rename result for the folder in the personal space.
        """
        api_name = "SYNO.Foto.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "rename",
            "id": folder_id,
            "name": json.dumps(name),
        }
        return self.request_data(api_name, info["path"], req_param)

    def delete_folder(self,
                      folder_ids: int | list[int],
                      ) -> dict[str, object] | str:
        """
        Delete one or more folders in the personal space.

        Deleting a folder removes its files, so prefer an empty folder when
        testing.

        Parameters
        ----------
        folder_ids : int or list of int
            A single folder ID or a list of IDs.

        Returns
        -------
        dict[str, object] or str
            The delete result for the one or more folders in the personal
            space.
        """
        ids = folder_ids if isinstance(folder_ids, list) else [folder_ids]
        api_name = "SYNO.Foto.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "delete",
            "id": json.dumps([int(x) for x in ids]),
        }
        return self.request_data(api_name, info["path"], req_param)

    def move_folder(self,
                    folder_id: int,
                    target_folder_id: int,
                    action: str = "skip",
                    ) -> dict[str, object] | str:
        """
        Move a folder under another folder in the personal space.

        Parameters
        ----------
        folder_id : int
            The folder ID to move.
        target_folder_id : int
            The destination folder ID.
        action : str, optional
            What to do when the destination already holds the same name.
            Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The move result for the folder under another folder in the personal
            space.

        Notes
        -----
        ``id`` is a scalar here, not a JSON array: sending a list is rejected
        with error 120 (type).
        """
        api_name = "SYNO.Foto.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "move",
            "id": folder_id,
            "target_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def copy_items(self,
                   item_ids: int | list[int],
                   target_folder_id: int,
                   action: str = "skip",
                   ) -> dict[str, object] | str:
        """
        Copy one or more items into another folder.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.
        target_folder_id : int
            The destination folder ID.
        action : str, optional
            What to do on a name clash. Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The copy result for the one or more items into another folder.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "copy",
            "id": json.dumps([int(x) for x in ids]),
            "target_folder_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def move_items(self,
                   item_ids: int | list[int],
                   target_folder_id: int,
                   action: str = "skip",
                   ) -> dict[str, object] | str:
        """
        Move one or more items into another folder.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.
        target_folder_id : int
            The destination folder ID.
        action : str, optional
            What to do on a name clash. Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The move result for the one or more items into another folder.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "move",
            "id": json.dumps([int(x) for x in ids]),
            "target_folder_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def rename_item(self,
                    item_id: int,
                    name: str,
                    ) -> dict[str, object] | str:
        """
        Rename a single item.

        Parameters
        ----------
        item_id : int
            The item ID.
        name : str
            The new file name. Pass it WITHOUT the extension: the API appends
            the original one, so ``name="holiday"`` on ``IMG_1.jpg`` yields
            ``holiday.jpg``, while ``name="holiday.jpg"`` yields
            ``holiday.jpg.jpg``.

        Returns
        -------
        dict[str, object] or str
            The rename result for the single item.
        """
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "rename",
            "id": item_id,
            "name": json.dumps(name),
        }
        return self.request_data(api_name, info["path"], req_param)

    def delete_items(self,
                     item_ids: int | list[int],
                     ) -> dict[str, object] | str:
        """
        Delete one or more items from the personal space.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.

        Returns
        -------
        dict[str, object] or str
            The delete result for the one or more items from the personal
            space.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "delete",
            "id": json.dumps([int(x) for x in ids]),
        }
        return self.request_data(api_name, info["path"], req_param)

    def get_item_exif(self,
                      item_id: int,
                      ) -> dict[str, object] | str:
        """
        Read the EXIF block of a single item.

        Parameters
        ----------
        item_id : int
            The item ID.

        Returns
        -------
        dict[str, object] or str
            The EXIF block of a single item.
        """
        api_name = "SYNO.Foto.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_exif",
            "id": json.dumps([item_id]),
        }
        return self.request_data(api_name, info["path"], req_param)

    def create_team_folder(self,
                           name: str,
                           target_id: int = 1,
                           ) -> dict[str, object] | str:
        """
        Create a folder in the shared space.

        Parameters
        ----------
        name : str
            Folder name, without a leading slash.
        target_id : int, optional
            ID of the parent folder in the shared space. Default is 1 (root).

        Returns
        -------
        dict[str, object] or str
            The create result for the folder in the shared space.
        """
        api_name = "SYNO.FotoTeam.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "create",
            "name": json.dumps(name),
            "target_id": target_id,
        }
        return self.request_data(api_name, info["path"], req_param)

    def rename_team_folder(self,
                           folder_id: int,
                           name: str,
                           ) -> dict[str, object] | str:
        """
        Rename a folder in the shared space.

        Parameters
        ----------
        folder_id : int
            The folder ID.
        name : str
            The new name, without a leading path.

        Returns
        -------
        dict[str, object] or str
            The rename result for the folder in the shared space.
        """
        api_name = "SYNO.FotoTeam.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "rename",
            "id": folder_id,
            "name": json.dumps(name),
        }
        return self.request_data(api_name, info["path"], req_param)

    def delete_team_folder(self,
                           folder_ids: int | list[int],
                           ) -> dict[str, object] | str:
        """
        Delete one or more folders in the shared space.

        Deleting a folder removes the files it contains, so prefer an empty
        folder when testing.

        Parameters
        ----------
        folder_ids : int or list of int
            A single folder ID or a list of IDs.

        Returns
        -------
        dict[str, object] or str
            The delete result for the one or more folders in the shared space.
        """
        ids = folder_ids if isinstance(folder_ids, list) else [folder_ids]
        api_name = "SYNO.FotoTeam.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "delete",
            "id": json.dumps([int(x) for x in ids]),
        }
        return self.request_data(api_name, info["path"], req_param)

    def move_team_folder(self,
                         folder_id: int,
                         target_folder_id: int,
                         action: str = "skip",
                         ) -> dict[str, object] | str:
        """
        Move a folder under another folder in the shared space.

        Parameters
        ----------
        folder_id : int
            The folder ID to move.
        target_folder_id : int
            The destination folder ID.
        action : str, optional
            What to do when the destination already holds the same name.
            Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The move result for the folder under another folder in the shared
            space.

        Notes
        -----
        As in the personal space, ``id`` is a scalar here: a JSON array is
        rejected with error 120 (type).
        """
        api_name = "SYNO.FotoTeam.Browse.Folder"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "move",
            "id": folder_id,
            "target_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def count_team_units(self,
                         folder_id: int = 1,
                         ) -> dict[str, object] | str:
        """
        Count photo and video items in a shared space folder.

        Parameters
        ----------
        folder_id : int, optional
            The folder ID in the shared space. Default is 1 (root).

        Returns
        -------
        dict[str, object] or str
            The number of photo and video items in a shared space folder.

        Notes
        -----
        Like ``count_units`` in the personal space, this uses
        ``SYNO.FotoTeam.Browse.Item`` ``count`` and not
        ``SYNO.FotoTeam.Browse.Unit``, whose count returns zero.
        """
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "count",
            "folder_id": folder_id,
        }
        return self.request_data(api_name, info["path"], req_param)

    def copy_team_items(self,
                        item_ids: int | list[int],
                        target_folder_id: int,
                        action: str = "skip",
                        ) -> dict[str, object] | str:
        """
        Copy one or more items into another shared space folder.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.
        target_folder_id : int
            The destination folder ID in the shared space.
        action : str, optional
            What to do on a name clash. Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The copy result for the one or more items into another shared space
            folder.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "copy",
            "id": json.dumps([int(x) for x in ids]),
            "target_folder_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def move_team_items(self,
                        item_ids: int | list[int],
                        target_folder_id: int,
                        action: str = "skip",
                        ) -> dict[str, object] | str:
        """
        Move one or more items into another shared space folder.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.
        target_folder_id : int
            The destination folder ID in the shared space.
        action : str, optional
            What to do on a name clash. Default is ``"skip"``.

        Returns
        -------
        dict[str, object] or str
            The move result for the one or more items into another shared space
            folder.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "move",
            "id": json.dumps([int(x) for x in ids]),
            "target_folder_id": target_folder_id,
            "action": json.dumps(action),
        }
        return self.request_data(api_name, info["path"], req_param)

    def rename_team_item(self,
                         item_id: int,
                         name: str,
                         ) -> dict[str, object] | str:
        """
        Rename a single item in the shared space.

        Parameters
        ----------
        item_id : int
            The item ID.
        name : str
            The new file name, without the extension: the API appends the
            original one, as in the personal space.

        Returns
        -------
        dict[str, object] or str
            The rename result for the single item in the shared space.
        """
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "rename",
            "id": item_id,
            "name": json.dumps(name),
        }
        return self.request_data(api_name, info["path"], req_param)

    def delete_team_items(self,
                          item_ids: int | list[int],
                          ) -> dict[str, object] | str:
        """
        Delete one or more items from the shared space.

        Parameters
        ----------
        item_ids : int or list of int
            A single item ID or a list of IDs.

        Returns
        -------
        dict[str, object] or str
            The delete result for the one or more items from the shared space.
        """
        ids = item_ids if isinstance(item_ids, list) else [item_ids]
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "delete",
            "id": json.dumps([int(x) for x in ids]),
        }
        return self.request_data(api_name, info["path"], req_param)

    def get_team_item_exif(self,
                           item_id: int,
                           ) -> dict[str, object] | str:
        """
        Read the EXIF block of a single shared space item.

        Parameters
        ----------
        item_id : int
            The item ID.

        Returns
        -------
        dict[str, object] or str
            The EXIF block of a single shared space item.
        """
        api_name = "SYNO.FotoTeam.Browse.Item"
        info = self.photos_list[api_name]
        req_param = {
            "version": info["maxVersion"],
            "method": "get_exif",
            "id": json.dumps([item_id]),
        }
        return self.request_data(api_name, info["path"], req_param)


class PhotosExtras(base_api.BaseApi):
    """
    Photos: the uncovered namespaces.

    That is photo requests, public sharing, notifications, thumbnail
    regeneration, background activity, download, search with filters,
    streaming, thumbnails and converted uploads.

    Uses the full API list (``gen_list``).
    """

    def _photos_call(self,
                     api_name: str,
                     method: str,
                     api_version: int,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Call a Photos namespace on a given version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.FotoTeam.Search.Search``.
        method : str
            Method name.
        api_version : int
            API version.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of a Photos namespace on a given version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def foto_backgroundtask_file_copy(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Copy a file of the background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The copy result for the file of the background task.
        """
        return self._photos_call('SYNO.Foto.BackgroundTask.File', 'copy', 1,
                                 **params)

    def foto_backgroundtask_file_delete(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Delete a file of the background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the file of the background task.
        """
        return self._photos_call('SYNO.Foto.BackgroundTask.File', 'delete', 1,
                                 **params)

    def foto_backgroundtask_file_move(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Move a file of the background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The move result for the file of the background task.
        """
        return self._photos_call('SYNO.Foto.BackgroundTask.File', 'move', 1,
                                 **params)

    def foto_development_admin_refetch_geocoding(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Refetch the geocoding data.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the geocoding data is refetched.
        """
        return self._photos_call('SYNO.Foto.Development.Admin', 'refetch_geocoding', 1,
                                 **params)

    def foto_development_admin_regenerate_concept_album(self,
                                                        **params: object,
                                                        ) -> dict[str, object] | str:
        """
        Regenerate the concept album.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the concept album is regenerated.
        """
        return self._photos_call('SYNO.Foto.Development.Admin', 'regenerate_concept_album', 1,
                                 **params)

    def foto_development_admin_update_concept_threshold(self,
                                                        **params: object,
                                                        ) -> dict[str, object] | str:
        """
        Update the concept threshold.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the concept threshold.
        """
        return self._photos_call('SYNO.Foto.Development.Admin', 'update_concept_threshold', 1,
                                 **params)

    def foto_notification_subscribe(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Subscribe to the notifications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The subscribe result for the to the notifications.
        """
        return self._photos_call('SYNO.Foto.Notification', 'subscribe', 1,
                                 **params)

    def foto_notification_unsubscribe(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Unsubscribe from the notifications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unsubscribe result for the from the notifications.
        """
        return self._photos_call('SYNO.Foto.Notification', 'unsubscribe', 1,
                                 **params)

    def foto_photorequest_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create a photo request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the photo request.
        """
        return self._photos_call('SYNO.Foto.PhotoRequest', 'create', 1,
                                 **params)

    def foto_photorequest_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete a photo request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the photo request.
        """
        return self._photos_call('SYNO.Foto.PhotoRequest', 'delete', 1,
                                 **params)

    def foto_photorequest_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get a photo request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The photo request.
        """
        return self._photos_call('SYNO.Foto.PhotoRequest', 'get', 1,
                                 **params)

    def foto_photorequest_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the photo requests.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The photo requests.
        """
        return self._photos_call('SYNO.Foto.PhotoRequest', 'list', 1,
                                 **params)

    def foto_photorequest_update(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Update a photo request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the photo request.
        """
        return self._photos_call('SYNO.Foto.PhotoRequest', 'update', 1,
                                 **params)

    def foto_publicsharing_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the public sharing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The public sharing.
        """
        return self._photos_call('SYNO.Foto.PublicSharing', 'get', 1,
                                 **params)

    def foto_publicsharing_get_album_cover(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Get the album cover of the public sharing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The album cover of the public sharing.
        """
        return self._photos_call('SYNO.Foto.PublicSharing', 'get_album_cover', 1,
                                 **params)

    def foto_publicsharing_get_ui_string(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the UI strings of the public sharing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The UI strings of the public sharing.
        """
        return self._photos_call('SYNO.Foto.PublicSharing', 'get_ui_string', 1,
                                 **params)

    def foto_regeneratepreview_list_regenerating(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        List the previews being regenerated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The previews being regenerated under ``data`` (``list``).
        """
        return self._photos_call('SYNO.Foto.RegeneratePreview', 'list_regenerating', 1,
                                 **params)

    def foto_regeneratepreview_regenerate_preview_by_nas(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        Regenerate the previews on the NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The regenerate result for the previews on the NAS.
        """
        return self._photos_call('SYNO.Foto.RegeneratePreview', 'regenerate_preview_by_nas', 1,
                                 **params)

    def foto_regeneratepreview_restore_from_regenerating(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        Restore the previews being regenerated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for the previews being regenerated.
        """
        return self._photos_call('SYNO.Foto.RegeneratePreview', 'restore_from_regenerating', 1,
                                 **params)

    def foto_regeneratepreview_set_regenerating(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Set the previews as regenerating.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the previews as regenerating.
        """
        return self._photos_call('SYNO.Foto.RegeneratePreview', 'set_regenerating', 1,
                                 **params)

    def foto_udc_send_event(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Send a UDC event.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result for the UDC event.
        """
        return self._photos_call('SYNO.Foto.Udc', 'send_event', 1,
                                 **params)

    def foto_upload_convertedfile_upload(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Upload a converted file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the converted file.
        """
        return self._photos_call('SYNO.Foto.Upload.ConvertedFile', 'upload', 5,
                                 **params)

    def foto_upload_convertedfile_list_convert_needed(self,
                                                      **params: object,
                                                      ) -> dict[str, object] | str:
        """
        List the files that need a conversion.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The files that need a conversion.
        """
        return self._photos_call('SYNO.Foto.Upload.ConvertedFile', 'list_convert_needed', 5,
                                 **params)

    def foto_upload_convertedfile_set_broken(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Mark a converted file as broken.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mark result for the converted file as broken.
        """
        return self._photos_call('SYNO.Foto.Upload.ConvertedFile', 'set_broken', 5,
                                 **params)

    def foto_upload_face_upload(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Upload the face data.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the face data.
        """
        return self._photos_call('SYNO.Foto.Upload.Face', 'upload', 1,
                                 **params)

    def foto_upload_photorequestitem_upload(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Upload a photo request item.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the photo request item.
        """
        return self._photos_call('SYNO.Foto.Upload.PhotoRequestItem', 'upload', 3,
                                 **params)

    def foto_team_backgroundtask_file_copy(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Copy a file of the shared background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The copy result for the file of the shared background task.
        """
        return self._photos_call('SYNO.FotoTeam.BackgroundTask.File', 'copy', 1,
                                 **params)

    def foto_team_backgroundtask_file_delete(self,
                                             **params: object,
                                             ) -> dict[str, object] | str:
        """
        Delete a file of the shared background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the file of the shared background task.
        """
        return self._photos_call('SYNO.FotoTeam.BackgroundTask.File', 'delete', 1,
                                 **params)

    def foto_team_backgroundtask_file_move(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Move a file of the shared background task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The move result for the file of the shared background task.
        """
        return self._photos_call('SYNO.FotoTeam.BackgroundTask.File', 'move', 1,
                                 **params)

    def foto_team_browse_diff_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the difference of the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The difference of the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Browse.Diff', 'get', 7,
                                 **params)

    def foto_team_browse_diff_get_version(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Get the version of the shared space difference.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The version of the shared space difference.
        """
        return self._photos_call('SYNO.FotoTeam.Browse.Diff', 'get_version', 7,
                                 **params)

    def foto_team_browse_diff_list_item(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        List the items of the shared space difference.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The items of the shared space difference.
        """
        return self._photos_call('SYNO.FotoTeam.Browse.Diff', 'list_item', 7,
                                 **params)

    def foto_team_browse_diff_list(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        List the differences of the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The differences of the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Browse.Diff', 'list', 7,
                                 **params)

    def foto_team_download_download(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Download items from the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the items from the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Download', 'download', 2,
                                 **params)

    def foto_team_download_calculate_cache_size(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        Calculate the size of the download cache.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The calculate result for the size of the download cache.
        """
        return self._photos_call('SYNO.FotoTeam.Download', 'calculate_cache_size', 2,
                                 **params)

    def foto_team_download_clear_cache(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Clear the download cache.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result for the download cache.
        """
        return self._photos_call('SYNO.FotoTeam.Download', 'clear_cache', 2,
                                 **params)

    def foto_team_download_convert(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Convert the items for the download.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The convert result for the items for the download.
        """
        return self._photos_call('SYNO.FotoTeam.Download', 'convert', 2,
                                 **params)

    def foto_team_download_get_cache_status(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Get the status of the download cache.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the download cache.
        """
        return self._photos_call('SYNO.FotoTeam.Download', 'get_cache_status', 2,
                                 **params)

    def foto_team_regeneratepreview_list_regenerating(self,
                                                      **params: object,
                                                      ) -> dict[str, object] | str:
        """
        List the shared previews being regenerated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared previews being regenerated.
        """
        return self._photos_call('SYNO.FotoTeam.RegeneratePreview', 'list_regenerating', 1,
                                 **params)

    def foto_team_regeneratepreview_regenerate_preview_by_nas(self,
                                                              **params: object,
                                                              ) -> dict[str, object] | str:
        """
        Regenerate the shared previews on the NAS.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The regenerate result for the shared previews on the NAS.
        """
        return self._photos_call('SYNO.FotoTeam.RegeneratePreview', 'regenerate_preview_by_nas', 1,
                                 **params)

    def foto_team_regeneratepreview_restore_from_regenerating(self,
                                                              **params: object,
                                                              ) -> dict[str, object] | str:
        """
        Restore the shared previews being regenerated.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for the shared previews being regenerated.
        """
        return self._photos_call('SYNO.FotoTeam.RegeneratePreview', 'restore_from_regenerating', 1,
                                 **params)

    def foto_team_regeneratepreview_set_regenerating(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Set the shared previews as regenerating.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the shared previews as regenerating.
        """
        return self._photos_call('SYNO.FotoTeam.RegeneratePreview', 'set_regenerating', 1,
                                 **params)

    def foto_team_search_filter_list(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the search filters of the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search filters of the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Filter', 'list', 4,
                                 **params)

    def foto_team_search_filter_list_in_similar(self,
                                                **params: object,
                                                ) -> dict[str, object] | str:
        """
        List the search filters of a similar search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search filters of a similar search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Filter', 'list_in_similar', 4,
                                 **params)

    def foto_team_search_search_count_item(self,
                                           **params: object,
                                           ) -> dict[str, object] | str:
        """
        Count the items found by a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The number of items found by a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'count_item', 7,
                                 **params)

    def foto_team_search_search_get_geocoding(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Get the geocoding of a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The geocoding of a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'get_geocoding', 7,
                                 **params)

    def foto_team_search_search_get_search_timeline(self,
                                                    **params: object,
                                                    ) -> dict[str, object] | str:
        """
        Get the timeline of a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The timeline of a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'get_search_timeline', 7,
                                 **params)

    def foto_team_search_search_list_basic_timeline_info(self,
                                                         **params: object,
                                                         ) -> dict[str, object] | str:
        """
        List the basic timeline of a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The basic timeline of a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'list_basic_timeline_info', 7,
                                 **params)

    def foto_team_search_search_list_item(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        List the items found by a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The items found by a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'list_item', 7,
                                 **params)

    def foto_team_search_search_suggest(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the suggestions of a search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The suggestions of a search.
        """
        return self._photos_call('SYNO.FotoTeam.Search.Search', 'suggest', 7,
                                 **params)

    def foto_team_sharing_folderbatchpermission_update_all_by_member(self,
                                                                     **params: object,
                                                                     ) -> dict[str, object] | str:
        """
        Update the folder permissions for every member.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the folder permissions for every member.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderBatchPermission', 'update_all_by_member', 1,
                                 **params)

    def foto_team_sharing_folderbatchpermission_update_by_member(self,
                                                                 **params: object,
                                                                 ) -> dict[str, object] | str:
        """
        Update the folder permissions by member.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the folder permissions by member.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderBatchPermission', 'update_by_member', 1,
                                 **params)

    def foto_team_sharing_folderpermission_get_config(self,
                                                      **params: object,
                                                      ) -> dict[str, object] | str:
        """
        Get the folder permission configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The folder permission configuration.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderPermission', 'get_config', 1,
                                 **params)

    def foto_team_sharing_folderpermission_get_folder_link(self,
                                                           **params: object,
                                                           ) -> dict[str, object] | str:
        """
        Get the link of a shared folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The link of a shared folder.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderPermission', 'get_folder_link', 1,
                                 **params)

    def foto_team_sharing_folderpermission_set_config(self,
                                                      **params: object,
                                                      ) -> dict[str, object] | str:
        """
        Set the folder permission configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the folder permission configuration.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderPermission', 'set_config', 1,
                                 **params)

    def foto_team_sharing_folderpermission_update(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Update the folder permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the folder permissions.
        """
        return self._photos_call('SYNO.FotoTeam.Sharing.FolderPermission', 'update', 1,
                                 **params)

    def foto_team_streaming_streaming(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Stream an item from the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stream result for the item from the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Streaming', 'streaming', 2,
                                 **params)

    def foto_team_thumbnail_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get a thumbnail from the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The thumbnail from the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Thumbnail', 'get', 2,
                                 **params)

    def foto_team_upload_convertedfile_upload(self,
                                              **params: object,
                                              ) -> dict[str, object] | str:
        """
        Upload a converted file to the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the converted file to the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Upload.ConvertedFile', 'upload', 5,
                                 **params)

    def foto_team_upload_convertedfile_list_convert_needed(self,
                                                           **params: object,
                                                           ) -> dict[str, object] | str:
        """
        List the shared files that need a conversion.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared files that need a conversion.
        """
        return self._photos_call('SYNO.FotoTeam.Upload.ConvertedFile', 'list_convert_needed', 5,
                                 **params)

    def foto_team_upload_convertedfile_set_broken(self,
                                                  **params: object,
                                                  ) -> dict[str, object] | str:
        """
        Mark a shared converted file as broken.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mark result for the shared converted file as broken.
        """
        return self._photos_call('SYNO.FotoTeam.Upload.ConvertedFile', 'set_broken', 5,
                                 **params)

    def foto_team_upload_face_upload(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Upload the face data to the shared space.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result for the face data to the shared space.
        """
        return self._photos_call('SYNO.FotoTeam.Upload.Face', 'upload', 1,
                                 **params)
