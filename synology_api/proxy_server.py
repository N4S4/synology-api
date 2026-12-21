"""
Proxy Server: ACL, authentication, cache, logs, transparent proxy and WPAD autoconfiguration.

The methods of this module were confirmed with a probe on the NAS: for
each of them the version that answers is reported. The package namespaces do not
contain ``Core`` and would not be visible with the default filter, so
the class uses the full API list.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class ProxyServer(base_api.BaseApi):
    """
    Proxy Server: ACL, authentication, cache, logs, transparent proxy and WPAD.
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
            Namespace, for example ``SYNO.ProxyServer.General``.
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

    def proxy_acl_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get the Proxy Server access control rules.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The access control rules under ``rules``.
        """
        return self._pkg_call('SYNO.ProxyServer.ACL', 'get', 1,
                              **params)

    def proxy_auth_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the proxy authentication settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The authentication settings, with ``auth_enable`` and
            ``auth_word``.
        """
        return self._pkg_call('SYNO.ProxyServer.Auth', 'get', 1,
                              **params)

    def proxy_cache_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the proxy cache settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cache settings, including ``cache_enable``, ``cache_mem``
            and ``volume_list``.
        """
        return self._pkg_call('SYNO.ProxyServer.Cache', 'get', 1,
                              **params)

    def proxy_general_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the general proxy settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The general settings, with ``cache_mgr`` and ``http_port``.
        """
        return self._pkg_call('SYNO.ProxyServer.General', 'get', 1,
                              **params)

    def proxy_log_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get the proxy log settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log settings, including ``log_enable`` and
            ``log_transfer_protocol``.
        """
        return self._pkg_call('SYNO.ProxyServer.Log', 'get', 1,
                              **params)

    def proxy_transparent_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the transparent proxy setting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The transparent proxy setting, with ``transparent_proxy_enable``.
        """
        return self._pkg_call('SYNO.ProxyServer.Transparent', 'get', 1,
                              **params)

    def proxy_wpad_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the WPAD settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The WPAD settings, with ``wpad_enable`` and ``wpad_interface``.
        """
        return self._pkg_call('SYNO.ProxyServer.WPAD', 'get', 1,
                              **params)


class ProxyServerEvents(base_api.BaseApi):
    """
    Proxy Server: cache and log events.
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
            Namespace, for example ``SYNO.ProxyServer.Log.Event``.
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

    def pxe_cache_event_clean(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Clear the Proxy Server cache.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clean result, with ``success``.
        """
        return self._rest_call('SYNO.ProxyServer.Cache.Event', 'clean', 1,
                               **params)

    def pxe_log_event_export(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Export the Proxy Server logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data from DSM.
        """
        return self._rest_call('SYNO.ProxyServer.Log.Event', 'export', 1,
                               **params)
