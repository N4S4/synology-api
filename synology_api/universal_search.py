"""Synology Universal Search API Wrapper."""
from __future__ import annotations
from typing import Optional, Any
from . import base_api


class UniversalSearch(base_api.BaseApi):
    """
    API wrapper for Synology Universal Search.

    Provides methods to perform keyword-based searches using Synology's Universal Search API.
    """

    def search(self, keyword: str) -> dict[str, object] | str:
        """
        Search for files and metadata matching the given keyword.

        Parameters
        ----------
        keyword : str
            The search keyword.

        Returns
        -------
        dict[str, object] or str
            The search results for files and metadata matching the given
            keyword.
        """
        api_name = 'SYNO.Finder.FileIndexing.Search'
        info = self.gen_list[api_name]
        api_path = info['path']

        req_param = {
            "query_serial": 1,
            "indice": '[]',
            "keyword": keyword,
            "orig_keyword": keyword,
            "criteria_list": '[]',
            "from": 0,
            "size": 10,
            "fields": '["SYNOMDAcquisitionMake","SYNOMDAcquisitionModel","SYNOMDAlbum","SYNOMDAperture","SYNOMDAudioBitRate","SYNOMDAudioTrackNumber","SYNOMDAuthors","SYNOMDCodecs","SYNOMDContentCreationDate","SYNOMDContentModificationDate","SYNOMDCreator","SYNOMDDurationSecond","SYNOMDExposureTimeString","SYNOMDExtension","SYNOMDFSCreationDate","SYNOMDFSName","SYNOMDFSSize","SYNOMDISOSpeed","SYNOMDLastUsedDate","SYNOMDMediaTypes","SYNOMDMusicalGenre","SYNOMDOwnerUserID","SYNOMDOwnerUserName","SYNOMDRecordingYear","SYNOMDResolutionHeightDPI","SYNOMDResolutionWidthDPI","SYNOMDTitle","SYNOMDVideoBitRate","SYNOMDIsEncrypted"]',
            "file_type": "",
            "search_weight_list": '[{"field":"SYNOMDWildcard","weight":1},{"field":"SYNOMDTextContent","weight":1},{"field":"SYNOMDSearchFileName","weight":8.5,"trailing_wildcard":"true"}]',
            "sorter_field": "relevance",
            "sorter_direction": "asc",
            "sorter_use_nature_sort": "false",
            "sorter_show_directory_first": "true",
            "api": "SYNO.Finder.FileIndexing.Search",
            "method": "search",
            "version": 1
        }

        return self.request_data(api_name, api_path, req_param)


class FinderFileIndexing(base_api.BaseApi):
    """
    Finder: file index, indexed folders, search and state.

    The namespace does not contain ``Core``: without ``application`` the API list
    would stay empty and every method would raise KeyError.

    Parameters
    ----------
    *args : object
        Positional arguments forwarded to ``BaseApi``.
    **kwargs : object
        Keyword arguments forwarded to ``BaseApi``. ``application`` is forced
        to ``Finder.FileIndexing`` unless the caller sets it.
    """

    def __init__(self,
                 *args,
                 **kwargs,
                 ) -> None:
        """
        Initialize the client with the right API list context.

        Parameters
        ----------
        *args : object
            Positional arguments forwarded to ``BaseApi``.
        **kwargs : object
            Keyword arguments forwarded to ``BaseApi``. ``application`` is
            forced to ``Finder.FileIndexing`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'Finder.FileIndexing')
        super().__init__(*args, **kwargs)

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
            Namespace, for example ``SYNO.Finder.FileIndexing.Folder``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
        """
        info = self.core_list[api_name]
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

    def folder_list(self,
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
            The indexed folders under ``data`` (``folder``, ``offset``,
            ``total``).
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def folder_list_group(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the folder groups.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The folder groups as a list.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'list_group',
                              post=False, **params)

    def folder_get(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Get an indexed folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The indexed folder.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def folder_set(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Set an indexed folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the indexed folder.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def folder_add(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Add an indexed folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the indexed folder.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def folder_delete(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Delete an indexed folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the indexed folder.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def folder_summary(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the summary of the indexed folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The summary of the indexed folders under ``data`` (``items``,
            ``status``).
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'summary',
                              post=False, **params)

    def folder_reindex(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Reindex a folder.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reindex result for the folder.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'reindex',
                              post=True, **params)

    def folder_check(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Check the indexed folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the indexed folders are checked.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'check',
                              post=True, **params)

    def folder_stop_check(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Stop the running check.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the running check is stopped.
        """
        api_name = 'SYNO.Finder.FileIndexing.Folder'
        return self._pkg_call(api_name, 'stop_check',
                              post=True, **params)

    def highlight(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Highlight the found terms.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The highlight result for the found terms.
        """
        api_name = 'SYNO.Finder.FileIndexing.Highlight'
        return self._pkg_call(api_name, 'highlight',
                              post=True, **params)

    def indicate(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Mark the relevant results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The mark result for the relevant results.
        """
        api_name = 'SYNO.Finder.FileIndexing.Indicate'
        return self._pkg_call(api_name, 'indicate',
                              post=True, **params)

    def status_get(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Get the indexing status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The indexing status under ``data`` (``status``).
        """
        api_name = 'SYNO.Finder.FileIndexing.Status'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def status_resume(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Resume the indexing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the indexing is resumed.
        """
        api_name = 'SYNO.Finder.FileIndexing.Status'
        return self._pkg_call(api_name, 'resume',
                              post=True, **params)

    def status_pause(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Pause the indexing.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pause result for the indexing.
        """
        api_name = 'SYNO.Finder.FileIndexing.Status'
        return self._pkg_call(api_name, 'pause',
                              post=True, **params)

    def term_update(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Update the indexing terms.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the indexing terms.
        """
        api_name = 'SYNO.Finder.FileIndexing.Term'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)


class FinderElastic(base_api.BaseApi):
    """
    Finder: search history, suggestions and Spotlight weights.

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
            Namespace, for example ``SYNO.Finder.Elastic.Term``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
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

    def finder_search_history_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the search history.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search history under ``data`` (``historys``, ``total``).
        """
        api_name = 'SYNO.Finder.Elastic.SearchHistory'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def finder_search_history_delete(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Delete the search history.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the search history.
        """
        api_name = 'SYNO.Finder.Elastic.SearchHistory'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def finder_spotlight_boost(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Increase the weight of a Spotlight result.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The increase result for the weight of a Spotlight result.
        """
        api_name = 'SYNO.Finder.Elastic.Spotlight'
        return self._pkg_call(api_name, 'boost',
                              post=True, **params)

    def finder_term_list_avail_db(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the available term databases.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The available term databases under ``data`` (``avail``).
        """
        api_name = 'SYNO.Finder.Elastic.Term'
        return self._pkg_call(api_name, 'list_avail_db',
                              post=False, **params)

    def finder_term_suggest(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Suggest search terms.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The suggest result for the search terms.
        """
        api_name = 'SYNO.Finder.Elastic.Term'
        return self._pkg_call(api_name, 'suggest',
                              post=False, **params)


class FinderBookmark(base_api.BaseApi):
    """
    Finder: bookmarks of saved searches.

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
            Namespace, for example ``SYNO.Finder.Bookmark``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the package namespace call after walking the versions
            down.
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

    def finder_bookmark_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the saved search bookmarks.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The saved search bookmarks under ``data`` (``bookmarks``,
            ``total``).
        """
        api_name = 'SYNO.Finder.Bookmark'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def finder_bookmark_add(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Add a bookmark.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result for the bookmark.
        """
        api_name = 'SYNO.Finder.Bookmark'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def finder_bookmark_del(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Delete a bookmark.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the bookmark.
        """
        api_name = 'SYNO.Finder.Bookmark'
        return self._pkg_call(api_name, 'del',
                              post=True, **params)


class FinderAdmin(base_api.BaseApi):
    """
    Universal Search: preferences, settings, allowed users and groups.

    Also covers metadata, covers and thumbnails of indexed files and the
    application search.
    """

    def _finder_call(self,
                     api_name: str,
                     method: str,
                     api_version: int,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Call a Finder namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Finder.Settings``.
        method : str
            Method name.
        api_version : int
            API version.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The call result for the Finder namespace on a confirmed version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def finder_file_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the metadata of an indexed file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The metadata of an indexed file.
        """
        return self._finder_call('SYNO.Finder.File', 'get', 1,
                                 **params)

    def finder_preference_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the search preferences.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search preferences under ``data`` (``enable_history``,
            ``max_fragment_num``, ``max_history_num``).
        """
        return self._finder_call('SYNO.Finder.Preference', 'get', 1,
                                 **params)

    def finder_settings_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the indexing settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The indexing settings under ``data`` (``db_reading_method``,
            ``display_vmtouch_option``, ``enable_cppjieba_dict``,
            ``enable_keyword_filter``, ``enable_mlock``,
            ``enable_preload_indices``, ``enable_vmtouch``,
            ``max_alive_db_count``, ``max_search_hit_count``,
            ``reader_alive_timeout``).
        """
        return self._finder_call('SYNO.Finder.Settings', 'get', 1,
                                 **params)

    def finder_usergrp_list_group(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        List the groups allowed to search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The groups allowed to search under ``data`` (``groups``,
            ``total``).
        """
        return self._finder_call('SYNO.Finder.UserGrp', 'list_group', 1,
                                 **params)

    def finder_usergrp_list_user(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        List the users allowed to search.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The users allowed to search under ``data`` (``total``, ``users``).
        """
        return self._finder_call('SYNO.Finder.UserGrp', 'list_user', 1,
                                 **params)

    def finder_appindexing_search(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Search the indexed applications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for indexed applications under ``data``
            (``hits``).
        """
        return self._finder_call('SYNO.Finder.AppIndexing.Search', 'search', 1,
                                 **params)

    def finder_file_cover_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the cover of an indexed file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cover of an indexed file.
        """
        return self._finder_call('SYNO.Finder.File.Cover', 'get', 1,
                                 **params)

    def finder_file_thumbnail_get(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the thumbnail of an indexed file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The thumbnail of an indexed file.
        """
        return self._finder_call('SYNO.Finder.File.Thumbnail', 'get', 1,
                                 **params)

    def finder_preference_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set the search preferences.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the search preferences.
        """
        return self._finder_call('SYNO.Finder.Preference', 'set', 1,
                                 **params)

    def finder_settings_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Set the indexing settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the indexing settings.
        """
        return self._finder_call('SYNO.Finder.Settings', 'set', 1,
                                 **params)
