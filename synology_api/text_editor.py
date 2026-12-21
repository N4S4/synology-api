"""
Synology Text Editor: app translation and preferences.

Module created by the probe on the NAS on the Text Editor package.
"""
from __future__ import annotations

from typing import Any

from . import base_api


class TextEditor(base_api.BaseApi):
    """
    Text Editor translation and preferences.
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
            Namespace, for example ``SYNO.TextEditor.Preference``.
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

    def te_app_translate(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Translate text.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The translation result.
        """
        return self._rest_call('SYNO.TextEditor', 'translate', 1,
                               **params)

    def te_preference_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the Text Editor preferences.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The editor preferences, including ``fontSize``, ``theme`` and
            ``tabWidth``.
        """
        return self._rest_call('SYNO.TextEditor.Preference', 'get', 1,
                               **params)
