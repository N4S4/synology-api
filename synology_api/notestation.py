"""
NoteStation API wrapper for Synology DSM.

This module provides a class to interact with the Synology NoteStation API.
"""

from __future__ import annotations
from typing import Optional
from . import base_api


class NoteStation(base_api.BaseApi):
    """
    Interface for Synology NoteStation API.

    Provides methods to interact with NoteStation features such as retrieving settings,
    notebooks, tags, shortcuts, todos, smart notes, and individual notes.
    """

    def settings_info(self) -> dict[str, object] | str:
        """
        Retrieve NoteStation settings information.

        Returns
        -------
        dict[str, object] or str
            The NoteStation settings information under ``data``
            (``copy_delete_orig``, ``font_size``, ``inline_thumb``,
            ``pointer_color``, ``search_attachment``, ``slide_theme``,
            ``spell_check``, ``todo_due_date_day``, ``todo_export_info``,
            ``todo_priority``).
        """
        api_name = 'SYNO.NoteStation.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def notestation_settings_init(self) -> dict[str, object] | str:
        """
        Initialise NoteStation settings.

        The API returns ``{"success": true}`` on completion. This is a
        one-time setup operation - call it after installing NoteStation.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the NoteStation settings are initialized.
        """
        api_name = 'SYNO.NoteStation.Setting'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'init'}

        return self.request_data(api_name, api_path, req_param)

    def info(self) -> dict[str, object] | str:
        """
        Retrieve NoteStation general information.

        Returns
        -------
        dict[str, object] or str
            The NoteStation general information under ``data``
            (``allow_share``, ``hash``, ``is_admin``, ``search_precisely``,
            ``uid``, ``username``, ``version``).
        """
        api_name = 'SYNO.NoteStation.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def notebooks_info(self) -> dict[str, object] | str:
        """
        Retrieve the list of notebooks.

        Returns
        -------
        dict[str, object] or str
            The list of notebooks under ``data`` (``notebooks``, ``offset``,
            ``total``).
        """
        api_name = 'SYNO.NoteStation.Notebook'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def tags_info(self) -> dict[str, object] | str:
        """
        Retrieve the list of tags.

        Returns
        -------
        dict[str, object] or str
            The list of tags under ``data`` (``offset``, ``total``).
        """
        api_name = 'SYNO.NoteStation.Tag'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def shortcuts(self) -> dict[str, object] | str:
        """
        Retrieve the list of shortcuts.

        Returns
        -------
        dict[str, object] or str
            The list of shortcuts under ``data`` (``offset``, ``total``).
        """
        api_name = 'SYNO.NoteStation.Shortcut'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def todo(self) -> dict[str, object] | str:
        """
        Retrieve the list of todo items.

        Returns
        -------
        dict[str, object] or str
            The list of todo items under ``data`` (``count``, ``offset``,
            ``total``).
        """
        api_name = 'SYNO.NoteStation.Todo'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def smart_note_list(self, offset: int = 0, limit: int = 50) -> dict[str, object] | str:
        """
        Retrieve the list of smart notes.

        Parameters
        ----------
        offset : int, optional
            Pagination offset. Default ``0``.
        limit : int, optional
            Max items to return. Default ``50``.

        Returns
        -------
        dict[str, object] or str
            The list of smart notes under ``data`` (``offset``, ``total``).
        """
        api_name = 'SYNO.NoteStation.Smart'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list',
                     'offset': offset, 'limit': limit}

        return self.request_data(api_name, api_path, req_param)

    def note_list(self) -> dict[str, object] | str:
        """
        Retrieve the list of notes.

        Returns
        -------
        dict[str, object] or str
            The list of notes under ``data`` (``offset``, ``total``).
        """
        api_name = 'SYNO.NoteStation.Note'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def specific_note_id(self, note_id) -> dict[str, object] | str:
        """
        Retrieve a specific note by its ID.

        Parameters
        ----------
        note_id : str or int
            The ID of the note to retrieve.

        Returns
        -------
        dict[str, object] or str
            The specific note by its ID.
        """
        api_name = 'SYNO.NoteStation.Note'
        info = self.gen_list[api_name]
        api_path = info['path']

        if note_id is None:
            return 'note_id must be specify, run note_list() and copy object_id that you need'

        req_param = {'version': info['maxVersion'],
                     'method': 'get', 'object_id': note_id}

        return self.request_data(api_name, api_path, req_param)

    def note_idle(self, note_id: str) -> dict[str, object] | str:
        """
        Put a note into idle state.

        Parameters
        ----------
        note_id : str
            The ``object_id`` of the note (from ``note_list()``).

        Returns
        -------
        dict[str, object] or str
            The idle result for the note.
        """
        api_name = 'SYNO.NoteStation.Note'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'idle',
                     'object_id': note_id}

        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------
    # Rest of the Note Station package: export, import, versions,
    # permissions, shard, polling of the asynchronous operations and list
    # entries. The methods already present above are not repeated.
    # ------------------------------------------------------------------

    def _note_call(self,
                   api_name: str,
                   method: str,
                   post: bool = False,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Call a Note Station namespace, walking the versions down on 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.NoteStation.Note.Version``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The result of a Note Station namespace, walking the versions down
            on 103.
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

    def export_note_start(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Start an export of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for export of a note.
        """
        api_name = 'SYNO.NoteStation.Export.Note'
        return self._note_call(api_name, 'start',
                               post=True, **params)

    def export_note_status(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the status of a note export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of a note export.
        """
        api_name = 'SYNO.NoteStation.Export.Note'
        return self._note_call(api_name, 'status',
                               post=False, **params)

    def export_note_stop(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Stop a note export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for note export.
        """
        api_name = 'SYNO.NoteStation.Export.Note'
        return self._note_call(api_name, 'stop',
                               post=True, **params)

    def export_note_download(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Download the file of a note export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for file of a note export.
        """
        api_name = 'SYNO.NoteStation.Export.Note'
        return self._note_call(api_name, 'download',
                               post=True, **params)

    def export_notebook_start(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Start an export of a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for export of a notebook.
        """
        api_name = 'SYNO.NoteStation.Export.Notebook'
        return self._note_call(api_name, 'start',
                               post=True, **params)

    def export_notebook_status(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the status of a notebook export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of a notebook export.
        """
        api_name = 'SYNO.NoteStation.Export.Notebook'
        return self._note_call(api_name, 'status',
                               post=False, **params)

    def export_notebook_stop(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Stop a notebook export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for notebook export.
        """
        api_name = 'SYNO.NoteStation.Export.Notebook'
        return self._note_call(api_name, 'stop',
                               post=True, **params)

    def export_word_start(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Start a Word export of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for Word export of a note.
        """
        api_name = 'SYNO.NoteStation.Export.Word'
        return self._note_call(api_name, 'start',
                               post=True, **params)

    def export_word_status(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the status of a Word export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of a Word export.
        """
        api_name = 'SYNO.NoteStation.Export.Word'
        return self._note_call(api_name, 'status',
                               post=False, **params)

    def export_word_stop(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Stop a Word export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for Word export.
        """
        api_name = 'SYNO.NoteStation.Export.Word'
        return self._note_call(api_name, 'stop',
                               post=True, **params)

    def export_word_download(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Download the file of a Word export.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for file of a Word export.
        """
        api_name = 'SYNO.NoteStation.Export.Word'
        return self._note_call(api_name, 'download',
                               post=True, **params)

    def fts_search(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Search notes with the full text search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The notes with the full text search under ``data`` (``matches``,
            ``offset``).
        """
        api_name = 'SYNO.NoteStation.FTS'
        return self._note_call(api_name, 'search',
                               post=False, **params)

    def import_enex_start(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Start an ENEX import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for ENEX import.
        """
        api_name = 'SYNO.NoteStation.Import.Enex'
        return self._note_call(api_name, 'start',
                               post=True, **params)

    def import_enex_status(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the status of an ENEX import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of an ENEX import.
        """
        api_name = 'SYNO.NoteStation.Import.Enex'
        return self._note_call(api_name, 'status',
                               post=False, **params)

    def import_enex_stop(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Stop an ENEX import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for ENEX import.
        """
        api_name = 'SYNO.NoteStation.Import.Enex'
        return self._note_call(api_name, 'stop',
                               post=True, **params)

    def import_evernote_init(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Initialise the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The initialize result for Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'init',
                               post=True, **params)

    def import_evernote_get_status(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the Evernote import status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Evernote import status under ``data`` (``importing``,
            ``last_error``, ``list``, ``note_count``, ``note_left``,
            ``notebook_count``, ``notebook_left``, ``token``).
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'get_status',
                               post=False, **params)

    def import_evernote_get_polling_task(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Get the polling task of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The polling task of the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'get_polling_task',
                               post=False, **params)

    def import_evernote_prepare_notebooks(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Prepare the notebooks for the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The prepare result for the notebooks of the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'prepare_notebooks',
                               post=True, **params)

    def import_evernote_prepare_notebooks_status(self,
                                                 **params: object,
                                                 ) -> dict[str, object] | str:
        """
        Get the status of the notebook preparation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the notebook preparation under ``data``
            (``auto_remove``, ``finish``, ``info``, ``success``).
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'prepare_notebooks_status',
                               post=False, **params)

    def import_evernote_list_notebooks(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        List the notebooks of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The notebooks of the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'list_notebooks',
                               post=False, **params)

    def import_evernote_add_import_task(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Add a task to the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for task to the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'add_import_task',
                               post=True, **params)

    def import_evernote_import(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Start the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'import',
                               post=True, **params)

    def import_evernote_import_status(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the status of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the Evernote import under ``data`` (``auto_remove``,
            ``finish``, ``info``, ``success``).
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'import_status',
                               post=False, **params)

    def import_evernote_import_stop(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Stop the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when Evernote import is stopped.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'import_stop',
                               post=True, **params)

    def import_evernote_import_lock(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Lock the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lock result for the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'import_lock',
                               post=True, **params)

    def import_evernote_get_oauth_url(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Get the OAuth URL of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The OAuth URL of the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'get_oauth_url',
                               post=False, **params)

    def import_evernote_get_oauth_token(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the OAuth token of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The OAuth token of the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'get_oauth_token',
                               post=False, **params)

    def import_evernote_check_oauth_token(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Check the OAuth token of the Evernote import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the OAuth token for the Evernote import.
        """
        api_name = 'SYNO.NoteStation.Import.Evernote'
        return self._note_call(api_name, 'check_oauth_token',
                               post=False, **params)

    def import_notebook_start(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Start an import of a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for import of a notebook.
        """
        api_name = 'SYNO.NoteStation.Import.Notebook'
        return self._note_call(api_name, 'start',
                               post=True, **params)

    def import_notebook_status(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the status of a notebook import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of a notebook import.
        """
        api_name = 'SYNO.NoteStation.Import.Notebook'
        return self._note_call(api_name, 'status',
                               post=False, **params)

    def import_notebook_stop(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Stop a notebook import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for notebook import.
        """
        api_name = 'SYNO.NoteStation.Import.Notebook'
        return self._note_call(api_name, 'stop',
                               post=True, **params)

    def info_searchplace(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the search places of the Note Station info.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search places of the Note Station info as a list.
        """
        api_name = 'SYNO.NoteStation.Info'
        return self._note_call(api_name, 'searchplace',
                               post=False, **params)

    def note_download(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Download a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for note.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'download',
                               post=True, **params)

    def note_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Update a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for note.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def note_create(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for note.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def note_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for note.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def note_restore(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Restore a note from the recycle bin.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for note from the recycle bin.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'restore',
                               post=True, **params)

    def note_copy(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Copy a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The copy result for note.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'copy',
                               post=True, **params)

    def note_get_attachment_text(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the text of a note attachment.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The text of a note attachment.
        """
        api_name = 'SYNO.NoteStation.Note'
        return self._note_call(api_name, 'get_attachment_text',
                               post=False, **params)

    def note_app_link_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the app link of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The app link of a note.
        """
        api_name = 'SYNO.NoteStation.Note.AppLink'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def note_app_link_resolve(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Resolve a note app link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The resolved note app link.
        """
        api_name = 'SYNO.NoteStation.Note.AppLink'
        return self._note_call(api_name, 'resolve',
                               post=True, **params)

    def note_app_task_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the app task of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The app task of a note.
        """
        api_name = 'SYNO.NoteStation.Note.AppTask'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def note_encrypt_create(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Create an encrypted note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for encrypted note.
        """
        api_name = 'SYNO.NoteStation.Note.Encrypt'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def note_encrypt_check(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Check the encryption of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The encryption status of the note.
        """
        api_name = 'SYNO.NoteStation.Note.Encrypt'
        return self._note_call(api_name, 'check',
                               post=True, **params)

    def note_encrypt_delete(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Delete the encryption of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for encryption of a note.
        """
        api_name = 'SYNO.NoteStation.Note.Encrypt'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def note_ghost_create(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Create a ghost note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for ghost note.
        """
        api_name = 'SYNO.NoteStation.Note.Ghost'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def note_polling_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Start a polling task that sets a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for polling task that sets a note.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def note_polling_set_status(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the status of the polling set task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the polling set task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'set_status',
                               post=False, **params)

    def note_polling_set_stop(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Stop the polling set task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for polling set task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'set_stop',
                               post=False, **params)

    def note_polling_copy(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Start a polling task that copies a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for polling task that copies a note.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'copy',
                               post=True, **params)

    def note_polling_copy_status(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the status of the polling copy task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the polling copy task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'copy_status',
                               post=False, **params)

    def note_polling_copy_stop(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Stop the polling copy task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for polling copy task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'copy_stop',
                               post=False, **params)

    def note_polling_create(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Start a polling task that creates a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for polling task that creates a note.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def note_polling_create_status(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Get the status of the polling create task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the polling create task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'create_status',
                               post=False, **params)

    def note_polling_create_stop(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Stop the polling create task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for polling create task.
        """
        api_name = 'SYNO.NoteStation.Note.Polling'
        return self._note_call(api_name, 'create_stop',
                               post=False, **params)

    def note_version_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get a version of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The version of a note.
        """
        api_name = 'SYNO.NoteStation.Note.Version'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def note_version_list(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the versions of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The versions of a note.
        """
        api_name = 'SYNO.NoteStation.Note.Version'
        return self._note_call(api_name, 'list',
                               post=False, **params)

    def note_version_restore(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Restore a version of a note.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for version of a note.
        """
        api_name = 'SYNO.NoteStation.Note.Version'
        return self._note_call(api_name, 'restore',
                               post=True, **params)

    def notebook_get(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def notebook_create(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Create a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def notebook_set(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Update a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def notebook_delete(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Delete a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def notebook_polling_archive(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Start a polling task that archives a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for polling task that archives a notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook.Polling'
        return self._note_call(api_name, 'archive',
                               post=True, **params)

    def notebook_polling_archive_status(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the status of the polling archive task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the polling archive task.
        """
        api_name = 'SYNO.NoteStation.Notebook.Polling'
        return self._note_call(api_name, 'archive_status',
                               post=False, **params)

    def notebook_polling_archive_stop(self,
                                      **params: object,
                                      ) -> dict[str, object] | str:
        """
        Stop the polling archive task.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stop result for polling archive task.
        """
        api_name = 'SYNO.NoteStation.Notebook.Polling'
        return self._note_call(api_name, 'archive_stop',
                               post=False, **params)

    def notebook_preset_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Update the preset settings of a notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for preset settings of a notebook.
        """
        api_name = 'SYNO.NoteStation.Notebook.Preset'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def permission_set(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Set the permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for permissions.
        """
        api_name = 'SYNO.NoteStation.Permission'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def permission_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Delete the permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for permissions.
        """
        api_name = 'SYNO.NoteStation.Permission'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def permission_group_set(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Set the group permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for group permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.Group'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def permission_group_delete(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Delete the group permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for group permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.Group'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def permission_public_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the public permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for public permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.Public'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def permission_public_delete(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Delete the public permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for public permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.Public'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def permission_user_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Set the user permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for user permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.User'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def permission_user_delete(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Delete the user permissions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for user permissions.
        """
        api_name = 'SYNO.NoteStation.Permission.User'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def setting_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Update the Note Station settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Note Station settings are updated.
        """
        api_name = 'SYNO.NoteStation.Setting'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def setting_dsm_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the DSM settings of Note Station.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The DSM settings of Note Station.
        """
        api_name = 'SYNO.NoteStation.Setting.DSM'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def setting_global_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the global Note Station settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The global Note Station settings under ``data`` (``share_mode``,
            ``vol_path``).
        """
        api_name = 'SYNO.NoteStation.Setting.Global'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def setting_global_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Update the global Note Station settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for global Note Station settings.
        """
        api_name = 'SYNO.NoteStation.Setting.Global'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def setting_volume_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Update the volume setting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for volume setting.
        """
        api_name = 'SYNO.NoteStation.Setting.Volume'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def setting_volume_get_status(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the status of the volume setting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the volume setting under ``data`` (``error``,
            ``task_exist``).
        """
        api_name = 'SYNO.NoteStation.Setting.Volume'
        return self._note_call(api_name, 'get_status',
                               post=False, **params)

    def shard_get(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Get the shard.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shard.
        """
        api_name = 'SYNO.NoteStation.Shard'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def shard_getjs(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the shard as JavaScript.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shard as JavaScript.
        """
        api_name = 'SYNO.NoteStation.Shard'
        return self._note_call(api_name, 'getjs',
                               post=False, **params)

    def shard_init(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Initialise the shard.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The initialize result for shard.
        """
        api_name = 'SYNO.NoteStation.Shard'
        return self._note_call(api_name, 'init',
                               post=True, **params)

    def shard_link_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the shard link.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The shard link.
        """
        api_name = 'SYNO.NoteStation.Shard.Link'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def share_priv_list(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the share privileges.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The share privileges under ``data`` (``list``, ``offset``,
            ``total``).
        """
        api_name = 'SYNO.NoteStation.Share.Priv'
        return self._note_call(api_name, 'list',
                               post=False, **params)

    def shortcut_set(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Update a shortcut.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for shortcut.
        """
        api_name = 'SYNO.NoteStation.Shortcut'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def shortcut_delete(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Delete a shortcut.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the shortcut is deleted.
        """
        api_name = 'SYNO.NoteStation.Shortcut'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def smart_create(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Create a smart notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for smart notebook.
        """
        api_name = 'SYNO.NoteStation.Smart'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def smart_get(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Get a smart notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The smart notebook.
        """
        api_name = 'SYNO.NoteStation.Smart'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def smart_set(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Update a smart notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for smart notebook.
        """
        api_name = 'SYNO.NoteStation.Smart'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def smart_delete(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Delete a smart notebook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for smart notebook.
        """
        api_name = 'SYNO.NoteStation.Smart'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def stack_set(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Update a stack.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for stack.
        """
        api_name = 'SYNO.NoteStation.Stack'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def stack_delete(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Delete a stack.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for stack.
        """
        api_name = 'SYNO.NoteStation.Stack'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def tag_set(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        Update a tag.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for tag.
        """
        api_name = 'SYNO.NoteStation.Tag'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def tag_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete a tag.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for tag.
        """
        api_name = 'SYNO.NoteStation.Tag'
        return self._note_call(api_name, 'delete',
                               post=True, **params)

    def todo_list_timeout(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the todos that are about to expire.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The todos that are about to expire under ``data`` (``count``,
            ``offset``, ``total``).
        """
        api_name = 'SYNO.NoteStation.Todo'
        return self._note_call(api_name, 'list_timeout',
                               post=False, **params)

    def todo_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get a todo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The todo.
        """
        api_name = 'SYNO.NoteStation.Todo'
        return self._note_call(api_name, 'get',
                               post=False, **params)

    def todo_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Update a todo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for todo.
        """
        api_name = 'SYNO.NoteStation.Todo'
        return self._note_call(api_name, 'set',
                               post=True, **params)

    def todo_create(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a todo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for todo.
        """
        api_name = 'SYNO.NoteStation.Todo'
        return self._note_call(api_name, 'create',
                               post=True, **params)

    def todo_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a todo.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for todo.
        """
        api_name = 'SYNO.NoteStation.Todo'
        return self._note_call(api_name, 'delete',
                               post=True, **params)
