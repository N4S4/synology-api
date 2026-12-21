"""
RADIUS Server: registered clients, block rules, interface and listening port, logs.

The methods of this module were confirmed with a probe on the NAS: for
each of them the version that answers is reported. The package namespaces do not
contain ``Core`` and would not be visible with the default filter, so
the class uses the full API list.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class RadiusServer(base_api.BaseApi):
    """
    RADIUS Server: clients, block rules, common settings and logs.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  api_version: int,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace on a specific version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.RADIUS.Common``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the called method on that version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(
            api_name, info['path'], req_param,
            method='post' if post else None)

    def radius_block_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the RADIUS block rules.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The block rules.
        """
        return self._pkg_call('SYNO.RADIUS.Block', 'get', 1,
                              **params)

    def radius_client_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the RADIUS clients.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clients under ``clients``.
        """
        return self._pkg_call('SYNO.RADIUS.Client', 'get', 1,
                              **params)

    def radius_common_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the common RADIUS server settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The common settings, including ``auth_local``, ``port`` and
            ``tls_min_version``.
        """
        return self._pkg_call('SYNO.RADIUS.Common', 'get', 1,
                              **params)

    def radius_common_network_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the RADIUS listening interfaces.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The listening interfaces under ``interface``.
        """
        return self._pkg_call('SYNO.RADIUS.Common.Network', 'get', 1,
                              **params)

    def radius_log_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the RADIUS logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The RADIUS logs.
        """
        return self._pkg_call('SYNO.RADIUS.Log', 'get', 1,
                              **params)
