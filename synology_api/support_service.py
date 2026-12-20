"""
Synology Support Service: support service settings.

Module created by the probe on the NAS: the package exposes only the
``SYNO.SupportService.Setting`` namespace as a reachable API.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class SupportService(base_api.BaseApi):
    """
    Support Service settings.
    """

    def _rest_call(self,
                   api_name: str,
                   method: str,
                   api_version: int,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Call a namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.SupportService.Setting``.
        method : str
            Method name.
        api_version : int
            API version confirmed by probe.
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
        return self.request_data(api_name, info['path'], req_param)

    def sup_setting_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the Support Service settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Support Service settings, with ``fast_support``.
        """
        return self._rest_call('SYNO.SupportService.Setting', 'get', 1,
                               **params)
