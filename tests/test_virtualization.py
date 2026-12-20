"""Unit tests for the Virtualization task list wrapper."""

import unittest
from unittest.mock import MagicMock, patch

from synology_api.virtualization import Virtualization


def _make_instance(response):
    """Create a Virtualization instance with a mocked auth session."""
    with patch('synology_api.virtualization.base_api.BaseApi.__init__', return_value=None):
        instance = Virtualization.__new__(Virtualization)

    instance.file_station_list = {
        'SYNO.Virtualization.API.Task.Info': {'path': 'entry.cgi', 'maxVersion': 1},
    }
    instance.request_data = MagicMock(return_value=response)
    instance._taskid_list = []
    return instance


class TestVirtualizationTaskList(unittest.TestCase):
    """Tests for the get_task_list response handling."""

    def test_task_list_returns_ids_from_response_data(self):
        response = {
            'success': True,
            'data': {'tasks': ['task-1', 'task-2']},
        }
        instance = _make_instance(response)

        result = instance.get_task_list()

        self.assertEqual(result, ['task-1', 'task-2'])
        self.assertEqual(instance._taskid_list, ['task-1', 'task-2'])
        instance.request_data.assert_called_once_with(
            'SYNO.Virtualization.API.Task.Info',
            'entry.cgi',
            {'version': 1, 'method': 'list'},
        )

    def test_task_list_preserves_unexpected_response(self):
        response = {'success': True, 'data': {'other': []}}
        instance = _make_instance(response)

        result = instance.get_task_list()

        self.assertEqual(result, response)
        self.assertEqual(instance._taskid_list, response)


if __name__ == '__main__':
    unittest.main()
