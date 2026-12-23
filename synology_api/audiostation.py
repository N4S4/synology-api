"""AudioStation API module for interacting with Synology AudioStation services."""
from __future__ import annotations
from typing import Optional
from . import base_api


class AudioStation(base_api.BaseApi):
    """A class to interact with Synology AudioStation API."""

    def get_info(self) -> dict[str, object] | str:
        """
        Retrieve general information about the AudioStation service.

        Returns
        -------
        dict[str, object]
            A dictionary containing the service information or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'getinfo'}
        return self.request_data(api_name, api_path, req_param)

    def get_playlist_info(self) -> dict[str, object] | str:
        """
        Retrieve information about playlists in AudioStation.

        Returns
        -------
        dict[str, object]
            A dictionary containing playlist information or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.Playlist'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'list', 'library': 'all',
                     'limit': '100000', 'version': info['maxVersion']}

        return self.request_data(api_name, api_path, req_param)

    def list_remote_player(self) -> dict[str, object] | str:
        """
        Retrieve a list of remote players available in AudioStation.

        Returns
        -------
        dict[str, object]
            A dictionary containing information about remote players, or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'list', 'type': 'all',
                     'additional': 'subplayer_list', 'version': info['maxVersion']}

        return self.request_data(api_name, api_path, req_param)

    def list_pinned_song(self) -> dict[str, object] | str:
        """
        Retrieve a list of pinned songs in AudioStation.

        Returns
        -------
        dict[str, object]
            A dictionary containing information about pinned songs, or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.Pin'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'list', 'version': info['maxVersion']}

        return self.request_data(api_name, api_path, req_param)

    def device_id(self, device: str) -> dict[str, object] | str:
        """
        Retrieve the playlist for a specific remote device in AudioStation.

        Parameters
        ----------
        device : str
            The ID of the remote device.

        Returns
        -------
        dict[str, object]
            A dictionary containing the playlist information for the specified device.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'getplaylist',
                     'id': device, 'version': info['maxVersion']}

        return self.request_data(api_name, api_path, req_param)

    # You Must choose the device if any from list_remote_player()

    def remote_play(self, device: str) -> dict[str, object] | str:
        """
        Start playback on a specified remote device in AudioStation.

        Parameters
        ----------
        device : str
            The ID of the remote device on which to start playback.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the playback status or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'control', 'id': device,
                     'version': info['maxVersion'], 'action': 'play'}

        return self.request_data(api_name, api_path, req_param)

    def remote_stop(self, device: str) -> dict[str, object] | str:
        """
        Stop playback on a specified remote device in AudioStation.

        Parameters
        ----------
        device : str
            The ID of the remote device on which to stop playback.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the stop status or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'control', 'id': device,
                     'version': info['maxVersion'], 'action': 'stop'}

        return self.request_data(api_name, api_path, req_param)

    def remote_next(self, device: str) -> dict[str, object] | str:
        """
        Skip to the next track on a specified remote device in AudioStation.

        Parameters
        ----------
        device : str
            The ID of the remote device on which to skip to the next track.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the status of the operation or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'control', 'id': device,
                     'version': info['maxVersion'], 'action': 'next'}

        return self.request_data(api_name, api_path, req_param)

    def remote_prev(self, device: str) -> dict[str, object] | str:
        """
        Skip to the previous track on a specified remote device in AudioStation.

        Parameters
        ----------
        device : str
            The ID of the remote device on which to skip to the previous track.

        Returns
        -------
        dict[str, object] or str
            A dictionary containing the status of the operation or a string in case of an error.
        """
        api_name = 'SYNO.AudioStation.RemotePlayer'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'method': 'control', 'id': device,
                     'version': info['maxVersion'], 'action': 'prev'}

        return self.request_data(api_name, api_path, req_param)

    def audiostream_stream(self, id: str) -> dict:
        """
        Start audio streaming for a given media ID.

        Parameters
        ----------
        id : str
            Media ID to stream (from ``list_media_info``).

        Returns
        -------
        dict
            Stream URL and metadata.
        """
        api_name = "SYNO.AudioPlayer.Stream"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "stream",
            "version": 2,
            "id": id,
        }
        return self.request_data(api_name, api_path, req_param)

    def audiostream_transcode(self, id: str) -> dict:
        """
        Transcode an audio stream to a different format.

        Parameters
        ----------
        id : str
            Media ID to transcode (from ``list_media_info``).

        Returns
        -------
        dict
            Transcode stream URL and metadata.
        """
        api_name = "SYNO.AudioPlayer.Stream"
        info = self.gen_list[api_name]
        api_path = info["path"]
        req_param = {
            "method": "transcode",
            "version": 2,
            "id": id,
        }
        return self.request_data(api_name, api_path, req_param)

    # ------------------------------------------------------------------
    # SYNO.AudioStation.VoiceAssistant: search, covers, playlists and
    # streaming for the voice assistant.
    # ------------------------------------------------------------------

    def _voice_call(self,
                    api_name: str,
                    method: str,
                    post: bool = False,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Call a voice assistant namespace, walking versions down on 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.AudioStation.VoiceAssistant.Browse``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The call result for the voice assistant namespace, walking versions
            down on 103.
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

    def voice_browse_search(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Search the audio library for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for audio library for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Browse'
        return self._voice_call(api_name, 'search',
                                post=False, **params)

    def voice_browse_count_search(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Count the search results for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The number of search results for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Browse'
        return self._voice_call(api_name, 'count_search',
                                post=False, **params)

    def voice_browse_get_cover(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the cover of an album or a song for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cover of an album or a song for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Browse'
        return self._voice_call(api_name, 'get_cover',
                                post=False, **params)

    def voice_browse_get_playlist(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get a playlist for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The playlist for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Browse'
        return self._voice_call(api_name, 'get_playlist',
                                post=False, **params)

    def voice_browse_search_playlist(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Search the playlists for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for playlists for the voice assistant under
            ``data`` (``count``, ``playlist_id``, ``track``).
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Browse'
        return self._voice_call(api_name, 'search_playlist',
                                post=False, **params)

    def voice_challenge_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the challenge string of the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The challenge string of the voice assistant under ``data``
            (``challengeString``).
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Challenge'
        return self._voice_call(api_name, 'get',
                                post=False, **params)

    def voice_info_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the voice assistant information and its transcode capabilities.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The voice assistant information and its transcode capabilities
            under ``data`` (``transcode_capability``, ``version``).
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Info'
        return self._voice_call(api_name, 'get',
                                post=False, **params)

    def voice_stream(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Stream a song for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stream result for the song for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Stream'
        return self._voice_call(api_name, 'stream',
                                post=False, **params)

    def voice_transcode(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Transcode a song for the voice assistant.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The transcode result for the song for the voice assistant.
        """
        api_name = 'SYNO.AudioStation.VoiceAssistant.Stream'
        return self._voice_call(api_name, 'transcode',
                                post=False, **params)


class AudioStationLibrary(base_api.BaseApi):
    """
    Audio Station library: albums, artists, genres, lyrics, radio, playlists.

    The Audio Station namespaces live on their own endpoints
    (``AudioStation/song.cgi`` and similar) and use different versions: every
    method declares the version it sends.
    """

    def _as_call(self,
                 api_name: str,
                 method: str,
                 api_version: int,
                 post: bool = False,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Call an Audio Station namespace on a confirmed version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.AudioStation.Song``.
        method : str
            Method name.
        api_version : int
            API version to send.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The call result for the Audio Station namespace on a confirmed
            version.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(
            api_name, info['path'], req_param,
            method='post' if post else None)

    def as_album_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        List the albums.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The albums under ``data`` (``albums``, ``offset``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.Album', 'list', 3,
                             post=False, **params)

    def as_artist_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the artists.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The artists under ``data`` (``artists``, ``offset``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.Artist', 'list', 4,
                             post=False, **params)

    def as_composer_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the composers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The composers under ``data`` (``composers``, ``offset``,
            ``total``).
        """
        return self._as_call('SYNO.AudioStation.Composer', 'list', 2,
                             post=False, **params)

    def as_folder_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the folders.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The folders under ``data`` (``folder_total``, ``id``, ``items``,
            ``offset``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.Folder', 'list', 3,
                             post=False, **params)

    def as_genre_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        List the genres.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The genres under ``data`` (``genres``, ``offset``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.Genre', 'list', 3,
                             post=False, **params)

    def as_genre_list_default_genre(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        List the default genres.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The default genres under ``data`` (``default_genres``, ``total``).
        """
        return self._as_call(
            'SYNO.AudioStation.Genre', 'list_default_genre', 3,
            post=False, **params)

    def as_lyrics_getlyrics(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the lyrics of a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The lyrics of a song.
        """
        return self._as_call('SYNO.AudioStation.Lyrics', 'getlyrics', 2,
                             post=False, **params)

    def as_lyricssearch_searchlyrics(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Search the lyrics of a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for lyrics of a song.
        """
        return self._as_call(
            'SYNO.AudioStation.LyricsSearch', 'searchlyrics', 2,
            post=True, **params)

    def as_mediaserver_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the media servers.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The media servers under ``data`` (``list``, ``offset``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.MediaServer', 'list', 1,
                             post=False, **params)

    def as_pin_pin(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Pin a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pin result for the song.
        """
        return self._as_call('SYNO.AudioStation.Pin', 'pin', 1,
                             post=True, **params)

    def as_pin_reorder(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Reorder the pinned songs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the pinned songs are reordered.
        """
        return self._as_call('SYNO.AudioStation.Pin', 'reorder', 1,
                             post=True, **params)

    def as_pin_unpin(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Unpin a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unpin result for the song.
        """
        return self._as_call('SYNO.AudioStation.Pin', 'unpin', 1,
                             post=True, **params)

    def as_playlist_getinfo(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the playlist information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The playlist information.
        """
        return self._as_call('SYNO.AudioStation.Playlist', 'getinfo', 3,
                             post=False, **params)

    def as_playlist_saveplaying(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Save the playing queue as a playlist.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the playing queue as a playlist.
        """
        return self._as_call('SYNO.AudioStation.Playlist', 'saveplaying', 3,
                             post=True, **params)

    def as_playlist_savesearch(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Save a search as a playlist.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the search as a playlist.
        """
        return self._as_call('SYNO.AudioStation.Playlist', 'savesearch', 3,
                             post=True, **params)

    def as_proxy_getsonginfo(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the song information through the proxy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The song information through the proxy under ``data`` (``title``).
        """
        return self._as_call('SYNO.AudioStation.Proxy', 'getsonginfo', 2,
                             post=False, **params)

    def as_proxy_getstreamid(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the stream id of a song through the proxy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The stream id of a song through the proxy.
        """
        return self._as_call('SYNO.AudioStation.Proxy', 'getstreamid', 2,
                             post=False, **params)

    def as_radio_list(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        List the radio stations.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The radio stations under ``data`` (``offset``, ``radios``,
            ``total``).
        """
        return self._as_call('SYNO.AudioStation.Radio', 'list', 2,
                             post=False, **params)

    def as_radio_search(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Search the radio stations.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results for radio stations.
        """
        return self._as_call('SYNO.AudioStation.Radio', 'search', 2,
                             post=True, **params)

    def as_remoteplayer_getstatus(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the status of a remote player.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of a remote player.
        """
        return self._as_call('SYNO.AudioStation.RemotePlayer', 'getstatus', 3,
                             post=False, **params)

    def as_remoteplayer_testpassword(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        Test the connection to a remote player with its password.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The test result for the connection to a remote player with its
            password.
        """
        return self._as_call(
            'SYNO.AudioStation.RemotePlayer', 'testpassword', 3,
            post=True, **params)

    def as_remoteplayerstatus_getstatus(self,
                                        **params: object,
                                        ) -> dict[str, object] | str:
        """
        Get the status of the remote players.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the remote players.
        """
        return self._as_call(
            'SYNO.AudioStation.RemotePlayerStatus', 'getstatus', 2,
            post=False, **params)

    def as_search_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the search results.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The search results under ``data`` (``albumTotal``, ``albums``,
            ``artistTotal``, ``artists``, ``songTotal``, ``songs``).
        """
        return self._as_call('SYNO.AudioStation.Search', 'list', 1,
                             post=False, **params)

    def as_song_getsharing(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the sharing information of a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing information of a song.
        """
        return self._as_call('SYNO.AudioStation.Song', 'getsharing', 3,
                             post=False, **params)

    def as_song_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the songs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The songs under ``data`` (``offset``, ``songs``, ``total``).
        """
        return self._as_call('SYNO.AudioStation.Song', 'list', 3,
                             post=False, **params)

    def as_tag_getinfo(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the information of a tag.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The information of a tag.
        """
        return self._as_call('SYNO.AudioStation.Tag', 'getinfo', 1,
                             post=False, **params)

    def as_tag_list(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        List the tags.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The tags.
        """
        return self._as_call('SYNO.AudioStation.Tag', 'list', 1,
                             post=False, **params)

    def as_download_download(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Download a song.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The download result for the song.
        """
        return self._as_call('SYNO.AudioStation.Download', 'download', 1,
                             **params)
