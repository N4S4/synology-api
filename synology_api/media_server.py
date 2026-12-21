"""
Synology Media Server (DLNA): clients, folders, logs, menus and settings.

The class uses the full DSM API list, so it requires an authenticated session
like any other module of the package.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class MediaServer(base_api.BaseApi):
    """
    Media Server DLNA: clients, folders, logs, menus and settings.

    Uses the full API list (``gen_list``): the namespaces in this area do not
    contain ``Core`` and would not be visible with the default filter.
    """

    def _pkg_call(self,
                  api_name: str,
                  method: str,
                  post: bool = False,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Call a package namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.MediaServer.Setting``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the called method.
        """
        info = self.gen_list[api_name]
        last_error: Exception | None = None
        for version in range(int(info['maxVersion']), 0, -1):
            req_param = {'version': version, 'method': method}
            req_param.update(params)
            try:
                return self.request_data(
                    api_name, info['path'], req_param,
                    method='post' if post else None)
            except Exception as exc:  # noqa: BLE001 - 103 means try older
                if getattr(exc, 'error_code', None) != 103:
                    raise
                last_error = exc
        raise last_error if last_error else {'success': False,
                                             'error': {'code': 103}}

    def ms_client_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the known Media Server clients.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clients under ``ClientList``.
        """
        api_name = 'SYNO.MediaServer.ClientList'
        return self._pkg_call(api_name, 'list_client',
                              post=False, **params)

    def ms_client_list_profile(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the Media Server client profiles.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The profiles under ``ProfileList``.
        """
        api_name = 'SYNO.MediaServer.ClientList'
        return self._pkg_call(api_name, 'list_profile',
                              post=False, **params)

    def ms_client_save(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Save a Media Server client.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result.
        """
        api_name = 'SYNO.MediaServer.ClientList'
        return self._pkg_call(api_name, 'save_client',
                              post=True, **params)

    def ms_client_clear(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Clear the Media Server clients.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The refreshed client list under ``ClientList``.
        """
        api_name = 'SYNO.MediaServer.ClientList'
        return self._pkg_call(api_name, 'clear_client',
                              post=True, **params)

    def ms_indexed_folder_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the indexed folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The indexed folders.
        """
        api_name = 'SYNO.MediaServer.IndexedFolder'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def ms_log_get(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Get the Media Server log settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log settings, with ``dmslog``.
        """
        api_name = 'SYNO.MediaServer.Log'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ms_log_set(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Set the Media Server log settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.MediaServer.Log'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def ms_log_clear(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Clear the Media Server log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result.
        """
        api_name = 'SYNO.MediaServer.Log'
        return self._pkg_call(api_name, 'clear',
                              post=True, **params)

    def ms_log_download(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Download the Media Server log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data.
        """
        api_name = 'SYNO.MediaServer.Log'
        return self._pkg_call(api_name, 'download',
                              post=False, **params)

    def ms_menu_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the Media Server menus.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Media Server menus.
        """
        api_name = 'SYNO.MediaServer.Menu'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ms_menu_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set the Media Server menus.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.MediaServer.Menu'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def ms_menu_get_lang_text(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the menu language texts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The menu language texts.
        """
        api_name = 'SYNO.MediaServer.Menu'
        return self._pkg_call(api_name, 'get_lang_text',
                              post=False, **params)

    def ms_setting_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the Media Server settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Media Server settings.
        """
        api_name = 'SYNO.MediaServer.Setting'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ms_setting_set(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Set the Media Server settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.MediaServer.Setting'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def ms_video_collection_get(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the video collections.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The video collections.
        """
        api_name = 'SYNO.MediaServer.VideoCollection'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ms_video_collection_set(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Set the video collections.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.MediaServer.VideoCollection'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)
