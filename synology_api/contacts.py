"""
Synology Contacts API wrapper.

This module provides a Python interface for accessing contacts, address books, labels,
and organizational units on Synology NAS devices.
"""

from __future__ import annotations

import json
from typing import Optional

from . import base_api


class Contacts(base_api.BaseApi):
    """
    Synology Contacts API implementation.

    Provides read-only access to address books, contacts, labels, external sources,
    and organizational units.
    """

    def get_addressbook_list(self) -> dict[str, object] | str:
        """
        Get the list of address books.

        Returns
        -------
        dict[str, object] or str
            Address book list or error message.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def get_contact_list(
        self,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> dict[str, object] | str:
        """
        Get the list of contacts.

        Parameters
        ----------
        limit : int, optional
            Maximum number of contacts to return.
        offset : int, optional
            Starting index for pagination.

        Returns
        -------
        dict[str, object] or str
            Contact list or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        if limit is not None:
            req_param['limit'] = limit
        if offset is not None:
            req_param['offset'] = offset

        return self.request_data(api_name, api_path, req_param)

    def get_contact(self, contact_ids: int | list[int]) -> dict[str, object] | str:
        """
        Get one or more contacts by ID.

        Parameters
        ----------
        contact_ids : int or list[int]
            A single contact ID or a list of contact IDs.

        Returns
        -------
        dict[str, object] or str
            Contact details or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']

        if isinstance(contact_ids, (int, str)):
            contact_ids = [contact_ids]

        req_param = {'version': info['maxVersion'], 'method': 'get',
                     'ids': json.dumps([int(cid) for cid in contact_ids])}

        return self.request_data(api_name, api_path, req_param)

    def get_photo(self, contact_ids: int | list[int]) -> dict[str, object] | str:
        """
        Get the photos of one or more contacts.

        Parameters
        ----------
        contact_ids : int or list[int]
            A single contact ID or a list of contact IDs.

        Returns
        -------
        dict[str, object] or str
            Contact photos or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']

        if isinstance(contact_ids, (int, str)):
            contact_ids = [contact_ids]

        req_param = {'version': 1, 'method': 'get_photo',
                     'contact_ids': json.dumps([int(cid) for cid in contact_ids])}

        return self.request_data(api_name, api_path, req_param)

    def get_label_list(self) -> dict[str, object] | str:
        """
        Get the list of labels.

        Returns
        -------
        dict[str, object] or str
            Label list or error message.
        """
        api_name = 'SYNO.Contacts.Label'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def get_info(self) -> dict[str, object] | str:
        """
        Get the current user information.

        Returns
        -------
        dict[str, object] or str
            User info or error message.
        """
        api_name = 'SYNO.Contacts.Info'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'get'}

        return self.request_data(api_name, api_path, req_param)

    def get_ou_list(self) -> dict[str, object] | str:
        """
        Get the list of organizational units.

        Returns
        -------
        dict[str, object] or str
            Organizational unit list or error message.
        """
        api_name = 'SYNO.Contacts.OU'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def get_external_source_list(self) -> dict[str, object] | str:
        """
        Get the list of external contact sources.

        Returns
        -------
        dict[str, object] or str
            External source list or error message.
        """
        api_name = 'SYNO.Contacts.ExternalSource'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'], 'method': 'list'}

        return self.request_data(api_name, api_path, req_param)

    def create_contact(
        self,
        full_name: str,
        addressbook_id: Optional[int] = None,
        **kwargs
    ) -> dict[str, object] | str:
        """
        Create a new contact.

        Parameters
        ----------
        full_name : str
            Contact full name.
        addressbook_id : int, optional
            Target address book ID.
        **kwargs : dict[str, object]
            Additional contact fields (email, phone, company, etc.).

        Returns
        -------
        dict[str, object] or str
            Created contact or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'create', 'full_name': full_name}

        if addressbook_id is not None:
            req_param['addressbook_id'] = addressbook_id
        req_param.update(kwargs)

        return self.request_data(api_name, api_path, req_param)

    def delete_contact(self, contact_id: int) -> dict[str, object] | str:
        """
        Delete a contact by ID.

        Parameters
        ----------
        contact_id : int
            Contact ID.

        Returns
        -------
        dict[str, object] or str
            Result or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'delete', 'ids': json.dumps([contact_id])}

        return self.request_data(api_name, api_path, req_param)

    def set_contact(
        self,
        contact_id: int,
        **kwargs
    ) -> dict[str, object] | str:
        """
        Update an existing contact.

        Parameters
        ----------
        contact_id : int
            Contact ID.
        **kwargs : dict[str, object]
            Contact fields to update.

        Returns
        -------
        dict[str, object] or str
            Updated contact or error message.
        """
        api_name = 'SYNO.Contacts.Contact'
        info = self.gen_list[api_name]
        api_path = info['path']
        req_param = {'version': info['maxVersion'],
                     'method': 'set', 'id': contact_id}
        req_param.update(kwargs)

        return self.request_data(api_name, api_path, req_param)


class ContactsAdmin(base_api.BaseApi):
    """
    Contacts: administration and sharing settings.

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
            Namespace, for example ``SYNO.Contacts.AdminSetting``.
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

    def contacts_admin_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the Contacts administration state.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The bound domain, the migration flag and the migration counters under ``data['migration']``.
        """
        api_name = 'SYNO.Contacts.AdminSetting'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def contacts_admin_set(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Set the Contacts administration settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the Contacts administration settings.
        """
        api_name = 'SYNO.Contacts.AdminSetting'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def contacts_admin_set_sharing(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Set the address book sharing settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the address book sharing settings.
        """
        api_name = 'SYNO.Contacts.AdminSetting'
        return self._pkg_call(api_name, 'set_sharing',
                              post=True, **params)

    def contacts_admin_migrate(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Migrate the existing contacts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the migration request is accepted.
        """
        api_name = 'SYNO.Contacts.AdminSetting'
        return self._pkg_call(api_name, 'migrate',
                              post=True, **params)


class ContactsAddressbook(base_api.BaseApi):
    """
    Contacts: shared address book, import and export, members and permissions.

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
            Namespace, for example ``SYNO.Contacts.Addressbook``.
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

    def contacts_addressbook_copy_member(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Copy a member into another address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The copy result for the address book member.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'copy_member',
                              post=True, **params)

    def contacts_addressbook_create(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Create an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The create result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'create',
                              post=True, **params)

    def contacts_addressbook_delete(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Delete an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'delete',
                              post=True, **params)

    def contacts_addressbook_export(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Export an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The export result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'export',
                              post=True, **params)

    def contacts_addressbook_get(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Get an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The requested address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'get',
                              post=False, **params)

    def contacts_addressbook_import(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Import an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'import',
                              post=True, **params)

    def contacts_addressbook_import_preview(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Preview an address book import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The import preview for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'import_preview',
                              post=True, **params)

    def contacts_addressbook_list_principal(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        List the principals of an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The address book principals.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'list_principal',
                              post=False, **params)

    def contacts_addressbook_move_member(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Move a member to another address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The move result for the address book member.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'move_member',
                              post=True, **params)

    def contacts_addressbook_set(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Update an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'set',
                              post=True, **params)

    def contacts_addressbook_set_addressbook_display(self,
                                                     **params: object,
                                                     ) -> dict[str, object] | str:
        """
        Set the display settings of an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the address book display settings.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'set_addressbook_display',
                              post=True, **params)

    def contacts_addressbook_share_addressbook(self,
                                               **params: object,
                                               ) -> dict[str, object] | str:
        """
        Share an address book.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The sharing result for the address book.
        """
        api_name = 'SYNO.Contacts.Addressbook'
        return self._pkg_call(api_name, 'share_addressbook',
                              post=False, **params)
