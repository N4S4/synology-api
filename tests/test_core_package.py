"""Unit tests for CorePackage request construction."""

import json
import unittest
from unittest.mock import MagicMock, patch

from synology_api.core_package import Package


API_LIST = {
    'SYNO.Core.Package': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 2},
    'SYNO.Core.Package.Server': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Core.Package.Setting': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Core.Package.Setting.Volume': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Core.Package.Info': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Core.Package.Installation': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Core.Package.Installation.Download': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    'SYNO.Package': {'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
}


def _make_instance():
    """Create a Package instance with mocked auth/session."""
    with patch('synology_api.core_package.base_api.BaseApi.__init__', return_value=None):
        instance = Package.__new__(Package)

    instance.core_list = API_LIST
    instance.request_data = MagicMock(
        return_value={'success': True, 'data': {}})
    instance.gen_list = API_LIST
    instance._sid = 'test-sid'
    instance.base_url = 'https://nas.example/webapi/'
    instance.session = MagicMock()
    instance.session._syno_token = 'test-token'
    return instance


class TestCorePackage(unittest.TestCase):
    """Tests for Package request contracts."""

    def setUp(self):
        self.instance = _make_instance()

    def assert_request(self, api_name, params):
        self.instance.request_data.assert_called_once_with(
            api_name,
            API_LIST[api_name]['path'],
            params,
        )

    def test_list_installed_request_contract(self):
        """Test list_installed sends correct parameters."""
        self.instance.list_installed()
        self.assert_request(
            'SYNO.Core.Package',
            {
                'method': 'list',
                'version': API_LIST['SYNO.Core.Package']['maxVersion'],
                'ignore_hidden': False,
                'additional': '[]',
            },
        )

    def test_list_installed_with_additional_fields(self):
        """Test list_installed includes additional fields in request."""
        additional = ['status', 'available_operation', 'status_sketch']
        self.instance.list_installed(additional=additional)
        self.assert_request(
            'SYNO.Core.Package',
            {
                'method': 'list',
                'version': API_LIST['SYNO.Core.Package']['maxVersion'],
                'ignore_hidden': False,
                'additional': json.dumps(additional),
            },
        )

    def test_list_installed_with_ignore_hidden(self):
        """Test list_installed respects ignore_hidden parameter."""
        self.instance.list_installed(ignore_hidden=True)
        self.assert_request(
            'SYNO.Core.Package',
            {
                'method': 'list',
                'version': API_LIST['SYNO.Core.Package']['maxVersion'],
                'ignore_hidden': True,
                'additional': '[]',
            },
        )

    def test_list_installable_request_contract(self):
        """Test list_installable sends correct parameters."""
        self.instance.list_installable()
        self.assert_request(
            'SYNO.Core.Package.Server',
            {
                'method': 'list',
                'version': API_LIST['SYNO.Core.Package.Server']['maxVersion'],
                'blforcereload': False,
                'blloadothers': False,
            },
        )

    def test_get_package_request_contract(self):
        """Test get_package sends correct parameters."""
        self.instance.get_package('PlexMediaServer')
        self.assert_request(
            'SYNO.Core.Package',
            {
                'method': 'get',
                'version': API_LIST['SYNO.Core.Package']['minVersion'],
                'id': 'PlexMediaServer',
                'additional': '[]',
            },
        )

    def test_get_package_with_additional_fields(self):
        """Test get_package includes additional fields in request."""
        additional = ['status', 'dsm_apps', 'status_sketch']
        self.instance.get_package('PlexMediaServer', additional=additional)
        self.assert_request(
            'SYNO.Core.Package',
            {
                'method': 'get',
                'version': API_LIST['SYNO.Core.Package']['minVersion'],
                'id': 'PlexMediaServer',
                'additional': json.dumps(additional),
            },
        )


class TestCorePackageDocumentation(unittest.TestCase):
    """Tests for Package documentation requirements from issue."""

    def test_list_installed_docstring_mentions_status_sketch(self):
        """Test that list_installed docstring documents status_sketch parameter."""
        docstring = Package.list_installed.__doc__
        self.assertIsNotNone(docstring, "list_installed should have a docstring")
        self.assertIn('status_sketch', docstring,
                      "list_installed docstring should mention status_sketch")

    def test_list_installed_docstring_mentions_available_operation(self):
        """Test that list_installed docstring documents available_operation field."""
        docstring = Package.list_installed.__doc__
        self.assertIsNotNone(docstring, "list_installed should have a docstring")
        self.assertIn('available_operation', docstring,
                      "list_installed docstring should mention available_operation")

    def test_list_installed_docstring_mentions_30_minute_cache_requirement(self):
        """Test that list_installed docstring documents 30-minute cache requirement."""
        docstring = Package.list_installed.__doc__
        self.assertIsNotNone(docstring, "list_installed should have a docstring")
        self.assertIn('30', docstring,
                      "list_installed docstring should mention 30-minute cache requirement")

    def test_get_package_docstring_mentions_available_operation(self):
        """Test that get_package docstring documents available_operation field."""
        docstring = Package.get_package.__doc__
        self.assertIsNotNone(docstring, "get_package should have a docstring")
        self.assertIn('available_operation', docstring,
                      "get_package docstring should mention available_operation")

    def test_get_package_docstring_mentions_30_minute_cache_requirement(self):
        """Test that get_package docstring documents 30-minute cache requirement."""
        docstring = Package.get_package.__doc__
        self.assertIsNotNone(docstring, "get_package should have a docstring")
        self.assertIn('30', docstring,
                      "get_package docstring should mention 30-minute cache requirement")

    def test_list_installable_docstring_mentions_upgrade_info(self):
        """Test that list_installable docstring documents upgrade info availability."""
        docstring = Package.list_installable.__doc__
        self.assertIsNotNone(docstring, "list_installable should have a docstring")
        # Check for mention of upgrade/available_operation in relation to cache
        self.assertTrue(
            '30' in docstring or 'minute' in docstring.lower() or 'cache' in docstring.lower(),
            "list_installable docstring should mention cache timing for upgrade info"
        )
