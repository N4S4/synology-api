"""Unit tests for SysInfo request construction."""

import unittest
from unittest.mock import MagicMock, patch

from synology_api.core_sys_info import SysInfo


API_LIST = {
    'SYNO.Core.Network.Router.Gateway.List': {'path': 'entry.cgi',
                                              'maxVersion': 1},
    'SYNO.Core.Network.IPv6.Router': {'path': 'entry.cgi', 'maxVersion': 1},
    'SYNO.Core.Directory.Domain': {'path': 'entry.cgi', 'maxVersion': 3},
}


def _make_instance():
    """Create a SysInfo instance with mocked auth/session."""
    with patch('synology_api.core_sys_info.base_api.BaseApi.__init__',
               return_value=None):
        instance = SysInfo.__new__(SysInfo)

    instance.core_list = API_LIST
    instance.request_data = MagicMock(
        return_value={'success': True, 'data': {}})
    return instance


class TestSysInfo(unittest.TestCase):
    """Tests for the network and directory request contracts."""

    def setUp(self):
        self.instance = _make_instance()

    def assert_request(self, api_name, params):
        self.instance.request_data.assert_called_with(
            api_name,
            API_LIST[api_name]['path'],
            params,
        )

    def test_network_topology_reads_the_gateway_list(self):
        self.instance.network_topology()
        self.assert_request(
            'SYNO.Core.Network.Router.Gateway.List',
            {'version': 1, 'method': 'get', 'iptype': 'ipv4', 'type': 'wan'},
        )

    def test_network_ipv6tunnel_sends_the_wan_interface(self):
        self.instance.network_ipv6tunnel(wan='eth0')
        self.assert_request(
            'SYNO.Core.Network.IPv6.Router',
            {'version': 1, 'method': 'get', 'wan': 'eth0'},
        )

    def test_network_ipv6tunnel_defaults_to_the_gateway_interface(self):
        self.instance.request_data = MagicMock(side_effect=[
            {'success': True, 'data': {'configs': [{'ifname': 'ovs_eth0'}]}},
            {'success': True, 'data': {}},
        ])

        self.instance.network_ipv6tunnel()

        self.assert_request(
            'SYNO.Core.Network.IPv6.Router',
            {'version': 1, 'method': 'get', 'wan': 'ovs_eth0'},
        )

    def test_network_ipv6tunnel_rejects_an_empty_gateway_list(self):
        self.instance.request_data = MagicMock(
            return_value={'success': True, 'data': {'configs': []}})

        with self.assertRaises(ValueError):
            self.instance.network_ipv6tunnel()

    def test_directory_domain_info_clamps_the_version(self):
        self.instance.directory_domain_info()
        self.assert_request(
            'SYNO.Core.Directory.Domain',
            {'version': 1, 'method': 'get'},
        )

    def test_domain_info_is_an_alias_of_directory_domain_info(self):
        self.instance.domain_info()
        self.assert_request(
            'SYNO.Core.Directory.Domain',
            {'version': 1, 'method': 'get'},
        )


if __name__ == '__main__':
    unittest.main()
