"""
Synology Web Station API wrapper.

Wraps the SYNO.WebStation.* APIs for managing web server
virtual hosts, PHP/Python profiles, portals, and services
on DSM 7.x+.

Requires Web Station package installed on the target NAS.

API endpoints
~~~~~~~~~~~~~
- SYNO.WebStation.Status      -- Web Station status
- SYNO.WebStation.Default      -- Default server settings
- SYNO.WebStation.HTTP.VHost   -- Virtual host management
- SYNO.WebStation.PHP.*        -- PHP configuration & profiles
- SYNO.WebStation.Python.*     -- Python configuration & profiles
- SYNO.WebStation.ErrorPage    -- Custom error pages
- SYNO.WebStation.WebService.Portal -- Portal management
- SYNO.WebStation.WebService.Service -- Service management
- SYNO.WebStation.Package      -- Package web settings
- SYNO.WebStation.Shortcut     -- URL shortcuts
- SYNO.WebStation.Task         -- Background tasks
"""

from __future__ import annotations

from typing import Any

from synology_api.base_api import BaseApi


class WebStation(BaseApi):
    """
    Synology Web Station API client.

    Manages Web Station virtual hosts, PHP/Python runtimes,
    web service portals, error pages, URL shortcuts, and
    background tasks via the SYNO.WebStation.* WebAPI
    endpoints.

    Requires Web Station package installed on the target NAS.
    """

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Status - Status
    # ═══════════════════════════════════════════════════════════════════════

    def ws_status(self) -> dict[str, object] | str:
        """
        Get Web Station status and backend information.

        Returns
        -------
        dict[str, object] or str
            Status including available backends (PHP, Python,
            server), current backend, home share, and
            web service configuration.

        Examples
        --------
            >>> ws.ws_status()
        """
        api_name = "SYNO.WebStation.Status"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Default - Default Server
    # ═══════════════════════════════════════════════════════════════════════

    def ws_default(self) -> dict[str, object] | str:
        """
        Get default web server configuration.

        Returns
        -------
        dict[str, object] or str
            Default backend server, PHP settings, and
            user directory configuration.

        Examples
        --------
            >>> ws.ws_default()
        """
        api_name = "SYNO.WebStation.Default"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.HTTP.VHost - Virtual Hosts
    # ═══════════════════════════════════════════════════════════════════════

    def ws_vhost_list(self) -> dict[str, object] | str:
        """
        List all virtual hosts.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"hosts": [...], "total": N}, "success": true}``.
            Each host includes name, document root, ports,
            and PHP backend.

        Examples
        --------
            >>> ws.ws_vhost_list()
        """
        api_name = "SYNO.WebStation.HTTP.VHost"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.PHP - PHP Configuration
    # ═══════════════════════════════════════════════════════════════════════

    def ws_php_info(self) -> dict[str, object] | str:
        """
        Get PHP configuration and available extensions.

        Returns
        -------
        dict[str, object] or str
            PHP metadata, default settings, and available
            PHP extensions list.

        Examples
        --------
            >>> ws.ws_php_info()
        """
        api_name = "SYNO.WebStation.PHP"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    def ws_php_profile_list(self) -> dict[str, object] | str:
        """
        List PHP profiles.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"profiles": [...], "total": N}, "success": true}``.
            Each profile includes version, extensions, and
            custom PHP settings.

        Examples
        --------
            >>> ws.ws_php_profile_list()
        """
        api_name = "SYNO.WebStation.PHP.Profile"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Python - Python Configuration
    # ═══════════════════════════════════════════════════════════════════════

    def ws_python_info(self) -> dict[str, object] | str:
        """
        Get Python configuration metadata.

        Returns
        -------
        dict[str, object] or str
            Python runtime metadata and available versions.

        Examples
        --------
            >>> ws.ws_python_info()
        """
        api_name = "SYNO.WebStation.Python"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    def ws_python_profile_list(self) -> dict[str, object] | str:
        """
        List Python profiles.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"profiles": [...], "total": N}, "success": true}``.
            Each profile includes Python version, virtualenv
            path, and WSGI configuration.

        Examples
        --------
            >>> ws.ws_python_profile_list()
        """
        api_name = "SYNO.WebStation.Python.Profile"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.ErrorPage - Custom Error Pages
    # ═══════════════════════════════════════════════════════════════════════

    def ws_error_page_list(self) -> dict[str, object] | str:
        """
        List custom error page profiles.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"profiles": [...]}, "success": true}``.

        Examples
        --------
            >>> ws.ws_error_page_list()
        """
        api_name = "SYNO.WebStation.ErrorPage"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.WebService.Portal - Portals
    # ═══════════════════════════════════════════════════════════════════════

    def ws_portal_list(self) -> dict[str, object] | str:
        """
        List web service portals.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"portals": [...]}, "success": true}``.
            Portals are the entry points that map hostnames
            and ports to web services.

        Examples
        --------
            >>> ws.ws_portal_list()
        """
        api_name = "SYNO.WebStation.WebService.Portal"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.WebService.Service - Services
    # ═══════════════════════════════════════════════════════════════════════

    def ws_service_list(self) -> dict[str, object] | str:
        """
        List web services.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"services": [...]}, "success": true}``.

        Examples
        --------
            >>> ws.ws_service_list()
        """
        api_name = "SYNO.WebStation.WebService.Service"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Package - Package Web Settings
    # ═══════════════════════════════════════════════════════════════════════

    def ws_package_list(self) -> dict[str, object] | str:
        """
        List packages with web service configuration.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"packages": [...]}, "success": true}``.

        Examples
        --------
            >>> ws.ws_package_list()
        """
        api_name = "SYNO.WebStation.Package"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Shortcut - URL Shortcuts
    # ═══════════════════════════════════════════════════════════════════════

    def ws_shortcut_list(self) -> dict[str, object] | str:
        """
        List URL shortcuts/redirects.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"shortcuts": [...]}, "success": true}``.

        Examples
        --------
            >>> ws.ws_shortcut_list()
        """
        api_name = "SYNO.WebStation.Shortcut"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # SYNO.WebStation.Task - Background Tasks
    # ═══════════════════════════════════════════════════════════════════════

    def ws_task_list(self) -> dict[str, object] | str:
        """
        List Web Station background tasks.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"tasks": [...]}, "success": true}``.

        Examples
        --------
            >>> ws.ws_task_list()
        """
        api_name = "SYNO.WebStation.Task"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name,
            info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )


class WebStationScriptLanguage(BaseApi):
    """
    Script language engines, installation and service state for Web Station.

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
        Call a Web Station package namespace, trying older versions on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.WebStation.ScriptLanguage``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST instead of GET. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The decoded response from the requested namespace method.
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

    def ws_script_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the installed script language engines.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The script language entries under ``data['scripts']``.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def ws_script_create(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Install a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the script language.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def ws_script_update(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the script language.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def ws_script_remove(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Remove a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the script language is removed.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def ws_script_start(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Start a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the script language is started.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'start',
                              post=True, **params)

    def ws_script_pause(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Pause a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the script language is paused.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'pause',
                              post=True, **params)

    def ws_script_rebuild(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Rebuild the environment of a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the environment is rebuilt.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'rebuild',
                              post=True, **params)

    def ws_script_upgrade(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Upgrade a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upgrade result for the script language.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'upgrade',
                              post=True, **params)

    def ws_script_restore(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Restore a script language engine.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The restore result for the script language.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage'
        return self._pkg_call(api_name, 'restore',
                              post=True, **params)

    def ws_script_utils_get_version(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the script language utility version.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The utility version result returned by DSM.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage.Utils'
        return self._pkg_call(api_name, 'get_version',
                              post=False, **params)

    def ws_script_utils_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the script language utility data.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The utility payload returned by the ``get`` method.
        """
        api_name = 'SYNO.WebStation.ScriptLanguage.Utils'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)


class WebStationSites(BaseApi):
    """
    Web Station backups, portals, web services and portal logs.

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
        Call a Web Station package namespace, trying older versions on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.WebStation.WebService.Portal``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST instead of GET. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The decoded response from the requested namespace method.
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

    def ws_backup_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List Web Station backup repositories.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup repositories under ``data['repositories']``.
        """
        api_name = 'SYNO.WebStation.Backup'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def ws_backup_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get one Web Station backup repository.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backup repository details for the requested ID.
        """
        api_name = 'SYNO.WebStation.Backup'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ws_backup_export(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Export a Web Station backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the Web Station backup.
        """
        api_name = 'SYNO.WebStation.Backup'
        return self._pkg_call(api_name, 'export',
                              post=True, **params)

    def ws_backup_remove(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Remove a Web Station backup.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the Web Station backup.
        """
        api_name = 'SYNO.WebStation.Backup'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def ws_portal_create(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Create a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the web service portal.
        """
        api_name = 'SYNO.WebStation.WebService.Portal'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def ws_portal_update(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Update a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the web service portal.
        """
        api_name = 'SYNO.WebStation.WebService.Portal'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def ws_portal_remove(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Remove a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the portal is removed.
        """
        api_name = 'SYNO.WebStation.WebService.Portal'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def ws_portal_log_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the log of a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The portal log entries for the requested portal.
        """
        api_name = 'SYNO.WebStation.WebService.Portal.Log'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def ws_portal_log_export(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Export the log of a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the portal log.
        """
        api_name = 'SYNO.WebStation.WebService.Portal.Log'
        return self._pkg_call(api_name, 'export',
                              post=True, **params)

    def ws_portal_log_remove(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Remove the log of a web service portal.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the portal log.
        """
        api_name = 'SYNO.WebStation.WebService.Portal.Log'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def ws_service_create(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Create a web service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the web service.
        """
        api_name = 'SYNO.WebStation.WebService.Service'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def ws_service_update(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update a web service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the web service.
        """
        api_name = 'SYNO.WebStation.WebService.Service'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def ws_service_check(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Check a web service configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The check result for the web service configuration.
        """
        api_name = 'SYNO.WebStation.WebService.Service'
        return self._pkg_call(api_name, 'check',
                              post=True, **params)

    def ws_service_remove(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Remove a web service.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the web service is removed.
        """
        api_name = 'SYNO.WebStation.WebService.Service'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)


class WebStationDocker(BaseApi):
    """
    Docker images used by Web Station services.

    Uses the full API list (``gen_list``): the namespace does not contain
    ``Core`` and would not be visible with the default filter.
    """

    def _rest_call(self,
                   api_name: str,
                   method: str,
                   api_version: int,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Call a Web Station namespace at a fixed API version.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.WebStation.Docker``.
        method : str
            Method name.
        api_version : int
            API version confirmed by the probe.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The decoded response for the requested namespace call.
        """
        info = self.gen_list[api_name]
        req_param = {'version': api_version, 'method': method}
        req_param.update(params)
        return self.request_data(api_name, info['path'], req_param)

    def wsd_docker_hash(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the Docker image hash for a tag.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The image hash result for the requested Docker tag.
        """
        return self._rest_call('SYNO.WebStation.Docker', 'hash', 1,
                               **params)

    def wsd_docker_tags(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        List the Docker image tags.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Docker image tags under ``data['tags']`` and the ``network`` flag.
        """
        return self._rest_call('SYNO.WebStation.Docker', 'tags', 1,
                               **params)
