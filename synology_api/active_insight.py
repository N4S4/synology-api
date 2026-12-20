"""
Synology Active Insight API wrapper.

This module provides a Python interface for retrieving system health, monitoring and
license information from Synology Active Insight on NAS devices.
"""

from __future__ import annotations

from . import base_api


class ActiveInsight(base_api.BaseApi):
    """
    Synology Active Insight API implementation.

    Provides read-only access to license, package status, settings, and data
    collection configuration.
    """

    def get_license(self) -> dict[str, object] | str:
        """
        Get the Active Insight license information.

        Returns
        -------
        dict[str, object] or str
            License info or error message.
        """
        api_name = 'SYNO.ActiveInsight.License'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_package_status(self) -> dict[str, object] | str:
        """
        Get the Active Insight package status.

        Returns
        -------
        dict[str, object] or str
            Package status or error message.
        """
        api_name = 'SYNO.ActiveInsight.Package'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get_status'}

        return self.request_data(api_name, api_path, req_param)

    def get_relation_manager(self) -> dict[str, object] | str:
        """
        Get the Active Insight relation manager configuration.

        Returns
        -------
        dict[str, object] or str
            Relation manager config or error message.
        """
        api_name = 'SYNO.ActiveInsight.RelationManager'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_setting(self) -> dict[str, object] | str:
        """
        Get the Active Insight settings.

        Returns
        -------
        dict[str, object] or str
            Settings or error message.
        """
        api_name = 'SYNO.ActiveInsight.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)


class ActiveInsightExtras(base_api.BaseApi):
    """
    Active Insight: full collection and truncation state of the activity data.

    Uses the full API list (``gen_list``) to resolve the activity namespaces.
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
            Namespace, for example ``SYNO.ActiveInsight.FileActivity``.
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

    def ai_collection_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the full collection state of the activity data.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The full collection state under ``data['enabled']``.
        """
        return self._rest_call('SYNO.ActiveInsight.CompleteCollection', 'get', 1,
                               **params)

    def ai_activity_get_truncate_state(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Get the activity data truncation state.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The activity data truncation state.
        """
        return self._rest_call('SYNO.ActiveInsight.FileActivity', 'get_truncate_state', 1,
                               **params)
