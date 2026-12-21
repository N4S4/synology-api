"""DNS Server package API wrapper."""
from __future__ import annotations

from . import base_api


class DNSServer(base_api.BaseApi):
    """
    DNS Server: zones, records, views, keys, logs and forwarding.

    The classes in this family do not contain ``Core`` in their name: without
    ``application`` the API list would stay empty and every method would raise
    KeyError. The constructor sets the correct filter.

    Parameters
    ----------
    *args
        Positional arguments forwarded to ``BaseApi``.
    **kwargs
        Keyword arguments forwarded to ``BaseApi``. ``application`` is
        forced to ``DNSServer`` unless the caller sets it.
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
            forced to ``DNSServer`` unless the caller sets it.
        """
        kwargs.setdefault('application', 'DNSServer')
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
            Namespace, for example ``SYNO.DNSServer.Zone``.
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

    def dns_advance_conf_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the DNS Server advance configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The advance configuration, with ``max_cache_size``, ``max_cache_time``, ``max_log_size``, ``max_recursion_client`` and ``max_tcp_client``.
        """
        api_name = 'SYNO.DNSServer.AdvanceConf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def dns_advance_conf_set(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Set the DNS Server advance configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.AdvanceConf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def condition_list(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        List the conditional forwarder conditions.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The conditional forwarder conditions.
        """
        api_name = 'SYNO.DNSServer.Condition'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def condition_create(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Create a conditional forwarder condition.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Condition'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def condition_set(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Update a conditional forwarder condition.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Condition'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def condition_delete(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Delete a conditional forwarder condition.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.Condition'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def dlz_set(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        Set a DLZ configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.DLZ'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def dlz_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete a DLZ configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.DLZ'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def daemon_status_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get the DNS Server daemon status.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The daemon status, with ``memory_alert``, ``recursive_clients`` and ``tcp_clients``.
        """
        api_name = 'SYNO.DNSServer.DaemonStatus'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def key_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the TSIG keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The TSIG keys, with ``items`` and ``total``.
        """
        api_name = 'SYNO.DNSServer.Key'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def key_create(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Create a TSIG key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Key'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def key_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete a TSIG key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.Key'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def key_import(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Import a TSIG key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result.
        """
        api_name = 'SYNO.DNSServer.Key'
        return self._pkg_call(api_name, 'import',
                              post=True, **params)

    def key_export(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Export the TSIG keys.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported key data.
        """
        api_name = 'SYNO.DNSServer.Key'
        return self._pkg_call(api_name, 'export',
                              post=False, **params)

    def listen_iface_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the listening interfaces.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The listening interfaces, with ``listen_interfaces_info``.
        """
        api_name = 'SYNO.DNSServer.ListenIface'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def listen_iface_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Set the listening interfaces.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.ListenIface'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def log_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the DNS Server logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The logs, with ``items`` and ``total``.
        """
        api_name = 'SYNO.DNSServer.Log'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def log_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete the DNS Server logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.Log'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def log_export(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Export the DNS Server logs.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported log data.
        """
        api_name = 'SYNO.DNSServer.Log'
        return self._pkg_call(api_name, 'export',
                              post=False, **params)

    def log_conf_get(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the DNS Server log configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The log configuration, with the ``enable_*`` flags and ``severity``.
        """
        api_name = 'SYNO.DNSServer.Log.Conf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def log_conf_set(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Set the DNS Server log configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Log.Conf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def resolution_conf_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the DNS Server resolution configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The resolution configuration, with ``forward_enable`` and ``forwarder1``.
        """
        api_name = 'SYNO.DNSServer.ResolutionConf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def resolution_conf_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Set the DNS Server resolution configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.ResolutionConf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def view_list(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        List the DNS views.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The views, with ``items`` and ``total``.
        """
        api_name = 'SYNO.DNSServer.View'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def view_get(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get a DNS view.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The view details.
        """
        api_name = 'SYNO.DNSServer.View'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def view_create(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Create a DNS view.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.View'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def view_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Update a DNS view.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.View'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def view_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a DNS view.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.View'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def zone_list(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        List the DNS zones.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The zones, with ``items`` and ``total``.
        """
        api_name = 'SYNO.DNSServer.Zone'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def zone_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a DNS zone.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.Zone'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def zone_import(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Import a DNS zone.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result.
        """
        api_name = 'SYNO.DNSServer.Zone'
        return self._pkg_call(api_name, 'import',
                              post=True, **params)

    def zone_export(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Export a DNS zone.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The exported zone data.
        """
        api_name = 'SYNO.DNSServer.Zone'
        return self._pkg_call(api_name, 'export',
                              post=False, **params)

    def zone_forward_conf_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create a forward zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Zone.ForwardZoneConf'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def zone_forward_conf_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get a forward zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The forward zone configuration.
        """
        api_name = 'SYNO.DNSServer.Zone.ForwardZoneConf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def zone_forward_conf_set(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Set a forward zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Zone.ForwardZoneConf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def zone_master_conf_create(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Create a master zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Zone.MasterZoneConf'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def zone_master_conf_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get a master zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The master zone configuration.
        """
        api_name = 'SYNO.DNSServer.Zone.MasterZoneConf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def zone_master_conf_set(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Set a master zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Zone.MasterZoneConf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def zone_record_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the zone records.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The zone records.
        """
        api_name = 'SYNO.DNSServer.Zone.Record'
        return self._pkg_call(api_name, 'list',
                              post=False, **params)

    def zone_record_create(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Create a zone record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Zone.Record'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def zone_record_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Set a zone record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Zone.Record'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def zone_record_delete(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Delete a zone record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result.
        """
        api_name = 'SYNO.DNSServer.Zone.Record'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def zone_soa_get(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the zone SOA record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The zone SOA record.
        """
        api_name = 'SYNO.DNSServer.Zone.SOA'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def zone_soa_set(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Set the zone SOA record.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Zone.SOA'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def zone_slave_conf_create(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Create a slave zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result.
        """
        api_name = 'SYNO.DNSServer.Zone.SlaveZoneConf'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def zone_slave_conf_get(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get a slave zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The slave zone configuration.
        """
        api_name = 'SYNO.DNSServer.Zone.SlaveZoneConf'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def zone_slave_conf_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Set a slave zone configuration.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result.
        """
        api_name = 'SYNO.DNSServer.Zone.SlaveZoneConf'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def zone_slave_conf_transform_to_master(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Transform a slave zone into a master zone.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The transform result.
        """
        api_name = 'SYNO.DNSServer.Zone.SlaveZoneConf'
        return self._pkg_call(api_name, 'transform_to_master',
                              post=True, **params)
