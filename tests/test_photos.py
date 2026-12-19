"""Unit tests for Synology Photos request contracts."""

import json
import unittest
from unittest.mock import MagicMock, patch

from synology_api.photos import Photos


def _make_instance():
    """Create a Photos instance with mocked auth/session."""
    with patch('synology_api.photos.base_api.BaseApi.__init__', return_value=None):
        instance = Photos.__new__(Photos)

    instance.photos_list = {
        'SYNO.Foto.Browse.Item': {'path': 'entry.cgi', 'maxVersion': 1},
        'SYNO.FotoTeam.Browse.Item': {'path': 'entry.cgi', 'maxVersion': 1},
    }
    instance.request_data = MagicMock(
        return_value={'success': True, 'data': {'list': []}})
    return instance


class TestPhotos(unittest.TestCase):
    """Tests for Photos methods."""

    def setUp(self):
        self.instance = _make_instance()

    def test_list_item_in_folders_requires_folder_id(self):
        with self.assertRaisesRegex(ValueError, 'folder_id is required'):
            self.instance.list_item_in_folders(limit=10)

    def test_list_item_in_folders_requires_positive_limit(self):
        with self.assertRaisesRegex(ValueError, 'limit must be greater than 0'):
            self.instance.list_item_in_folders(folder_id=123, limit=0)

    def test_list_item_in_folders_sends_personal_space_request(self):
        response = self.instance.list_item_in_folders(
            folder_id=123,
            offset=5,
            limit=25,
            type='photo',
            additional=['thumbnail'],
        )

        self.assertEqual(response, {'success': True, 'data': {'list': []}})
        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'list',
                'offset': 5,
                'limit': 25,
                'folder_id': 123,
                'sort_by': 'filename',
                'sort_direction': 'desc',
                'type': 'photo',
                'additional': json.dumps(['thumbnail']),
            },
        )

    def test_list_item_in_team_folders_sends_team_space_request(self):
        self.instance.list_item_in_team_folders(
            folder_id=456,
            offset=10,
            limit=50,
            sort_by='takentime',
            sort_direction='asc',
            type='video',
            passphrase='secret',
            additional=['thumbnail', 'resolution'],
        )

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'list',
                'offset': 10,
                'limit': 50,
                'folder_id': 456,
                'sort_by': 'takentime',
                'sort_direction': 'asc',
                'type': 'video',
                'passphrase': 'secret',
                'additional': json.dumps(['thumbnail', 'resolution']),
            },
        )


class TestPhotosWriteOps(unittest.TestCase):
    """Request contracts for folder and item write operations."""

    def setUp(self):
        self.instance = _make_instance()
        self.instance.photos_list['SYNO.Foto.Browse.Folder'] = {
            'path': 'entry.cgi', 'maxVersion': 1}

    def test_create_folder_sends_parent(self):
        self.instance.create_folder(name='trips', target_id=42)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Folder',
            'entry.cgi',
            {
                'version': 1,
                'method': 'create',
                'name': json.dumps('trips'),
                'target_id': 42,
            },
        )

    def test_rename_folder_sends_scalar_id(self):
        self.instance.rename_folder(folder_id=7, name='renamed')

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Folder',
            'entry.cgi',
            {
                'version': 1,
                'method': 'rename',
                'id': 7,
                'name': json.dumps('renamed'),
            },
        )

    def test_delete_folder_wraps_single_id_in_array(self):
        self.instance.delete_folder(folder_ids=9)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Folder',
            'entry.cgi',
            {
                'version': 1,
                'method': 'delete',
                'id': json.dumps([9]),
            },
        )

    def test_move_folder_requires_scalar_id(self):
        self.instance.move_folder(folder_id=9, target_folder_id=3)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Folder',
            'entry.cgi',
            {
                'version': 1,
                'method': 'move',
                'id': 9,
                'target_id': 3,
                'action': json.dumps('skip'),
            },
        )

    def test_copy_items_sends_ids_and_action(self):
        self.instance.copy_items(item_ids=[11, 12], target_folder_id=3)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'copy',
                'id': json.dumps([11, 12]),
                'target_folder_id': 3,
                'action': json.dumps('skip'),
            },
        )

    def test_move_items_accepts_single_id(self):
        self.instance.move_items(item_ids=11, target_folder_id=3,
                                 action='overwrite')

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'move',
                'id': json.dumps([11]),
                'target_folder_id': 3,
                'action': json.dumps('overwrite'),
            },
        )

    def test_rename_item_keeps_extension_contract(self):
        self.instance.rename_item(item_id=11, name='holiday')

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'rename',
                'id': 11,
                'name': json.dumps('holiday'),
            },
        )

    def test_delete_items_wraps_single_id_in_array(self):
        self.instance.delete_items(item_ids=11)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'delete',
                'id': json.dumps([11]),
            },
        )

    def test_get_item_exif_uses_id_array(self):
        self.instance.get_item_exif(item_id=11)

        self.instance.request_data.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'get_exif',
                'id': json.dumps([11]),
            },
        )

    def test_count_units_uses_item_count_on_folder(self):
        self.instance.photos_list['SYNO.Foto.Browse.Item']['maxVersion'] = 7
        self.instance._foto_get = MagicMock(
            return_value={'data': {'count': 3}})
        self.instance.count_units(folder_id=5)

        self.instance._foto_get.assert_called_once_with(
            'SYNO.Foto.Browse.Item',
            'entry.cgi',
            {
                'version': 7,
                'method': 'count',
                'folder_id': 5,
            },
        )


class TestPhotosTeamWriteOps(unittest.TestCase):
    """Request contracts for shared space write operations."""

    def setUp(self):
        self.instance = _make_instance()
        self.instance.photos_list['SYNO.FotoTeam.Browse.Folder'] = {
            'path': 'entry.cgi', 'maxVersion': 2}

    def test_create_team_folder_defaults_to_root(self):
        self.instance.create_team_folder(name='shared')

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Folder',
            'entry.cgi',
            {
                'version': 2,
                'method': 'create',
                'name': json.dumps('shared'),
                'target_id': 1,
            },
        )

    def test_rename_team_folder_sends_scalar_id(self):
        self.instance.rename_team_folder(folder_id=4, name='new')

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Folder',
            'entry.cgi',
            {
                'version': 2,
                'method': 'rename',
                'id': 4,
                'name': json.dumps('new'),
            },
        )

    def test_delete_team_folder_wraps_single_id(self):
        self.instance.delete_team_folder(folder_ids=4)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Folder',
            'entry.cgi',
            {
                'version': 2,
                'method': 'delete',
                'id': json.dumps([4]),
            },
        )

    def test_move_team_folder_uses_scalar_id(self):
        self.instance.move_team_folder(folder_id=4, target_folder_id=1)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Folder',
            'entry.cgi',
            {
                'version': 2,
                'method': 'move',
                'id': 4,
                'target_id': 1,
                'action': json.dumps('skip'),
            },
        )

    def test_count_team_units_uses_item_count(self):
        self.instance.count_team_units(folder_id=9)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'count',
                'folder_id': 9,
            },
        )

    def test_copy_team_items_sends_ids_and_action(self):
        self.instance.copy_team_items(item_ids=[21], target_folder_id=9)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'copy',
                'id': json.dumps([21]),
                'target_folder_id': 9,
                'action': json.dumps('skip'),
            },
        )

    def test_move_team_items_accepts_single_id(self):
        self.instance.move_team_items(item_ids=21, target_folder_id=9)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'move',
                'id': json.dumps([21]),
                'target_folder_id': 9,
                'action': json.dumps('skip'),
            },
        )

    def test_rename_team_item_sends_scalar_id(self):
        self.instance.rename_team_item(item_id=21, name='holiday')

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'rename',
                'id': 21,
                'name': json.dumps('holiday'),
            },
        )

    def test_delete_team_items_wraps_single_id(self):
        self.instance.delete_team_items(item_ids=21)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'delete',
                'id': json.dumps([21]),
            },
        )

    def test_get_team_item_exif_uses_id_array(self):
        self.instance.get_team_item_exif(item_id=21)

        self.instance.request_data.assert_called_once_with(
            'SYNO.FotoTeam.Browse.Item',
            'entry.cgi',
            {
                'version': 1,
                'method': 'get_exif',
                'id': json.dumps([21]),
            },
        )


if __name__ == '__main__':
    unittest.main()
