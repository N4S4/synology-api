"""Secure SignIn Authenticator API wrapper."""
from __future__ import annotations

from . import base_api


class SecureSignIn(base_api.BaseApi):
    """
    Secure SignIn: authenticators, registration, access and verdicts.

    The namespace does not contain ``Core``: without ``application`` the API
    list would stay empty and every method would raise KeyError. The
    constructor sets the correct filter.

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``SecureSignIn`` unless the caller sets it.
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
            forced to ``SecureSignIn`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'SecureSignIn')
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
            Namespace, for example ``SYNO.SecureSignIn.Authenticator.Verdict``.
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

    def authenticator_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the registered authenticators.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The authenticators, with ``authenticators``.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def authenticator_revoke(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Revoke a registered authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator'
        return self._pkg_call(api_name, 'revoke',
                              post=True, **params)

    def authenticator_revoke_all(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Revoke all registered authenticators.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator'
        return self._pkg_call(api_name, 'revokeAll',
                              post=True, **params)

    def authenticator_update(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Update a registered authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def authenticator_ex_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the extended authenticators.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The extended authenticators.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Ex'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def authenticator_ex_revoke(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Revoke an extended authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Ex'
        return self._pkg_call(api_name, 'revoke',
                              post=True, **params)

    def authenticator_ex_revoke_all(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Revoke all extended authenticators.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Ex'
        return self._pkg_call(api_name, 'revokeAll',
                              post=True, **params)

    def authenticator_info_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the authenticator service information.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The service information, with ``hostname``, ``dsm_hw_id`` and the enable flags.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Info'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def registration_register(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Register a new authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The registration result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Registration'
        return self._pkg_call(api_name, 'register',
                              post=True, **params)

    def registration_available(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Check whether authenticator registration is available.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The availability result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Registration'
        return self._pkg_call(api_name, 'available',
                              post=False, **params)

    def registration_invite(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Invite a user to register an authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The invite result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Registration'
        return self._pkg_call(api_name, 'invite',
                              post=True, **params)

    def registration_ex_available(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether extended authenticator registration is available.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The availability result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Registration.Ex'
        return self._pkg_call(api_name, 'available',
                              post=False, **params)

    def registration_ex_invite(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Invite a user to register an extended authenticator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The invite result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Registration.Ex'
        return self._pkg_call(api_name, 'invite',
                              post=True, **params)

    def request_revoke(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Revoke an access request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The revoke result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Request'
        return self._pkg_call(api_name, 'revoke',
                              post=True, **params)

    def request_status(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the status of an access request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The request status.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Request'
        return self._pkg_call(api_name, 'status',
                              post=False, **params)

    def verdict_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the pending verdict.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The pending verdict, or ``null`` when none is waiting.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Verdict'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def verdict_approve(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Approve an access request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The approval result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Verdict'
        return self._pkg_call(api_name, 'approve',
                              post=True, **params)

    def verdict_deny(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Deny an access request.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The denial result.
        """
        api_name = 'SYNO.SecureSignIn.Authenticator.Verdict'
        return self._pkg_call(api_name, 'deny',
                              post=True, **params)

    # ------------------------------------------------------------------
    # SYNO.SecureSignIn.Fido: chiavi FIDO/WebAuthn registrate e la loro
    # registrazione. Stesso pacchetto del resto della classe.
    # ------------------------------------------------------------------

    def fido_manage_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the registered FIDO keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The FIDO keys, with ``fidos``.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def fido_manage_update(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Update a registered FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def fido_manage_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Delete a registered FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def fido_manage_delete_all(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Delete all registered FIDO keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage'
        return self._pkg_call(api_name, 'deleteAll',
                              post=True, **params)

    def fido_manage_ex_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the extended FIDO keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The extended FIDO keys.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage.Ex'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def fido_manage_ex_update(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Update an extended FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage.Ex'
        return self._pkg_call(api_name, 'update',
                              post=True, **params)

    def fido_manage_ex_delete(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Delete an extended FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage.Ex'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def fido_manage_ex_delete_all(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Delete all extended FIDO keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Manage.Ex'
        return self._pkg_call(api_name, 'deleteAll',
                              post=True, **params)

    def fido_register_get_attest(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get the FIDO registration attestation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The attestation options, with ``challenge`` and ``pubKeyCreds``.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Register'
        return self._pkg_call(api_name, 'get_attest',
                              post=False, **params)

    def fido_register_register(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Register a new FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The registration result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Register'
        return self._pkg_call(api_name, 'register',
                              post=True, **params)

    def fido_register_ex_get_attest(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the extended FIDO registration attestation.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The attestation options.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Register.Ex'
        return self._pkg_call(api_name, 'get_attest',
                              post=False, **params)

    def fido_register_ex_register(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Register a new extended FIDO key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The registration result.
        """
        api_name = 'SYNO.SecureSignIn.Fido.Register.Ex'
        return self._pkg_call(api_name, 'register',
                              post=True, **params)

    # ------------------------------------------------------------------
    # SYNO.SecureSignIn.AMFA, Method e Package: autenticazione adattiva,
    # metodi a due fattori e stato del pacchetto.
    # ------------------------------------------------------------------

    def amfa_mail_ex_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the AMFA mail settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AMFA mail settings.
        """
        api_name = 'SYNO.SecureSignIn.AMFA.Mail.Ex'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def amfa_mail_ex_verify(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Verify the AMFA mail settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The verification result.
        """
        api_name = 'SYNO.SecureSignIn.AMFA.Mail.Ex'
        return self._pkg_call(api_name, 'verify',
                              post=True, **params)

    def amfa_policy_get(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Get the AMFA policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The AMFA policy, with ``type``, ``group_list`` and ``user_list``.
        """
        api_name = 'SYNO.SecureSignIn.AMFA.Policy'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def amfa_policy_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Set the AMFA policy.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SecureSignIn.AMFA.Policy'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def amfa_suggest_conn_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the AMFA connection suggestion.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The connection suggestion, with ``need_change`` and ``url``.
        """
        api_name = 'SYNO.SecureSignIn.AMFA.SuggestConn'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def method_get(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Get the authentication method configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The method configuration, with ``mode``, ``auth_type`` and ``time``.
        """
        api_name = 'SYNO.SecureSignIn.Method'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def method_set(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Set the authentication method configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SecureSignIn.Method'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def method_admin_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the administrator authentication method configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The administrator method configuration.
        """
        api_name = 'SYNO.SecureSignIn.Method.Admin'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def method_admin_reset(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Reset the administrator authentication method.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The reset result.
        """
        api_name = 'SYNO.SecureSignIn.Method.Admin'
        return self._pkg_call(api_name, 'reset',
                              post=True, **params)

    def method_ex_get(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Get the extended authentication method configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The extended method configuration.
        """
        api_name = 'SYNO.SecureSignIn.Method.Ex'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def method_ex_get_user(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the extended authentication method for a user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The user method configuration.
        """
        api_name = 'SYNO.SecureSignIn.Method.Ex'
        return self._pkg_call(api_name, 'get_user',
                              post=False, **params)

    def method_ex_set(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Set the extended authentication method configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SecureSignIn.Method.Ex'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def package_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get the Secure SignIn package status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The package status, with ``enabled`` and ``account_status``.
        """
        api_name = 'SYNO.SecureSignIn.Package'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def package_set(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Set the Secure SignIn package status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.SecureSignIn.Package'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def package_ex_get(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Get the extended Secure SignIn package status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The extended package status.
        """
        api_name = 'SYNO.SecureSignIn.Package.Ex'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def package_request_available(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Check whether a package request is available.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The availability result.
        """
        api_name = 'SYNO.SecureSignIn.Package.Request'
        return self._pkg_call(api_name, 'available',
                              post=False, **params)
