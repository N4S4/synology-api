"""
WebDAV Server: common service configuration and calendars exposed via CalDAV.

The methods of this module were confirmed with a probe on the NAS: for
each of them the version that answers is reported. The package namespaces do not
contain ``Core`` and would not be visible with the default filter, so
the class uses the full API list.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class WebDAVServer(base_api.BaseApi):
    """
    WebDAV Server configuration and CalDAV calendars.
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
            Namespace, for example ``SYNO.WebDAV.Common``.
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

    def webdav_caldav_calendar_list(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the CalDAV calendars.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The CalDAV calendars under ``data['item']``.
        """
        return self._pkg_call('SYNO.WebDAV.CalDAV.Calendar', 'list', 1,
                              **params)

    def webdav_common_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the WebDAV server settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The WebDAV server settings, including ``enable_http``,
            ``enable_https``, ``http_port`` and ``https_port``.
        """
        return self._pkg_call('SYNO.WebDAV.Common', 'get', 1,
                              **params)
