"""
Synology Document Viewer API wrapper.

This module provides a Python interface for document conversion and indexing
on Synology NAS devices.
"""

from __future__ import annotations

from . import base_api


class DocumentViewer(base_api.BaseApi):
    """
    Synology Document Viewer API implementation.

    Provides read-only access to document conversion status and index information.
    """

    def get_index_list(self) -> dict[str, object] | str:
        """
        Get the document viewer index list.

        Returns
        -------
        dict[str, object] or str
            Index list or error message.
        """
        api_name = 'SYNO.DocumentViewer.Index'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def get_convert_info(self) -> dict[str, object] | str:
        """
        Get the document conversion information.

        Returns
        -------
        dict[str, object] or str
            Conversion info or error message.
        """
        api_name = 'SYNO.DocumentViewer.Convert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_poll_status(self) -> dict[str, object] | str:
        """
        Get the document conversion poll status.

        Returns
        -------
        dict[str, object] or str
            Poll status or error message.
        """
        api_name = 'SYNO.DocumentViewer.Convert'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'poll_status'}

        return self.request_data(api_name, api_path, req_param)


class PDFViewer(base_api.BaseApi):
    """
    PDF Viewer: metadata, permissions, download, printing and shares.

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
            Namespace, for example ``SYNO.PDFViewer.Sharing.Permission``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer from the first namespace version that accepts the call.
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

    def pv_get(self,
               **params: object,
               ) -> dict[str, object] | str:
        """
        Get the PDF viewer metadata.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF viewer metadata.
        """
        api_name = 'SYNO.PDFViewer'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def pv_get_perm(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the PDF viewer permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF viewer permissions.
        """
        api_name = 'SYNO.PDFViewer'
        return self._pkg_call(api_name, 'get_perm',
                              post=False, **params)

    def pv_download(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Download a PDF.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF download result.
        """
        api_name = 'SYNO.PDFViewer'
        return self._pkg_call(api_name, 'download',
                              post=False, **params)

    def pv_print(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Print a PDF.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF print result.
        """
        api_name = 'SYNO.PDFViewer'
        return self._pkg_call(api_name, 'print',
                              post=True, **params)

    def pv_sharing_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the PDF sharing links.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF sharing links under ``data``, with ``links``, ``offset`` and ``total``.
        """
        api_name = 'SYNO.PDFViewer.Sharing'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def pv_sharing_set(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Set the PDF sharing links.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF sharing update result.
        """
        api_name = 'SYNO.PDFViewer.Sharing'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def pv_sharing_trigger_gc(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Trigger PDF sharing garbage collection.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF sharing garbage collection result.
        """
        api_name = 'SYNO.PDFViewer.Sharing'
        return self._pkg_call(api_name, 'trigger_gc',
                              post=True, **params)

    def pv_sharing_permission_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the PDF sharing permission.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF sharing permission under ``data['allow_sharing']``.
        """
        api_name = 'SYNO.PDFViewer.Sharing.Permission'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def pv_sharing_permission_set(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Set the PDF sharing permission.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The PDF sharing permission update result.
        """
        api_name = 'SYNO.PDFViewer.Sharing.Permission'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)
