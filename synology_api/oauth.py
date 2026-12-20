"""
OAuth API wrapper for Synology DSM.

This module provides a class to interact with the Synology OAuth API.
"""

from __future__ import annotations
from typing import Optional
from . import base_api


class OAuth(base_api.BaseApi):
    """
    Interface for Synology OAuth API.

    Provides methods to interact with OAuth clients, tokens, and logs.
    """

    def clients(self, offset: int = 0, limit: int = 20) -> dict[str, object] | str:
        """
        Retrieve the list of OAuth clients.

        Parameters
        ----------
        offset : int, optional
            The starting index of the client list. Default is 0.
        limit : int, optional
            The maximum number of clients to retrieve. Default is 20.

        Returns
        -------
        dict[str, object] or str
            The API response containing the list of clients or an error message.
        """
        api_name = 'SYNO.OAUTH.Client'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'list', 'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    def tokens(self, offset: int = 0, limit: int = 20) -> dict[str, object] | str:
        """
        Retrieve the list of OAuth tokens.

        Parameters
        ----------
        offset : int, optional
            The starting index of the token list. Default is 0.
        limit : int, optional
            The maximum number of tokens to retrieve. Default is 20.

        Returns
        -------
        dict[str, object] or str
            The API response containing the list of tokens or an error message.
        """
        api_name = 'SYNO.OAUTH.Token'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'list', 'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    def logs(self, offset: int = 0, limit: int = 20) -> dict[str, object] | str:
        """
        Retrieve the list of OAuth logs.

        Parameters
        ----------
        offset : int, optional
            The starting index of the log list. Default is 0.
        limit : int, optional
            The maximum number of logs to retrieve. Default is 20.

        Returns
        -------
        dict[str, object] or str
            The API response containing the list of logs or an error message.
        """
        api_name = 'SYNO.OAUTH.Log'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list', 'action': 'list',
                     'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)


class OAuthExtras(base_api.BaseApi):
    """
    OAuth Service extras for the shared configuration.

    Uses the full API list (``gen_list``) to resolve the common namespace.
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
            Namespace, for example ``SYNO.OAUTH.Common``.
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

    def oauth_common_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the shared OAuth configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shared OAuth configuration, with ``token_expired``.
        """
        return self._rest_call('SYNO.OAUTH.Common', 'get', 1,
                               **params)
