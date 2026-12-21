"""SSO Server package API wrapper."""
from __future__ import annotations

from . import base_api


class SSO(base_api.BaseApi):
    """
    SSO Server: backends, apps, certificate, OIDC, SAML and sessions.

    The classes in this family do not contain ``Core`` in their name: without
    ``application`` the API list would stay empty and every method would raise
    KeyError. The constructor sets the correct filter.

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``SSO`` unless the caller sets it.
    """

    def __init__(self,
                 *args,
                 **kwargs,
                 ) -> None:
        """
        Initialize the client with the right API list context.

        Parameters
        ----------
        *args
            Positional arguments forwarded to ``BaseApi``.
        **kwargs
            Keyword arguments forwarded to ``BaseApi``. ``application`` is
            forced to ``SSO`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'SSO')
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
            Namespace, for example ``SYNO.SSO.Backend``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            API response.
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

    def backend_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the SSO backend configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The backend configuration, with ``enable_local_sso``, ``protocol`` and the session and token times.
        """
        api_name = 'SYNO.SSO.Backend'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def backend_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set the SSO backend configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result, with the current ``sso_login_image``.
        """
        api_name = 'SYNO.SSO.Backend'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def access_token_verify(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Verify an access token.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The verification result.
        """
        api_name = 'SYNO.SSO.Backend.AccessToken'
        return self._pkg_call(api_name, 'verify',
                              post=True, **params)

    def access_token_exchange(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Exchange an authorization code for an access token.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The token exchange result.
        """
        api_name = 'SYNO.SSO.Backend.AccessToken'
        return self._pkg_call(api_name, 'exchange',
                              post=True, **params)

    def application_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the registered SSO applications.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The applications, with ``data`` and ``total``.
        """
        api_name = 'SYNO.SSO.Backend.Application'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def application_add(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Add a registered SSO application.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result.
        """
        api_name = 'SYNO.SSO.Backend.Application'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def application_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Update a registered SSO application.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.Application'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def application_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Delete a registered SSO application.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SSO.Backend.Application'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def certificate_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the SSO certificate details.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The certificate details, with ``enddate``, ``sha1_fingerprint`` and ``subject``.
        """
        api_name = 'SYNO.SSO.Backend.Certificate'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def certificate_export(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Export the SSO certificate.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported certificate.
        """
        api_name = 'SYNO.SSO.Backend.Certificate'
        return self._pkg_call(api_name, 'export',
                              post=False, **params)

    def certificate_renew(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Renew the SSO certificate.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The renew result.
        """
        api_name = 'SYNO.SSO.Backend.Certificate'
        return self._pkg_call(api_name, 'renew',
                              post=True, **params)

    def log_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the SSO logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SSO logs.
        """
        api_name = 'SYNO.SSO.Backend.Log'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def log_export(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Export the SSO logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data.
        """
        api_name = 'SYNO.SSO.Backend.Log'
        return self._pkg_call(api_name, 'export',
                              post=False, **params)

    def log_clear(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Clear the SSO logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result.
        """
        api_name = 'SYNO.SSO.Backend.Log'
        return self._pkg_call(api_name, 'clear',
                              post=True, **params)

    def log_get_delete_rules(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the SSO log rotation rules.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log rules, with ``log_rotate_size`` and ``log_rotate_time``.
        """
        api_name = 'SYNO.SSO.Backend.Log'
        return self._pkg_call(api_name, 'get_delete_rules',
                              post=False, **params)

    def log_set_delete_rules(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Set the SSO log rotation rules.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.Log'
        return self._pkg_call(api_name, 'set_delete_rules',
                              post=True, **params)

    def oidc_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the OIDC configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The OIDC configuration, with ``oidc_enabled`` and ``oidc_jwks_key_id``.
        """
        api_name = 'SYNO.SSO.Backend.OIDC'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def oidc_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Set the OIDC configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.OIDC'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def oidc_renew(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Renew the OIDC signing keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The new keys, under ``keys``.
        """
        api_name = 'SYNO.SSO.Backend.OIDC'
        return self._pkg_call(api_name, 'renew',
                              post=True, **params)

    def oidc_renew_secret(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Renew the OIDC client secret.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The renew result.
        """
        api_name = 'SYNO.SSO.Backend.OIDC'
        return self._pkg_call(api_name, 'renew_secret',
                              post=True, **params)

    def saml_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the SAML configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The SAML configuration, including ``saml_metadata`` when available.
        """
        api_name = 'SYNO.SSO.Backend.SAML'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def saml_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Set the SAML configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.SAML'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def saml_export_metadata(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Export the SAML metadata.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported metadata XML.
        """
        api_name = 'SYNO.SSO.Backend.SAML'
        return self._pkg_call(api_name, 'export_metadata',
                              post=False, **params)

    def synosso_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the Synology SSO configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Synology SSO configuration, with ``enable_synosso`` and ``enable_https_port``.
        """
        api_name = 'SYNO.SSO.Backend.SYNOSSO'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def synosso_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set the Synology SSO configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.SYNOSSO'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def session_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Update an SSO session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SSO.Backend.Session'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def session_delete(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Delete an SSO session.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SSO.Backend.Session'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)


class SynologyAccount(base_api.BaseApi):
    """
    Synology Account: guests, groups, encryption and API runner.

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
            Namespace, for example ``SYNO.SAS.Guest``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            API response.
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

    def sas_guest_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get the guest settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The guest settings.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def sas_guest_set(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Set the guest settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def sas_guest_invite(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Invite a guest.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The invite result.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'invite',
                              post=True, **params)

    def sas_guest_authorize(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Authorize a guest.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The authorize result.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'authorize',
                              post=True, **params)

    def sas_guest_cancel(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Cancel a guest invitation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The cancel result, with ``status``.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'cancel',
                              post=True, **params)

    def sas_guest_notify(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Notify a guest.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The notify result.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'notify',
                              post=True, **params)

    def sas_guest_stat(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the guest statistics.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The guest statistics.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'stat',
                              post=False, **params)

    def sas_guest_get_email(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the guest email.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The guest email.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'get_email',
                              post=False, **params)

    def sas_guest_get_package_url(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Get the package URL for a guest.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The package URL.
        """
        api_name = 'SYNO.SAS.Guest'
        return self._pkg_call(api_name, 'get_package_url',
                              post=False, **params)

    def sas_group_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get the Synology Account group settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The group settings.
        """
        api_name = 'SYNO.SAS.Group'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def sas_group_set(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Set the Synology Account group settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SAS.Group'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def sas_group_members_list(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        List the Synology Account group members.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The group members.
        """
        api_name = 'SYNO.SAS.Group.Members'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def sas_group_members_add(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Add members to a Synology Account group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The add result.
        """
        api_name = 'SYNO.SAS.Group.Members'
        return self._pkg_call(api_name, 'add',
                              post=True, **params)

    def sas_group_members_remove(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Remove members from a Synology Account group.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result.
        """
        api_name = 'SYNO.SAS.Group.Members'
        return self._pkg_call(api_name, 'remove',
                              post=True, **params)

    def sas_api_runner_upload(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Upload an API Runner script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The upload result.
        """
        api_name = 'SYNO.SAS.APIRunner'
        return self._pkg_call(api_name, 'upload',
                              post=True, **params)

    def sas_api_runner_adapter(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Adapt an API Runner script to the environment.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The adapt result.
        """
        api_name = 'SYNO.SAS.APIRunner'
        return self._pkg_call(api_name, 'adapter',
                              post=True, **params)

    def sas_api_runner_exec(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Execute an API Runner script.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The execution result.
        """
        api_name = 'SYNO.SAS.APIRunner'
        return self._pkg_call(api_name, 'exec',
                              post=True, **params)

    def sas_api_runner_chatbot_receive(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Receive a chatbot message.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The receive result.
        """
        api_name = 'SYNO.SAS.APIRunner.Chatbot'
        return self._pkg_call(api_name, 'receive',
                              post=True, **params)

    def sas_encryption_status(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the SAS encryption status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The encryption status.
        """
        api_name = 'SYNO.SAS.Encryption'
        return self._pkg_call(api_name, 'status',
                              post=False, **params)

    def sas_encryption_exchange(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Exchange the SAS encryption keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exchanged keys.
        """
        api_name = 'SYNO.SAS.Encryption'
        return self._pkg_call(api_name, 'exchange',
                              post=True, **params)
