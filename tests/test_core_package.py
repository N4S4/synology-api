"""Unit tests for the Package upgrade and feasibility calls."""

import unittest
from unittest.mock import MagicMock, patch

from synology_api.core_package import Package


def _make_instance(response):
    """Create a Package instance with a mocked auth session."""
    with patch(
        'synology_api.core_package.base_api.BaseApi.__init__', return_value=None
    ):
        instance = Package.__new__(Package)

    instance.core_list = {
        'SYNO.Core.Package.Installation': {
            'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 2},
        'SYNO.Core.Package': {
            'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 2},
        'SYNO.Core.Package.Setting': {
            'path': 'entry.cgi', 'minVersion': 1, 'maxVersion': 1},
    }
    instance.request_data = MagicMock(return_value=response)
    return instance


class TestUpgradePackageQuick(unittest.TestCase):
    """Tests for upgrade_package_quick."""

    def test_sends_the_same_call_as_package_center(self):
        response = {
            'success': True,
            'data': {
                'progress': 1e-05,
                'taskid': '@SYNOPKG_DOWNLOAD_LogCenter',
            },
        }
        instance = _make_instance(response)

        result = instance.upgrade_package_quick('LogCenter', '/volume1')

        self.assertEqual(result, response)
        instance.request_data.assert_called_once_with(
            'SYNO.Core.Package.Installation',
            'entry.cgi',
            {
                'method': 'upgrade',
                'version': 1,
                'name': 'LogCenter',
                'blqinst': True,
                'volume_path': '/volume1',
                'is_syno': True,
                'beta': False,
                'installrunpackage': True,
            },
        )

    def test_keeps_the_flags_it_is_given(self):
        instance = _make_instance({'success': True, 'data': {}})

        instance.upgrade_package_quick(
            'WebDAVServer', '/volume2', blqinst=False,
            installrunpackage=False, beta=True, is_syno=False,
        )

        params = instance.request_data.call_args.args[2]
        self.assertEqual(params['name'], 'WebDAVServer')
        self.assertEqual(params['volume_path'], '/volume2')
        self.assertFalse(params['blqinst'])
        self.assertFalse(params['installrunpackage'])
        self.assertTrue(params['beta'])
        self.assertFalse(params['is_syno'])


class TestFeasibilityCheckInstall(unittest.TestCase):
    """Tests for feasibility_check_install."""

    def test_uses_the_core_package_namespace(self):
        response = {'success': True}
        instance = _make_instance(response)

        result = instance.feasibility_check_install(
            ['LogCenter', 'WebDAVServer']
        )

        self.assertEqual(result, response)
        instance.request_data.assert_called_once_with(
            'SYNO.Core.Package',
            'entry.cgi',
            {
                'method': 'feasibility_check',
                'version': 1,
                'type': 'install_check',
                'packages': '["LogCenter", "WebDAVServer"]',
            },
        )


if __name__ == '__main__':
    unittest.main()
