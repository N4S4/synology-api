"""
Synology Chat API wrapper for DSM 7.3.2.

Tested against DSM 7.3.2 (DS218+) with Synology Chat Server 2.4.5-22148.
39 Chat APIs registered; 35 confirmed working (+ bot/webhook token modes).

Two authentication modes
~~~~~~~~~~~~~~~~~~~~~~~~
1. **DSM session** (username + password) -- full API access via WebAPI.
   Use ``ChatUser`` class.  Works for channel/user/post CRUD and webhook mgmt.
2. **Bot / Webhook token** (no DSM login) -- lightweight, token-only.
   Use ``ChatBot`` class.  Token from Chat UI Integration page.

Working APIs (DSM session)
~~~~~~~~~~~~~~~~~~~~~~~~~~
- SYNO.Chat.Channel.list              -- List all channels
- SYNO.Chat.Channel.archive           -- Archive a channel
- SYNO.Chat.Channel.close             -- Close (delete) a channel
- SYNO.Chat.Channel.view              -- Mark channel as read
- SYNO.Chat.Channel.Named.create      -- Create a named channel
- SYNO.Chat.Channel.Named.join        -- Join a channel after creation
- SYNO.Chat.Channel.Named.invite      -- Invite users to a channel
- SYNO.Chat.Channel.Preference.get    -- Read channel preferences
- SYNO.Chat.User.list / get           -- List/get Chat users
- SYNO.Chat.User.Preference.get       -- Read user preferences
- SYNO.Chat.Post.list / create        -- Read/send channel messages
- SYNO.Chat.Post.search               -- Search with filters (keyword, type, has, author, time)
- SYNO.Chat.Post.thread_list          -- List threads (posts with replies)
- SYNO.Chat.Post.pin / unpin          -- Pin/unpin posts
- SYNO.Chat.Post.Reaction.set         -- Add sticker reactions to posts
- SYNO.Chat.Post.Reminder.*           -- Get/set/list/delete post reminders
- SYNO.Chat.Post.Schedule.*           -- List/create/delete scheduled posts
- SYNO.Chat.Webhook.Incoming.*        -- Full CRUD incoming webhooks
- SYNO.Chat.Webhook.Outgoing.*        -- Full CRUD outgoing webhooks
- SYNO.Chat.Webhook.Slash.*           -- Full CRUD slash commands
- SYNO.Chat.Chatbot.list / set        -- List/create chatbots
- SYNO.Chat.Bot.set / delete          -- Add/remove bots from chat
- SYNO.Chat.Admin.Setting.get         -- Read admin settings
- SYNO.Chat.Sticker.list              -- List stickers
- SYNO.Chat.App.list                  -- App info

Working APIs (Bot token)
~~~~~~~~~~~~~~~~~~~~~~~~
- channel_list                        -- Channels visible to bot
- user_list                           -- Users visible to bot
- post_list                           -- Messages in a channel (bot must be member)
- chatbot (send)                      -- Send DM to users via user_ids
- post_file_get                       -- Download file attachments

Working APIs (Webhook token)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- incoming (send)                     -- Post messages to channel

Notes
-----
- Chat APIs are in ``self.gen_list`` (full_api_list), NOT ``core_list``.
- ``post_create()`` uses ``message`` key (not ``text``).
- **Sending DMs:** Synology Chat has no direct "send DM" API. DMs are
  posts to anonymous/private channels with exactly 2 members.
  Find the channel via ``channel_list()``, then use ``post_create()``.
- Webhook tokens created via API are NOT usable for sending.
  Only UI-created webhook tokens work with ``SYNO.Chat.External``.
- Bot tokens from Chat UI give access to ``channel_list/user_list/post_list``.
"""


from __future__ import annotations

import json
from typing import Any

import requests

from synology_api.base_api import BaseApi


class ChatUser(BaseApi):
    """
    Synology Chat API via DSM session (username + password).

    Wraps the SYNO.Chat.* APIs discovered on DSM 7.3.2+. 25 of 39
    registered APIs confirmed working; see module docstring for details.

    For token-based access (no DSM login), use :class:`ChatBot`.

    Notes
    -----
    Most Chat APIs require admin permissions. Error code 119 means
    the authenticated user lacks access. Error code 103 means the
    API method doesn't exist (wrong method name or version).
    """

    # ═══════════════════════════════════════════════════════════════════════
    # Channel Management (SYNO.Chat.Channel - maxVersion 5)
    # ═══════════════════════════════════════════════════════════════════════

    def channel_list(
        self, simple: bool = False
    ) -> dict[str, object] | str | dict[int, str]:
        """
        List all chat channels.

        Parameters
        ----------
        simple : bool, optional
            If True, return ``{channel_id: channel_name}``
            instead of the full JSON response.

        Returns
        -------
        dict[str, object] or str or dict[int, str]
            The channels under ``data['channels']``, or a ``{channel_id:
            name}`` mapping when ``simple=True``.

        Examples
        --------
        >>> chat.channel_list(simple=True)
        ``{1: 'General', 27: '', 42: 'test'}``
        """
        api_name = "SYNO.Chat.Channel"
        info = self.gen_list[api_name]
        result = self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )
        if simple and isinstance(result, dict) and result.get("success"):
            simple_dict = {}
            for ch in result["data"].get("channels", []):
                ch_id = ch["channel_id"]
                name = ch.get("name", "")
                if name:
                    simple_dict[ch_id] = name
                elif ch.get("members"):
                    # Empty name = DM/bot channel - show member IDs
                    members = ",".join(str(m) for m in ch["members"])
                    prefix = "BOT" if ch.get("type") == "chatbot" else "DM"
                    simple_dict[ch_id] = f"({prefix}:[{members}])"
                else:
                    simple_dict[ch_id] = ""
            return simple_dict
        return result

    def channel_create(
        self, name: str, members: list[str] | None = None
    ) -> dict[str, object] | str:
        """
        Create a new named chat channel and auto-join it.

        Parameters
        ----------
        name : str
            Channel name.
        members : list[str], optional
            User IDs to invite after creation.

        Returns
        -------
        dict[str, object] or str
            Created channel with ``channel_id`` and ``auto_join`` flag.

        Examples
        --------
            >>> chat.channel_create("my_channel")
            >>> chat.channel_create("team", members=["2", "3"])
        """
        api_name = "SYNO.Chat.Channel.Named"
        info = self.gen_list[api_name]

        # Step 1: Create the channel
        req: dict[str, Any] = {
            "version": 1, "method": "create",
            "name": name, "type": "private",
        }
        create_result = self.request_data(api_name, info["path"], req)

        if not isinstance(create_result,
                          dict) or not create_result.get("success"):
            return create_result

        ch_id = create_result["data"]["channel_id"]

        # Step 2: Auto-join (like the Synology Chat UI does)
        # Note: join may return error 117 if create already auto-joined the
        # caller - that is NOT a failure, the user is already a member.
        join_result = self.request_data(
            api_name, info["path"],
            {"version": 1, "method": "join", "channel_id": ch_id},
        )
        if isinstance(join_result, dict):
            if join_result.get("success"):
                create_result["data"]["auto_join"] = True
            else:
                err = join_result.get("error", {})
                # Error 117 = already joined (harmless)
                if isinstance(err, dict) and err.get("code") == 117:
                    create_result["data"]["auto_join"] = True
                else:
                    create_result["data"]["auto_join"] = False
                    create_result["data"]["auto_join_error"] = err

        # Step 3: Invite members if specified
        if members:
            self.channel_invite(ch_id, [int(m) for m in members])

        return create_result

    def channel_close(self, channel_id: int) -> dict[str, object] | str:
        """
        Close (delete) a chat channel.

        Parameters
        ----------
        channel_id : int
            Numeric channel ID to close.

        Returns
        -------
        dict[str, object] or str
            The close result for the chat channel.

        Examples
        --------
            >>> chat.channel_close(40)
        """
        api_name = "SYNO.Chat.Channel"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": 4, "method": "close", "channel_id": channel_id},
        )

    def channel_archive(self, channel_id: int) -> dict[str, object] | str:
        """
        Archive a chat channel.

        Parameters
        ----------
        channel_id : int
            Numeric channel ID to archive.

        Returns
        -------
        dict[str, object] or str
            The archive result for the chat channel.

        Examples
        --------
            >>> chat.channel_archive(49)
        """
        api_name = "SYNO.Chat.Channel"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": 2, "method": "archive", "channel_id": channel_id},
        )

    def channel_invite(
        self, channel_id: int, user_ids: list[int],
    ) -> dict[str, object] | str:
        """
        Invite users to a named channel.

        Parameters
        ----------
        channel_id : int
            Numeric channel ID.
        user_ids : list[int]
            List of user IDs to invite.

        Returns
        -------
        dict[str, object] or str
            The invite result for the named channel.

        Examples
        --------
            >>> chat.channel_invite(42, [3])
        """
        api_name = "SYNO.Chat.Channel.Named"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": 1,
                "method": "invite",
                "channel_id": channel_id,
                "user_ids": json.dumps(user_ids),
                "channel_key_encs": "[]",
            },
        )

    def channel_join(self, channel_id: int) -> dict[str, object] | str:
        """
        Join a channel (must be public or the user must be invited).

        Parameters
        ----------
        channel_id : int
            Numeric channel ID to join.

        Returns
        -------
        dict[str, object] or str
            The join result for the channel.

        Examples
        --------
            >>> chat.channel_join(11)
        """
        api_name = "SYNO.Chat.Channel.Named"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": 1, "method": "join", "channel_id": channel_id},
        )

    def channel_leave(self, channel_id: int) -> dict[str, object] | str:
        """
        Leave a channel.

        .. warning::
           If you are the **only member**, the channel becomes orphaned
           (no one can rejoin or close it via API). Only leave channels
           that have other members.

        Parameters
        ----------
        channel_id : int
            Numeric channel ID to leave.

        Returns
        -------
        dict[str, object] or str
            The leave result for the channel.

        Examples
        --------
            >>> chat.channel_leave(11)
        """
        api_name = "SYNO.Chat.Channel.Named"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": 1, "method": "disjoin", "channel_id": channel_id},
        )

    def channel_view(
        self, channel_id: int, last_view_at: int | None = None
    ) -> dict[str, object] | str:
        """
        Mark a channel as read up to a given timestamp.

        Parameters
        ----------
        channel_id : int
            Channel ID.
        last_view_at : int, optional
            Unix timestamp in **milliseconds** marking the last read
            point. Defaults to current time.

        Returns
        -------
        dict[str, object] or str
            The view result for the channel.

        Examples
        --------
            >>> import time
            >>> chat.channel_view(72, int(time.time() * 1000))
        """
        import time as _time
        api_name = "SYNO.Chat.Channel"
        info = self.gen_list[api_name]
        ts = last_view_at if last_view_at is not None else int(
            _time.time() * 1000)
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "view",
                "channel_id": str(channel_id),
                "last_view_at": str(ts),
            },
        )

    def channel_preference_get(
            self, channel_id: int) -> dict[str, object] | str:
        """
        Get channel preferences (notifications, etc.).

        Parameters
        ----------
        channel_id : int
            Channel ID.

        Returns
        -------
        dict[str, object] or str
            The channel notification preferences.
        """
        api_name = "SYNO.Chat.Channel.Preference"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "get", "channel_id": channel_id},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # User Management (SYNO.Chat.User - maxVersion 3)
    # ═══════════════════════════════════════════════════════════════════════

    def user_list(self) -> dict[str, object] | str:
        """
        List all chat users.

        Returns
        -------
        dict[str, object] or str
            The Chat users under ``data['users']``.
        """
        api_name = "SYNO.Chat.User"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    def user_get(self, user_id: str) -> dict[str, object] | str:
        """
        Get user details.

        Parameters
        ----------
        user_id : str
            User ID.

        Returns
        -------
        dict[str, object] or str
            The details of the Chat user.
        """
        api_name = "SYNO.Chat.User"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "get", "user_id": user_id},
        )

    def user_status_get(self, user_id: str) -> dict[str, object] | str:
        """
        Get user online status.

        Parameters
        ----------
        user_id : str
            User ID.

        Returns
        -------
        dict[str, object] or str
            The online status of the Chat user.
        """
        api_name = "SYNO.Chat.User.Status"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "get", "user_id": user_id},
        )

    def user_avatar_get(self, user_id: str) -> dict[str, object] | str:
        """
        Get user avatar.

        Parameters
        ----------
        user_id : str
            User ID.

        Returns
        -------
        dict[str, object] or str
            The avatar of the Chat user.
        """
        api_name = "SYNO.Chat.User.Avatar"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "get", "user_id": user_id},
        )

    def user_preference_get(self) -> dict[str, object] | str:
        """
        Get current user's Chat preferences.

        Returns
        -------
        dict[str, object] or str
            The Chat preferences of the current user under
            ``data['preferences']``.
        """
        api_name = "SYNO.Chat.User.Preference"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhooks - Incoming (SYNO.Chat.Webhook.Incoming - maxVersion 1)
    # ═══════════════════════════════════════════════════════════════════════

    def incoming_webhook_list(self) -> dict[str, object] | str:
        """
        List all incoming webhooks.

        Returns
        -------
        dict[str, object] or str
            The incoming webhooks under ``data['webhook_incomings']``.
        """
        api_name = "SYNO.Chat.Webhook.Incoming"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    def incoming_webhook_create(
        self, name: str, channel_id: str, icon_url: str | None = None
    ) -> dict[str, object] | str:
        """
        Create an incoming webhook to post messages into a channel.

        Provides a token and webhook user_id. The webhook URL to POST
        messages to must be constructed as::

            ``https://{host}:{port}/webapi/entry.cgi?api=SYNO.Chat.Webhook.Incoming&version=1&method=incoming&token=***``

        with ``payload={"text": "..."}`` as form-encoded POST body.

        For direct posting without webhooks, prefer :meth:`post_create`.

        Parameters
        ----------
        name : str
            Webhook name.
        channel_id : str
            Target channel ID.
        icon_url : str, optional
            URL for the webhook icon.

        Returns
        -------
        dict[str, object] or str
            Created webhook with token and user_id.
        """
        api_name = "SYNO.Chat.Webhook.Incoming"
        info = self.gen_list[api_name]
        req: dict[str, Any] = {
            "version": info["maxVersion"], "method": "create",
            "name": name, "channel_id": channel_id,
        }
        if icon_url:
            req["icon_url"] = icon_url
        return self.request_data(api_name, info["path"], req)

    def incoming_webhook_delete(
            self, webhook_id: str) -> dict[str, object] | str:
        """
        Delete an incoming webhook.

        Parameters
        ----------
        webhook_id : str
            Webhook ID to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the incoming webhook.
        """
        api_name = "SYNO.Chat.Webhook.Incoming"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "delete", "id": webhook_id},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhooks - Outgoing (SYNO.Chat.Webhook.Outgoing - maxVersion 1)
    # ═══════════════════════════════════════════════════════════════════════

    def outgoing_webhook_list(self) -> dict[str, object] | str:
        """
        List all outgoing webhooks.

        Returns
        -------
        dict[str, object] or str
            The outgoing webhooks under ``data['webhook_outgoings']``.
        """
        api_name = "SYNO.Chat.Webhook.Outgoing"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    def outgoing_webhook_create(
        self, name: str, channel_id: str, url: str, events: list[str] | None = None
    ) -> dict[str, object] | str:
        """
        Create an outgoing webhook (Chat POSTs events to your URL).

        Parameters
        ----------
        name : str
            Webhook name.
        channel_id : str
            Channel ID.
        url : str
            Target URL for events.
        events : list[str], optional
            Event types (default ["message"]).

        Returns
        -------
        dict[str, object] or str
            The created outgoing webhook.
        """
        if events is None:
            events = ["message"]
        api_name = "SYNO.Chat.Webhook.Outgoing"
        info = self.gen_list[api_name]
        req: dict[str, Any] = {
            "version": info["maxVersion"], "method": "create",
            "name": name, "channel_id": channel_id, "url": url,
            "events": json.dumps(events),
        }
        return self.request_data(api_name, info["path"], req)

    def outgoing_webhook_delete(
            self, webhook_id: str) -> dict[str, object] | str:
        """
        Delete an outgoing webhook.

        Parameters
        ----------
        webhook_id : str
            Webhook ID to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the outgoing webhook.
        """
        api_name = "SYNO.Chat.Webhook.Outgoing"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "delete", "id": webhook_id},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhooks - Slash Commands (SYNO.Chat.Webhook.Slash - maxVersion 2)
    # ═══════════════════════════════════════════════════════════════════════

    def slash_command_list(self) -> dict[str, object] | str:
        """
        List all slash commands.

        Returns
        -------
        dict[str, object] or str
            The slash commands under ``data['webhook_slashs']``.
        """
        api_name = "SYNO.Chat.Webhook.Slash"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    def slash_command_create(
        self, name: str, command: str, url: str, channel_id: str | None = None
    ) -> dict[str, object] | str:
        """
        Create a slash command (/deploy, /alert, etc.).

        Parameters
        ----------
        name : str
            Command display name.
        command : str
            Command text (e.g. "deploy").
        url : str
            Webhook URL to POST to.
        channel_id : str, optional
            Channel ID to restrict command to.

        Returns
        -------
        dict[str, object] or str
            The created slash command.
        """
        api_name = "SYNO.Chat.Webhook.Slash"
        info = self.gen_list[api_name]
        req: dict[str, Any] = {
            "version": info["maxVersion"], "method": "create",
            "name": name, "command": command.lstrip("/"), "url": url,
        }
        if channel_id:
            req["channel_id"] = channel_id
        return self.request_data(api_name, info["path"], req)

    def slash_command_delete(self, command_id: str) -> dict[str, object] | str:
        """
        Delete a slash command.

        Parameters
        ----------
        command_id : str
            Command ID to delete.

        Returns
        -------
        dict[str, object] or str
            The delete result for the slash command.
        """
        api_name = "SYNO.Chat.Webhook.Slash"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"],
                "method": "delete", "id": command_id},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhooks - BuiltIn (SYNO.Chat.Webhook.BuiltIn - maxVersion 2)
    # ═══════════════════════════════════════════════════════════════════════

    def builtin_webhook_list(self) -> dict[str, object] | str:
        """
        List built-in webhook integrations (e.g., GitHub, Jira).

        Returns
        -------
        dict[str, object] or str
            The built-in webhook integrations.
        """
        api_name = "SYNO.Chat.Webhook.BuiltIn"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhooks - Broadcast (SYNO.Chat.Webhook.Broadcast - maxVersion 1)
    # ═══════════════════════════════════════════════════════════════════════

    def broadcast_webhook_list(self) -> dict[str, object] | str:
        """
        List broadcast webhooks.

        Returns
        -------
        dict[str, object] or str
            The broadcast webhooks.
        """
        api_name = "SYNO.Chat.Webhook.Broadcast"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Bots (SYNO.Chat.Bot - maxVersion 1)
    # ═══════════════════════════════════════════════════════════════════════

    def bot_set(
        self, user_id: int, nickname: str,
    ) -> dict[str, object] | str:
        """
        Add/update a bot in the chat user list.

        The ``user_id`` comes from a webhook or chatbot integration.
        Call this after creating an incoming webhook or chatbot to
        make the bot visible to users.

        Parameters
        ----------
        user_id : int
            Bot user ID (from webhook/chatbot create response).
        nickname : str
            Display name for the bot in chat.

        Returns
        -------
        dict[str, object] or str
            The save result for the chat bot user.

        Examples
        --------
            >>> wh = chat.incoming_webhook_create("mybot", "1")
            >>> chat.bot_set(wh["data"]["user_id"], "My Bot")
        """
        api_name = "SYNO.Chat.Bot"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": 1, "method": "set",
                "user_id": str(user_id), "nickname": nickname,
            },
        )

    def bot_delete(self, user_id: int) -> dict[str, object] | str:
        """
        Remove a bot from the chat user list.

        Parameters
        ----------
        user_id : int
            Bot user ID to remove.

        Returns
        -------
        dict[str, object] or str
            The delete result for the chat bot user.

        Examples
        --------
            >>> chat.bot_delete(40)
        """
        api_name = "SYNO.Chat.Bot"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": 1, "method": "delete", "user_id": str(user_id)},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # External Integrations (SYNO.Chat.External - maxVersion 3)
    # ═══════════════════════════════════════════════════════════════════════

    def external_list(self) -> dict[str, object] | str:
        """
        List all external integrations (combined view).

        Returns
        -------
        dict[str, object] or str
            The external integrations.
        """
        api_name = "SYNO.Chat.External"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Posts / Messages (SYNO.Chat.Post - maxVersion 8)
    # ═══════════════════════════════════════════════════════════════════════

    def post_list(
        self, channel_id: int, limit: int = 50, offset: int = 0
    ) -> dict[str, object] | str:
        """
        List posts in a channel.

        Parameters
        ----------
        channel_id : int
            Channel ID.
        limit : int
            Max posts per page (default 50).
        offset : int
            Pagination offset (default 0).

        Returns
        -------
        dict[str, object] or str
            The messages of the channel.
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "list",
                "channel_id": channel_id, "limit": str(limit),
                "offset": str(offset),
            },
        )

    def post_search(
        self,
        channel_ids: list[int],
        keyword: str | None = None,
        post_type: list[str] | None = None,
        has: list[str] | None = None,
        creator_ids: list[int] | None = None,
        after: int | None = None,
        before: int | None = None,
        sort_by: str = "create_at",
        sort_by_array: list[str] | None = None,
        thread_id: int | None = None,
        offset: int = 0,
        limit: int = 50,
    ) -> dict[str, object] | str:
        """
        Search posts across one or more channels.

        Powerful search with filters for post type, attachments (pin/url/star),
        author, time range, and sorting.

        Parameters
        ----------
        channel_ids : list[int]
            Channel IDs to search in (e.g. ``[72]`` or ``[72, 73]``).
        keyword : str, optional
            Free-text search in message body.
        post_type : list[str], optional
            Filter by post type: ``["file"]``, ``["normal"]``, or both
            ``["file", "normal"]``.
        has : list[str], optional
            Filter by attachment type. Valid values:
            ``"pin"`` (pinned), ``"url"`` (contains link), ``"star"``
            (starred). Note: ``"file"``/``"mention"`` are silently ignored
            by the API.
        creator_ids : list[int], optional
            Filter by message author user IDs.
        after : int, optional
            Only posts created after this Unix timestamp (ms).
        before : int, optional
            Only posts created before this Unix timestamp (ms).
        sort_by : str
            Sort field: ``"create_at"``, ``"update_at"``,
            ``"last_pin_at"``, or ``"last_comment_at"``.
            Default: ``"create_at"``.
        sort_by_array : list[str], optional
            Multi-field sort (e.g. ``["is_sticky", "last_pin_at"]``).
            Overrides ``sort_by`` when provided.
        thread_id : int, optional
            Filter by thread ID. ``0`` = root posts only (no replies).
        offset : int
            Pagination offset. Default: 0.
        limit : int
            Max results per page. Default: 50.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"search_results": [...], "total": N, "offset": 0, "limit": 50}, "success": True}``.

        Examples
        --------
        >>> # Find all pinned posts
        >>> chat.post_search([72], has=["pin"], sort_by="last_pin_at")

        >>> # Find all file attachments
        >>> chat.post_search([72], post_type=["file"])

        >>> # Find messages with URLs
        >>> chat.post_search([72], has=["url"])

        >>> # Full-text search
        >>> chat.post_search([72], keyword="backup", creator_ids=[3])

        >>> # Search with time range
        >>> from datetime import datetime, timezone
        >>> after = int(datetime(2026,5,1, tzinfo=timezone.utc).timestamp() * 1000)
        >>> chat.post_search([72, 75], after=after, limit=100)
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        params: dict[str, Any] = {
            "version": info["maxVersion"],
            "method": "search",
            "in": json.dumps(channel_ids),
            "offset": str(offset),
            "limit": str(limit),
        }
        if keyword:
            params["keyword"] = keyword
        if post_type:
            params["post_type"] = json.dumps(post_type)
        if has:
            params["has"] = json.dumps(has)
        if creator_ids:
            params["creator_ids"] = json.dumps(creator_ids)
        if after is not None:
            params["after"] = str(after)
        if before is not None:
            params["before"] = str(before)
        if sort_by_array:
            params["sort_by_array"] = json.dumps(sort_by_array)
        elif sort_by:
            params["sort_by"] = sort_by
        if thread_id is not None:
            params["thread_id"] = str(thread_id)
        return self.request_data(api_name, info["path"], params)

    def post_create(
        self, channel_id: int, message: str, file_id: str | None = None
    ) -> dict[str, object] | str:
        """
        Post a message to a channel (direct API, no webhook needed).

        Parameters
        ----------
        channel_id : str
            Target channel ID.
        message : str
            Message text. Supports newlines.
        file_id : str, optional
            File ID from :meth:`post_file_upload`.

        Returns
        -------
        dict[str, object] or str
            Created post with 'post_id' key.

        Notes
        -----
        The authenticated user must be a member of the channel.
        This is the simplest way to send messages programmatically.

        **Sending DMs:** Direct messages are posts to anonymous/private
        channels with exactly 2 members. Use :meth:`channel_list` to
        find the DM channel ID, then call :meth:`post_create` on it.
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        req: dict[str, Any] = {
            "version": info["maxVersion"], "method": "create",
            "channel_id": channel_id, "message": message,
        }
        if file_id:
            req["file_id"] = file_id
        return self.request_data(api_name, info["path"], req)

    def post_attachment_list(
        self, channel_id: int, limit: int = 50
    ) -> dict[str, object] | str:
        """
        List post attachments.

        Parameters
        ----------
        channel_id : int
            Channel ID.
        limit : int
            Max results (default 50).

        Returns
        -------
        dict[str, object] or str
            The attachments of the post.
        """
        api_name = "SYNO.Chat.Post.Attachment"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "list",
                "channel_id": channel_id, "limit": str(limit),
            },
        )

    def post_file_upload(self, channel_id: int,
                         file_path: str) -> dict[str, object] | str:
        """
        Upload a file to a chat channel.

        Sends a ``multipart/form-data`` POST to ``SYNO.Chat.Post``
        (``method=create``, ``version=5``).

        Parameters
        ----------
        channel_id : str
            Target channel ID.
        file_path : str
            Local path to the file to upload.

        Returns
        -------
        dict[str, object] or str
            Success response with ``file_props`` including file name and size.

        Examples
        --------
            >>> chat.post_file_upload("72", "/tmp/report.pdf")
        """
        import os
        import requests as _requests

        api_name = "SYNO.Chat.Post"
        url = f"{self.session.base_url}entry.cgi"
        file_name = os.path.basename(file_path)

        params: dict[str, Any] = {
            "api": api_name,
            "method": "create",
            "version": "5",
            "channel_id": str(channel_id),
        }
        headers: dict[str, str] = {
            "X-SYNO-TOKEN": self.session.syno_token,
        }
        data: dict[str, str] = {
            "type": "file",
            "message": "",
            "conn_id": "",
        }
        try:
            with open(file_path, "rb") as fh:
                files = {"file": (file_name, fh, "application/octet-stream")}
                resp = _requests.post(
                    url,
                    params=params,
                    data=data,
                    files=files,
                    headers=headers,
                    cookies={"id": self.session.sid or ""},
                    verify=self.session._verify,
                    timeout=60,
                )
            resp.raise_for_status()
            result = resp.json()
            if result.get("success"):
                return result
            return {"success": False, "error": result.get("error", resp.text)}
        except _requests.exceptions.RequestException as e:
            return {"success": False, "error": str(e)}

    def post_reaction_add(
        self, post_id: str, sticker_name: str
    ) -> dict[str, object] | str:
        """
        Add a reaction (sticker) to a post.

        Parameters
        ----------
        post_id : str
            Target post ID.
        sticker_name : str
            Sticker name, e.g. ``"grinning"``, ``"heart"``, ``"thumbsup"``.
            See Synology Chat sticker picker for available names.

        Returns
        -------
        dict[str, object] or str
            The result of adding the reaction to the post.

        Examples
        --------
            >>> chat.post_reaction_add("115964116996", "grinning")
        """
        api_name = "SYNO.Chat.Post.Reaction"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": 1, "method": "set",
                "post_id": post_id, "sticker_name": sticker_name,
            },
        )

    def post_pin(self, post_id: str) -> dict[str, object] | str:
        """
        Pin a post to the top of the channel.

        Pinned posts are visible via :meth:`post_search` with
        ``has=["pin"]``.

        Parameters
        ----------
        post_id : str
            Target post ID.

        Returns
        -------
        dict[str, object] or str
            The pin result for the post.

        Examples
        --------
            >>> chat.post_pin("309237645323")
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "pin",
             "post_id": post_id},
        )

    def post_unpin(self, post_id: str) -> dict[str, object] | str:
        """
        Unpin a previously pinned post.

        Parameters
        ----------
        post_id : str
            Target post ID.

        Returns
        -------
        dict[str, object] or str
            The unpin result for the post.
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "unpin",
             "post_id": post_id},
        )

    def post_thread_list(
        self,
        channel_id: int,
        offset: int = 0,
        limit: int = 25,
        related_comment_count: int = 3,
    ) -> dict[str, object] | str:
        """
        List threads (posts with replies) in a channel.

        Returns root posts that have replies, along with the reply
        posts themselves.

        Parameters
        ----------
        channel_id : int
            Channel ID to list threads from.
        offset : int
            Pagination offset. Default: 0.
        limit : int
            Max threads per page. Default: 25.
        related_comment_count : int
            Number of reply posts to include per thread. Default: 3.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"search_results": [...], "related_posts": [...], "total": N}, "success": True}``.
            ``search_results`` contains root posts (``thread_id`` == own
            ``post_id``). ``related_posts`` contains replies.

        Examples
        --------
            >>> threads = chat.post_thread_list(72)
            >>> for t in threads["data"]["search_results"]:
            ...     print(f"Thread: {t['message'][:50]} "
            ...           f"({t['comment_count']} replies)")
        """
        api_name = "SYNO.Chat.Post"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "thread_list",
                "channel_id": str(channel_id),
                "offset": str(offset), "limit": str(limit),
                "related_comment_count": str(related_comment_count),
            },
        )

    def post_reminder_list(
        self, channel_id: int
    ) -> dict[str, object] | str:
        """
        List post reminders in a channel.

        Parameters
        ----------
        channel_id : int
            Channel ID.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"posts": [...]}, "success": True}``.
        """
        api_name = "SYNO.Chat.Post.Reminder"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "list",
                "channel_id": str(channel_id),
            },
        )

    def post_reminder_delete(
        self, channel_id: int, post_id: str
    ) -> dict[str, object] | str:
        """
        Delete a post reminder.

        Parameters
        ----------
        channel_id : int
            Channel ID.
        post_id : str
            Post ID whose reminder should be deleted.

        Returns
        -------
        dict[str, object] or str
            The delete result for the post reminder.
        """
        api_name = "SYNO.Chat.Post.Reminder"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "delete",
                "channel_id": str(channel_id), "post_id": post_id,
            },
        )

    def post_reminder_get(
        self, post_id: str
    ) -> dict[str, object] | str:
        """
        Get the reminder set on a post.

        Parameters
        ----------
        post_id : str
            Post ID.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"remind_at": 0}, "success": True}`` -
            ``remind_at`` is 0 if no reminder is set, otherwise a Unix
            timestamp in **milliseconds**.
        """
        api_name = "SYNO.Chat.Post.Reminder"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "get",
                "post_id": post_id,
            },
        )

    def post_reminder_set(
        self, post_id: str, remind_at: int
    ) -> dict[str, object] | str:
        """
        Set or update a reminder on a post.

        Parameters
        ----------
        post_id : str
            Post ID.
        remind_at : int
            Unix timestamp in **milliseconds** when to trigger the
            reminder.

        Returns
        -------
        dict[str, object] or str
            The set result for the post reminder.

        Examples
        --------
            >>> import time
            >>> # Remind in 1 hour
            >>> remind_at = int((time.time() + 3600) * 1000)
            >>> chat.post_reminder_set("309237645323", remind_at)
        """
        api_name = "SYNO.Chat.Post.Reminder"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "set",
                "post_id": post_id, "remind_at": str(remind_at),
            },
        )

    def post_schedule_list(
        self, channel_id: int
    ) -> dict[str, object] | str:
        """
        List scheduled (delayed) posts in a channel.

        Parameters
        ----------
        channel_id : int
            Channel ID.

        Returns
        -------
        dict[str, object] or str
            ``{"data": {"schedule_posts": [{"cronjob_id": N, "message": "...", "send_at": ms_ts}]}, "success": True}``.
        """
        api_name = "SYNO.Chat.Post.Schedule"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "list",
                "channel_id": str(channel_id),
            },
        )

    def post_schedule_create(
        self, channel_id: int, message: str, send_at: int
    ) -> dict[str, object] | str:
        """
        Schedule a post to be sent at a future time.

        Parameters
        ----------
        channel_id : int
            Target channel ID.
        message : str
            Message text.
        send_at : int
            Unix timestamp in **milliseconds** when the message
            should be sent.

        Returns
        -------
        dict[str, object] or str
            Response with ``cronjob_id``.

        Examples
        --------
            >>> import time
            >>> # Schedule 1 hour from now
            >>> send_at = int((time.time() + 3600) * 1000)
            >>> chat.post_schedule_create(72, "Reminder!", send_at)
        """
        api_name = "SYNO.Chat.Post.Schedule"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "create",
                "channel_id": str(channel_id), "message": message,
                "send_at": str(send_at),
            },
        )

    def post_schedule_delete(
        self, cronjob_id: int
    ) -> dict[str, object] | str:
        """
        Delete a scheduled post before it's sent.

        Parameters
        ----------
        cronjob_id : int
            Cron job ID (from :meth:`post_schedule_list`).

        Returns
        -------
        dict[str, object] or str
            The delete result for the scheduled post.
        """
        api_name = "SYNO.Chat.Post.Schedule"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {
                "version": info["maxVersion"], "method": "delete",
                "cronjob_id": str(cronjob_id),
            },
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Chatbot (SYNO.Chat.Chatbot - maxVersion 1)
    # ═══════════════════════════════════════════════════════════════════════

    def chatbot_list(self) -> dict[str, object] | str:
        """
        List chatbots.

        Returns
        -------
        dict[str, object] or str
            The chatbots under ``data['chatbots']``.
        """
        api_name = "SYNO.Chat.Chatbot"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    def chatbot_set(
        self, user_id: int, url: str, purpose: str = "",
        welcome_note: str = "", hide_from_user: bool = True,
    ) -> dict[str, object] | str:
        """
        Create/update a chatbot integration.

        Requires a ``user_id`` from an incoming webhook.
        The chatbot will receive messages and can respond via the URL.

        .. note::
           This API requires admin privileges. Error 117 (permission
           denied) or 105 (missing parameter) may occur if the user
           lacks permission or the ``user_id`` is not a valid chatbot.

        Parameters
        ----------
        user_id : int
            Bot user ID (from incoming webhook create).
        url : str
            Webhook URL the chatbot posts events to.
        purpose : str
            Short description shown in the integration page.
        welcome_note : str
            Welcome message shown when a user opens the bot chat.
        hide_from_user : bool
            If True, bot is hidden from the "Add" list (default True).

        Returns
        -------
        dict[str, object] or str
            The save result for the chatbot integration.

        Examples
        --------
            >>> wh = chat.incoming_webhook_create("mybot", "1")
            >>> chat.chatbot_set(
            ...     wh["data"]["user_id"],
            ...     "https://myserver.com/hook",
            ...     purpose="Sends alerts",
            ...     welcome_note="Hello! I'll keep you posted.",
            ... )
        """
        api_name = "SYNO.Chat.Chatbot"
        info = self.gen_list[api_name]
        req: dict[str, Any] = {
            "version": 1, "method": "set",
            "user_id": str(user_id), "url": url,
            "purpose": purpose, "welcome_note": welcome_note,
            "hide_from_user": str(hide_from_user).lower(),
        }
        return self.request_data(api_name, info["path"], req)

    # ═══════════════════════════════════════════════════════════════════════
    # Stickers (SYNO.Chat.Sticker - maxVersion 2)
    # ═══════════════════════════════════════════════════════════════════════

    def sticker_list(self) -> dict[str, object] | str:
        """
        List available stickers.

        Returns
        -------
        dict[str, object] or str
            The sticker categories and their stickers under
            ``data['categories']``.
        """
        api_name = "SYNO.Chat.Sticker"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "list"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Admin Settings (SYNO.Chat.Admin.Setting - maxVersion 5)
    # ═══════════════════════════════════════════════════════════════════════

    def admin_setting_get(self) -> dict[str, object] | str:
        """
        Get Chat Server admin settings.

        Returns
        -------
        dict[str, object] or str
            The Chat Server administration settings under ``data``.
        """
        api_name = "SYNO.Chat.Admin.Setting"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # App / Misc
    # ═══════════════════════════════════════════════════════════════════════

    def app_info(self) -> dict[str, object] | str:
        """
        Get Chat app information.

        Returns
        -------
        dict[str, object] or str
            The Chat application information.
        """
        api_name = "SYNO.Chat.App"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    def misc_info(self) -> dict[str, object] | str:
        """
        Get miscellaneous Chat info.

        Returns
        -------
        dict[str, object] or str
            The miscellaneous Chat information.
        """
        api_name = "SYNO.Chat.Misc"
        info = self.gen_list[api_name]
        return self.request_data(
            api_name, info["path"],
            {"version": info["maxVersion"], "method": "get"},
        )

    # ═══════════════════════════════════════════════════════════════════════
    # Webhook URL Builder
    # ═══════════════════════════════════════════════════════════════════════

    def build_webhook_url(self, token: str) -> str:
        """
        Build the incoming webhook URL from a UI-created token.

        Use a token from the Chat UI Integration → Incoming Webhook page
        (64 characters).  API-created webhook tokens will NOT work -
        only UI-created ones are valid for ``SYNO.Chat.External``.

        Parameters
        ----------
        token : str
            The 64-char webhook token from Chat UI.

        Returns
        -------
        str
            ``https://{ip}:{port}/webapi/entry.cgi?api=SYNO.Chat.External&version=2&method=incoming&token=***``.
        """
        protocol = "https" if self.session._secure else "http"
        return (
            f"{protocol}://{self.session._ip_address}:{self.session._port}"
            f"/webapi/entry.cgi"
            f"?api=SYNO.Chat.External"
            f"&version=2"
            f"&method=incoming"
            f"&token={token}"
        )

    @staticmethod
    def send_webhook(token: str, text: str,
                     nas_url: str,
                     verify: bool = False) -> dict[str, Any]:
        """
        Send a message via incoming webhook token (UI-created).

        No DSM session required - just the webhook token and NAS URL.

        Parameters
        ----------
        token : str
            64-char webhook token from Chat UI Integration page.
        text : str
            Message text. Supports \\n and \\<url|link\\> syntax.
        nas_url : str
            Base NAS URL, e.g. ``https://your-nas.local:5001``.
        verify : bool
            Verify SSL certificate.

        Returns
        -------
        dict
            ``{"success": True}`` or ``{"success": False, "error": ...}``.
        """
        payload = f"payload={json.dumps({'text': text})}"
        url = (
            f"{nas_url.rstrip('/')}/webapi/entry.cgi"
            f"?api=SYNO.Chat.External"
            f"&method=incoming"
            f"&version=2"
            f"&token={token}"
        )
        try:
            resp = requests.post(
                url,
                data=payload,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=30,
                verify=verify,
            )
            resp.raise_for_status()
            data = resp.json()
            if data.get("success"):
                return {"success": True}
            return {"success": False, "error": data.get("error", resp.text)}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": str(e)}

# ── Token-based external API (no DSM session required) ──────────────────

    def _chat_call(self,
                   api_name: str,
                   method: str,
                   post: bool = False,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Call a Chat namespace, walking the versions down on error 103.

        Parameters
        ----------
        api_name : str
            Namespace, for example ``SYNO.Chat.Post``.
        method : str
            Method name.
        post : bool, optional
            Send the request as POST. Defaults to False.
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The answer of the Chat namespace call after walking the versions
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

    def admin_setting_refresh_permission(self,
                                         **params: object,
                                         ) -> dict[str, object] | str:
        """
        Refresh the permission cache of Chat.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The refresh result for the Chat permission cache.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'refresh_permission',
                               post=True, **params)

    def admin_setting_log_export(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Export the Chat administration log as CSV.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``type``,
            ``keyword``.

        Returns
        -------
        dict[str, object] or str
            The CSV export of the administration log.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'log_export',
                               post=False, **params)

    def admin_setting_log(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the Chat administration log.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``action``,
            ``keyword``, ``limit``, ``offset``, ``sort_by``,
            ``sort_direction``, ``type``.

        Returns
        -------
        dict[str, object] or str
            The administration log entries.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'log',
                               post=False, **params)

    def admin_setting_import_status(self,
                                    **params: object,
                                    ) -> dict[str, object] | str:
        """
        Get the status of the running import.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The status of the running import.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'import_status',
                               post=False, **params)

    def admin_setting_import(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Import the users and the settings from a file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``file``.

        Returns
        -------
        dict[str, object] or str
            The import result for the users and settings.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'import',
                               post=True, **params)

    def admin_setting_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update the Chat administration settings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``account_type``, ``allow_auto_import``, ``allow_drive_upload``,
            ``allow_ds_upload``, ``allow_edit_message``,
            ``allow_edit_message_time_within_min``, ``allow_encryption``,
            ``allow_guest``, ``allow_read_status``, ``disable_safe_browsing``,
            ``file_size_limit``, ``force_ad_fullname``,
            ``guest_manager_user_id``, ``hide_post_url_preview``,
            ``jitsi_base_urls``, ``notification_render_nickname``,
            ``notify_type``.

        Returns
        -------
        dict[str, object] or str
            The save result for the Chat administration settings.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def admin_setting_set_batch_delete(self,
                                       **params: object,
                                       ) -> dict[str, object] | str:
        """
        Set the automatic batch delete schedule.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``batch_delete_schedule_hour``, ``batch_delete_schedule_min``,
            ``delete_before_day_count``, ``enable_batch_delete``.

        Returns
        -------
        dict[str, object] or str
            The save result for the automatic batch delete schedule.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'set_batch_delete',
                               post=True, **params)

    def admin_setting_background_job_status(self,
                                            **params: object,
                                            ) -> dict[str, object] | str:
        """
        Get the status of an admin setting background job.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``background_job_type``.

        Returns
        -------
        dict[str, object] or str
            The status of the background job.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'background_job_status',
                               post=False, **params)

    def admin_setting_remove_batch_delete(self,
                                          **params: object,
                                          ) -> dict[str, object] | str:
        """
        Remove the batch delete setting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the batch delete setting.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'remove_batch_delete',
                               post=True, **params)

    def admin_setting_set_batch_delete_by_admin_setting(self,
                                                        **params: object,
                                                        ) -> dict[str, object] | str:
        """
        Set the automatic batch delete from the admin setting page.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the automatic batch delete from the admin
            setting page.
        """
        api_name = 'SYNO.Chat.Admin.Setting'
        return self._chat_call(api_name, 'set_batch_delete_by_admin_setting',
                               post=True, **params)

    def app_list(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        List the Chat integration apps.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Chat integration apps.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'list',
                               post=False, **params)

    def app_list_bot(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the bots of a Chat integration app.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The bots of the Chat integration app.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'list_bot',
                               post=False, **params)

    def app_delete(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Delete a Chat integration app.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the Chat integration app.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def app_icon(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the icon of a Chat integration app.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``app_id``,
            ``type``.

        Returns
        -------
        dict[str, object] or str
            The icon of the Chat integration app.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'icon',
                               post=False, **params)

    def app_create(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Create a Chat integration app.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``name``.

        Returns
        -------
        dict[str, object] or str
            The create result for the Chat integration app.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def app_set(self,
                **params: object,
                ) -> dict[str, object] | str:
        """
        Update a Chat integration app.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the Chat integration app.
        """
        api_name = 'SYNO.Chat.App'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def archive_delete(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Delete an archived channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``archive_id``.

        Returns
        -------
        dict[str, object] or str
            The delete result for the archived channel.
        """
        api_name = 'SYNO.Chat.Archive'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def archive_list(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        List the archived channels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``type``.

        Returns
        -------
        dict[str, object] or str
            The archived channels.
        """
        api_name = 'SYNO.Chat.Archive'
        return self._chat_call(api_name, 'list',
                               post=False, **params)

    def archive_list_name(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        List the names of the archived channels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``type``,
            ``archives``.

        Returns
        -------
        dict[str, object] or str
            The names of the archived channels.

        Examples
        --------
        ```json
        {
            "data": {
                "channel_names": [
                    "bhe",
                    "test1",
                    "test2",
                    "testtest"
                ]
            },
            "success": true
        }
        ```
        """
        api_name = 'SYNO.Chat.Archive'
        return self._chat_call(api_name, 'list_name',
                               post=False, **params)

    def bot_disable(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Disable a bot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The disable result for the bot.
        """
        api_name = 'SYNO.Chat.Bot'
        return self._chat_call(api_name, 'disable',
                               post=True, **params)

    def bot_enable(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Enable a bot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The enable result for the bot.
        """
        api_name = 'SYNO.Chat.Bot'
        return self._chat_call(api_name, 'enable',
                               post=True, **params)

    def bot_regen_token(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Regenerate the token of a bot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The regenerated token of the bot.
        """
        api_name = 'SYNO.Chat.Bot'
        return self._chat_call(api_name, 'regen_token',
                               post=True, **params)

    def channel_rescue(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Recover an encrypted channel with the channel key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``,
            ``channel_id``, ``channel_key_enc``.

        Returns
        -------
        dict[str, object] or str
            The rescue result for the encrypted channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'rescue',
                               post=True, **params)

    def channel_hide(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Hide a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The hide result for the channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'hide',
                               post=True, **params)

    def channel_unstar(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Unstar a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unstar result for the channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'unstar',
                               post=True, **params)

    def channel_star(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Star a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The star result for the channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'star',
                               post=True, **params)

    def channel_enter(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Enter a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``conn_id``.

        Returns
        -------
        dict[str, object] or str
            The enter result for the channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'enter',
                               post=True, **params)

    def channel_hide_global(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Hide a channel from all the devices.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``show``.

        Returns
        -------
        dict[str, object] or str
            The hide result for the channel across all devices.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'hide_global',
                               post=True, **params)

    def channel_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The channel.
        """
        api_name = 'SYNO.Chat.Channel'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def channel_anonymous_initiate(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Create an anonymous channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created anonymous channel.
        """
        api_name = 'SYNO.Chat.Channel.Anonymous'
        return self._chat_call(api_name, 'initiate',
                               post=True, **params)

    def channel_anonymous_promote(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Promote an anonymous channel to a named channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``name``, ``purpose``, ``members``, ``message_stay``.

        Returns
        -------
        dict[str, object] or str
            The promotion result for the anonymous channel.
        """
        api_name = 'SYNO.Chat.Channel.Anonymous'
        return self._chat_call(api_name, 'promote',
                               post=True, **params)

    def channel_chatbot_list_blocked(self,
                                     **params: object,
                                     ) -> dict[str, object] | str:
        """
        List the blocked chatbots.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The blocked chatbots of the channel.
        """
        api_name = 'SYNO.Chat.Channel.Chatbot'
        return self._chat_call(api_name, 'list_blocked',
                               post=False, **params)

    def channel_chatbot_block(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Block the chatbot of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The block result for the channel chatbot.
        """
        api_name = 'SYNO.Chat.Channel.Chatbot'
        return self._chat_call(api_name, 'block',
                               post=True, **params)

    def channel_chatbot_initiate(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Start a conversation with a chatbot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The conversation started with the chatbot.
        """
        api_name = 'SYNO.Chat.Channel.Chatbot'
        return self._chat_call(api_name, 'initiate',
                               post=True, **params)

    def channel_guest_resend_email(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Resend the invitation email to a guest user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``guest_id``.

        Returns
        -------
        dict[str, object] or str
            The resend result for the guest invitation email.
        """
        api_name = 'SYNO.Chat.Channel.GuestUser'
        return self._chat_call(api_name, 'resend_email',
                               post=True, **params)

    def channel_guest_kick(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Remove a guest user from a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``guest_id``.

        Returns
        -------
        dict[str, object] or str
            The remove result for the guest user.
        """
        api_name = 'SYNO.Chat.Channel.GuestUser'
        return self._chat_call(api_name, 'kick',
                               post=True, **params)

    def channel_guest_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update a guest user of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``guest_id``, ``expire_at``.

        Returns
        -------
        dict[str, object] or str
            The update result for the guest user.
        """
        api_name = 'SYNO.Chat.Channel.GuestUser'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def channel_guest_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the guest users of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The guest users of the channel.
        """
        api_name = 'SYNO.Chat.Channel.GuestUser'
        return self._chat_call(api_name, 'list',
                               post=False, **params)

    def channel_guest_register(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Register a guest user in a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``email``, ``language``, ``expire_at``.

        Returns
        -------
        dict[str, object] or str
            The registration result for the guest user.
        """
        api_name = 'SYNO.Chat.Channel.GuestUser'
        return self._chat_call(api_name, 'register',
                               post=True, **params)

    def channel_hashtag_list(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        List the hashtags of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The hashtags of the channel.
        """
        api_name = 'SYNO.Chat.Channel.Hashtag'
        return self._chat_call(api_name, 'list',
                               post=False, **params)

    def channel_hidden_initiate(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Create a hidden channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created hidden channel.
        """
        api_name = 'SYNO.Chat.Channel.Hidden'
        return self._chat_call(api_name, 'initiate',
                               post=True, **params)

    def channel_member_get(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the members of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The members of the channel.
        """
        api_name = 'SYNO.Chat.Channel.Member'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def channel_named_kick(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Remove a user from a named channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the user in the named channel.
        """
        api_name = 'SYNO.Chat.Channel.Named'
        return self._chat_call(api_name, 'kick',
                               post=True, **params)

    def channel_named_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update a named channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``name``.

        Returns
        -------
        dict[str, object] or str
            The update result for the named channel.
        """
        api_name = 'SYNO.Chat.Channel.Named'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def channel_named_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create a named channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``encrypted``,
            ``name``, ``purpose``, ``type``.

        Returns
        -------
        dict[str, object] or str
            The created named channel.
        """
        api_name = 'SYNO.Chat.Channel.Named'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def channel_preference_set(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Set the notification preferences of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``notification_desktop``, ``notification_mobile``.

        Returns
        -------
        dict[str, object] or str
            The save result for the channel notification preferences.
        """
        api_name = 'SYNO.Chat.Channel.Preference'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def chatbot_create(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Create a chatbot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created chatbot.
        """
        api_name = 'SYNO.Chat.Chatbot'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def chatbot_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get a chatbot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The chatbot.
        """
        api_name = 'SYNO.Chat.Chatbot'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def external_chatbot(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Post a message through a chatbot.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``token``.

        Returns
        -------
        dict[str, object] or str
            The send result through the chatbot.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'chatbot',
                               post=False, **params)

    def external_broadcast(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Post a message through a broadcast webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The send result through the broadcast webhook.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'broadcast',
                               post=False, **params)

    def external_incoming(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Post a message through an incoming webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``token``.

        Returns
        -------
        dict[str, object] or str
            The send result through the incoming webhook.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'incoming',
                               post=False, **params)

    def external_post_file_get(self,
                               **params: object,
                               ) -> dict[str, object] | str:
        """
        Get the file of a post through an external webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The file of the post retrieved through the external webhook.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'post_file_get',
                               post=False, **params)

    def external_post_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the posts of a channel through an external webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The posts of the channel.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'post_list',
                               post=False, **params)

    def external_channel_list(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        List the channels visible to an external webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The channels visible to the webhook.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'channel_list',
                               post=False, **params)

    def external_user_list(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        List the users of the workspace.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The users of the workspace.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'user_list',
                               post=False, **params)

    def external_jitsi(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Start a Jitsi meeting.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The start result for the Jitsi meeting.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'jitsi',
                               post=True, **params)

    def external_jitsi_list(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        List the Jitsi meetings.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Jitsi meetings.
        """
        api_name = 'SYNO.Chat.External'
        return self._chat_call(api_name, 'jitsi_list',
                               post=False, **params)

    def misc_acl(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the permissions of the current Chat user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The permissions of the current Chat user.
        """
        api_name = 'SYNO.Chat.Misc'
        return self._chat_call(api_name, 'acl',
                               post=False, **params)

    def misc_ntp(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Get the NTP settings of Chat.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The NTP settings of Chat.
        """
        api_name = 'SYNO.Chat.Misc'
        return self._chat_call(api_name, 'ntp',
                               post=False, **params)

    def post_list_editable(self,
                           **params: object,
                           ) -> dict[str, object] | str:
        """
        Get the last editable post of a channel.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``.

        Returns
        -------
        dict[str, object] or str
            The last editable post of the channel.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'list_editable',
                               post=False, **params)

    def post_unstar(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Unstar a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The unstar result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'unstar',
                               post=True, **params)

    def post_star(self,
                  **params: object,
                  ) -> dict[str, object] | str:
        """
        Star a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The star result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'star',
                               post=True, **params)

    def post_delete(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Delete a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def post_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Update a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``message``, ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The update result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def post_unstick(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Unpin a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The unpin result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'unstick',
                               post=True, **params)

    def post_stick(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Pin a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The pin result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'stick',
                               post=True, **params)

    def post_hide_og(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Hide the link preview of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``,
            ``idx``.

        Returns
        -------
        dict[str, object] or str
            The hide result for the link preview of the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'hide_og',
                               post=True, **params)

    def post_forward(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Forward a post to one or more channels.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The forward result for the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'forward',
                               post=True, **params)

    def post_delete_list(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        List the deleted posts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The deleted posts.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'delete_list',
                               post=True, **params)

    def post_batch_delete(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Delete several posts.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the posts are deleted.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'batch_delete',
                               post=True, **params)

    def post_admin_search(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Search the posts as administrator.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``keyword``,
            ``limit``, ``offset``.

        Returns
        -------
        dict[str, object] or str
            The search results.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'admin_search',
                               post=False, **params)

    def post_get_read_status(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the read status of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The read status of the post.
        """
        api_name = 'SYNO.Chat.Post'
        return self._chat_call(api_name, 'get_read_status',
                               post=False, **params)

    def post_attachment_trigger(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Trigger the attachments of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``,
            ``payload``.

        Returns
        -------
        dict[str, object] or str
            The trigger result for the post attachments.
        """
        api_name = 'SYNO.Chat.Post.Attachment'
        return self._chat_call(api_name, 'trigger',
                               post=True, **params)

    def post_file_og(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Get the link preview image of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``,
            ``url``.

        Returns
        -------
        dict[str, object] or str
            The link preview image of the post file.
        """
        api_name = 'SYNO.Chat.Post.File'
        return self._chat_call(api_name, 'og',
                               post=False, **params)

    def post_file_doc_convert(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Convert a post file for the Document Viewer.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The converted document of the post file.
        """
        api_name = 'SYNO.Chat.Post.File'
        return self._chat_call(api_name, 'doc_convert',
                               post=True, **params)

    def post_file_thumbnail(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Get the thumbnail of a post file.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``,
            ``type``.

        Returns
        -------
        dict[str, object] or str
            The thumbnail of the post file.
        """
        api_name = 'SYNO.Chat.Post.File'
        return self._chat_call(api_name, 'thumbnail',
                               post=False, **params)

    def post_file_video_link(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get the link to play a post video in Video Station.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The link to play the post video in Video Station.
        """
        api_name = 'SYNO.Chat.Post.File'
        return self._chat_call(api_name, 'video_link',
                               post=False, **params)

    def post_hashtag_delete(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Remove a hashtag from a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the hashtag on the post.
        """
        api_name = 'SYNO.Chat.Post.Hashtag'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def post_hashtag_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Add a hashtag to a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``hashtag``,
            ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The add result for the hashtag on the post.
        """
        api_name = 'SYNO.Chat.Post.Hashtag'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def post_reaction_delete(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Remove a reaction from a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The remove result for the reaction on the post.
        """
        api_name = 'SYNO.Chat.Post.Reaction'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def post_schedule_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update a scheduled post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``cronjob_id``,
            ``message``, ``send_at``.

        Returns
        -------
        dict[str, object] or str
            The update result for the scheduled post.
        """
        api_name = 'SYNO.Chat.Post.Schedule'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def post_snippet_set(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Set the snippet of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The save result for the post snippet.
        """
        api_name = 'SYNO.Chat.Post.Snippet'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def post_snippet_get(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Get the snippet of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The snippet of the post.
        """
        api_name = 'SYNO.Chat.Post.Snippet'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def post_subscribe_view(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Mark a post thread as viewed.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``thread_id``.

        Returns
        -------
        dict[str, object] or str
            The mark-as-viewed result for the post thread.
        """
        api_name = 'SYNO.Chat.Post.Subscribe'
        return self._chat_call(api_name, 'view',
                               post=False, **params)

    def post_subscribe_delete(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Unsubscribe from a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The unsubscribe result for the post.
        """
        api_name = 'SYNO.Chat.Post.Subscribe'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def post_subscribe_create(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Subscribe to a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``.

        Returns
        -------
        dict[str, object] or str
            The subscribe result for the post.
        """
        api_name = 'SYNO.Chat.Post.Subscribe'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def post_vote_get_choices(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get the choices of a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The choices of the vote post.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'get_choices',
                               post=False, **params)

    def post_vote_delete(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Delete a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The delete result for the vote post.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'delete',
                               post=True, **params)

    def post_vote_close(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Close the vote of a post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The close result for the vote post.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'close',
                               post=True, **params)

    def post_vote_create_option(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Add an option to a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``post_id``,
            ``text``, ``conn_id``.

        Returns
        -------
        dict[str, object] or str
            The create result for the vote option.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'create_option',
                               post=True, **params)

    def post_vote_vote(self,
                       **params: object,
                       ) -> dict[str, object] | str:
        """
        Vote on a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The vote result for the post vote.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'vote',
                               post=True, **params)

    def post_vote_set(self,
                      **params: object,
                      ) -> dict[str, object] | str:
        """
        Update a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The update result for the vote post.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def post_vote_create(self,
                         **params: object,
                         ) -> dict[str, object] | str:
        """
        Create a vote post.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``channel_id``,
            ``choices``, ``message``, ``options``.

        Returns
        -------
        dict[str, object] or str
            The created vote post.
        """
        api_name = 'SYNO.Chat.Post.Vote'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def sticker_get(self,
                    **params: object,
                    ) -> dict[str, object] | str:
        """
        Get a sticker.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``sticker_name``.

        Returns
        -------
        dict[str, object] or str
            The sticker.
        """
        api_name = 'SYNO.Chat.Sticker'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def user_notify_encrypt(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Notify the users to update their encryption key.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_ids``.

        Returns
        -------
        dict[str, object] or str
            The notification result for the encryption key update.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'notify_encrypt',
                               post=False, **params)

    def user_change_password(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Change the password of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``conn_id``,
            ``private_key_enc``.

        Returns
        -------
        dict[str, object] or str
            The password change result for the user.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'change_password',
                               post=True, **params)

    def user_update_key(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Upload the encryption keys of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``archive_ids``,
            ``archive_key_encs``, ``channel_ids``, ``channel_key_encs``,
            ``conn_id``, ``private_key_enc``, ``public_key``.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the encryption keys are uploaded.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'update_key',
                               post=True, **params)

    def user_notification_badge(self,
                                **params: object,
                                ) -> dict[str, object] | str:
        """
        Get the notification badge of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The notification badge of the user.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'notification_badge',
                               post=False, **params)

    def user_login(self,
                   **params: object,
                   ) -> dict[str, object] | str:
        """
        Log in the Chat user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The login state under ``data`` (``user``, ``current_time``,
            ``first_time``, ``db_uuid``).
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'login',
                               post=False, **params)

    def user_polling(self,
                     **params: object,
                     ) -> dict[str, object] | str:
        """
        Poll the Chat events of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The Chat events of the user.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'polling',
                               post=False, **params)

    def user_set(self,
                 **params: object,
                 ) -> dict[str, object] | str:
        """
        Update the profile of the current Chat user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``description``,
            ``email``, ``is_always_offline``, ``nickname``, ``timezone``.

        Returns
        -------
        dict[str, object] or str
            The updated profile under ``data`` (``user_id``, ``username``,
            ``nickname``, ``status``, ``user_props``).
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def user_privilege_user_count(self,
                                  **params: object,
                                  ) -> dict[str, object] | str:
        """
        Count the users by account type.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``account_type``.

        Returns
        -------
        dict[str, object] or str
            The count of users by account type.
        """
        api_name = 'SYNO.Chat.User'
        return self._chat_call(api_name, 'privilege_user_count',
                               post=False, **params)

    def user_preference_set(self,
                            **params: object,
                            ) -> dict[str, object] | str:
        """
        Set the Chat preferences of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys:
            ``calendar_enable``, ``notification_browser_active``,
            ``notification_mute``, ``notification_showmessage``,
            ``prefer_user_name_format``, ``sidebar_pinning_unread``,
            ``theme_background``, ``theme_style``.

        Returns
        -------
        dict[str, object] or str
            ``success`` true when the Chat preferences are saved.
        """
        api_name = 'SYNO.Chat.User.Preference'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def user_status_clear(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Clear the status of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The clear result for the user status.
        """
        api_name = 'SYNO.Chat.User.Status'
        return self._chat_call(api_name, 'clear',
                               post=True, **params)

    def user_status_set(self,
                        **params: object,
                        ) -> dict[str, object] | str:
        """
        Set the status of the user.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The set result for the user status.
        """
        api_name = 'SYNO.Chat.User.Status'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def webhook_broadcast_get(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Get a broadcast webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The broadcast webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Broadcast'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def webhook_broadcast_create(self,
                                 **params: object,
                                 ) -> dict[str, object] | str:
        """
        Create a broadcast webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created broadcast webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Broadcast'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def webhook_builtin_conference(self,
                                   **params: object,
                                   ) -> dict[str, object] | str:
        """
        Start a conference from a built-in webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The conference start result from the built-in webhook.
        """
        api_name = 'SYNO.Chat.Webhook.BuiltIn'
        return self._chat_call(api_name, 'conference',
                               post=True, **params)

    def incoming_webhook_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get an incoming webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The incoming webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Incoming'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def incoming_webhook_set(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Update an incoming webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The update result for the incoming webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Incoming'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def outgoing_webhook_set(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Update an outgoing webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The update result for the outgoing webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Outgoing'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def outgoing_webhook_get(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Get an outgoing webhook.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The outgoing webhook.
        """
        api_name = 'SYNO.Chat.Webhook.Outgoing'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def webhook_slash_get(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Get a slash command.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``.

        Returns
        -------
        dict[str, object] or str
            The slash command.
        """
        api_name = 'SYNO.Chat.Webhook.Slash'
        return self._chat_call(api_name, 'get',
                               post=False, **params)

    def webhook_slash_set(self,
                          **params: object,
                          ) -> dict[str, object] | str:
        """
        Update a slash command.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged. Known keys: ``user_id``,
            ``url``, ``cmd``, ``description``, ``usage``.

        Returns
        -------
        dict[str, object] or str
            The update result for the slash command.
        """
        api_name = 'SYNO.Chat.Webhook.Slash'
        return self._chat_call(api_name, 'set',
                               post=True, **params)

    def webhook_slash_create(self,
                             **params: object,
                             ) -> dict[str, object] | str:
        """
        Create a slash command.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The created slash command.
        """
        api_name = 'SYNO.Chat.Webhook.Slash'
        return self._chat_call(api_name, 'create',
                               post=True, **params)

    def webhook_slash_execute(self,
                              **params: object,
                              ) -> dict[str, object] | str:
        """
        Execute a slash command.

        Parameters
        ----------
        **params : object
            Parameters forwarded to DSM unchanged.

        Returns
        -------
        dict[str, object] or str
            The execution result for the slash command.
        """
        api_name = 'SYNO.Chat.Webhook.Slash'
        return self._chat_call(api_name, 'execute',
                               post=True, **params)


class ChatBot:
    """
    Synology Chat bot/webhook API - no DSM session required.

    Works with tokens created in the Chat UI Integration page.
    Supports two token types:

    * **Incoming Webhook token** - send messages to a channel via
      :meth:`send_incoming`.
    * **Bot token** - list channels/users/messages, send DMs via
      :meth:`send_message`.

    Parameters
    ----------
    nas_url : str
        Base URL of the NAS, e.g. ``https://your-nas.local:5001``.
    token : str
        64-character token from Chat UI Integration page.
    cert_verify : bool
        Verify SSL certificate (default False).
    """

    def __init__(
        self, nas_url: str, token: str, cert_verify: bool = False
    ) -> None:
        """
        Initialise a ChatBot client with a UI-created token.

        Parameters
        ----------
        nas_url : str
            Base URL of the NAS, e.g. ``https://your-nas.local:5001``.
        token : str
            64-character token from Chat UI Integration page.
        cert_verify : bool
            Verify SSL certificate (default False).
        """
        self._base = nas_url.rstrip("/")
        self._token = token
        self._verify = cert_verify
        self._api_url = f"{self._base}/webapi/entry.cgi"

    def _get(self, method: str, **params: Any) -> dict[str, Any]:
        """
        GET request to SYNO.Chat.External.

        Parameters
        ----------
        method : str
            API method name.
        **params : Any
            Additional query parameters.

        Returns
        -------
        dict[str, Any]
            The request result with ``success`` and either ``data`` or
            ``error``.
        """
        url_params = {
            "api": "SYNO.Chat.External",
            "method": method,
            "version": "2",
            "token": self._token,
        }
        url_params.update(params)
        try:
            resp = requests.get(
                self._api_url, params=url_params,
                timeout=30, verify=self._verify,
            )
            resp.raise_for_status()
            data = resp.json()
            if data.get("success", False):
                return {"success": True, "data": data}
            return {"success": False, "error": data.get("error", {})}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": str(e)}
        except json.JSONDecodeError:
            return {"success": False, "error": resp.text}

    def _post(self, method: str, payload: dict[str, Any],
              extra_params: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        POST request to SYNO.Chat.External (form-encoded payload).

        Parameters
        ----------
        method : str
            API method name.
        payload : dict[str, Any]
            JSON-serializable payload.
        extra_params : dict[str, Any], optional
            Additional query parameters.

        Returns
        -------
        dict[str, Any]
            The request result with ``success`` and either ``data`` or
            ``error``.
        """
        url_params: dict[str, Any] = {
            "api": "SYNO.Chat.External",
            "method": method,
            "version": "2",
            "token": self._token,
        }
        if extra_params:
            url_params.update(extra_params)
        body = f"payload={json.dumps(payload)}"
        try:
            resp = requests.post(
                self._api_url,
                data=body,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                params=url_params,
                timeout=30,
                verify=self._verify,
            )
            resp.raise_for_status()
            data = resp.json()
            if data.get("success", False):
                return {"success": True, "data": data}
            return {"success": False, "error": data.get("error", {})}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": str(e)}
        except json.JSONDecodeError:
            return {"success": False, "error": resp.text}

    # ── Read methods (Bot token only) ────────────────────────────────────

    def channel_list(self) -> dict[str, Any]:
        """
        List channels visible to the bot.

        Requires a **bot token**.  Webhook tokens return code 404.

        Returns
        -------
        dict[str, Any]
            The channels visible to the bot.
        """
        return self._get("channel_list")

    def user_list(self) -> dict[str, Any]:
        """
        List users visible to the bot.

        Requires a **bot token**.  Webhook tokens return code 404.

        Returns
        -------
        dict[str, Any]
            The users visible to the bot.
        """
        return self._get("user_list")

    def post_list(
        self,
        channel_id: str,
        post_id: str | None = None,
        next_count: int = 20,
        prev_count: int = 1,
    ) -> dict[str, Any]:
        """
        List messages in a channel.

        Requires a **bot token** and the bot must be a member of
        the channel (otherwise error 401).

        Parameters
        ----------
        channel_id : str
            Channel ID.
        post_id : str, optional
            Anchor post - omit for newest.
        next_count : int
            Messages after anchor.
        prev_count : int
            Messages before anchor.

        Returns
        -------
        dict[str, Any]
            The messages of the channel.
        """
        params: dict[str, Any] = {
            "channel_id": channel_id,
            "next_count": str(next_count),
            "prev_count": str(prev_count),
        }
        if post_id:
            params["post_id"] = post_id
        return self._get("post_list", **params)

    def post_file_get(self, post_id: str) -> dict[str, Any]:
        """
        Download file attachment for a post (bot token).

        Parameters
        ----------
        post_id : str
            Post ID with file attachment.

        Returns
        -------
        dict[str, Any]
            The file attachment of the post.
        """
        return self._get("post_file_get", post_id=post_id)

    # ── Send methods ─────────────────────────────────────────────────────

    def send_incoming(self, text: str, file_url: str |
                      None = None) -> dict[str, Any]:
        r"""
        Send a message to a channel via **incoming webhook token**.

        Parameters
        ----------
        text : str
            Message text. Supports \n and \<url|link\> syntax.
        file_url : str, optional
            Publicly accessible file URL to attach (max 32 MB).

        Returns
        -------
        dict[str, Any]
            The send result from the incoming webhook.
        """
        payload: dict[str, Any] = {"text": text}
        if file_url:
            payload["file_url"] = file_url
        return self._post("incoming", payload)

    def send_message(self, text: str, user_ids: list[int]) -> dict[str, Any]:
        """
        Send a DM to specific users via **bot token**.

        Parameters
        ----------
        text : str
            Message text.
        user_ids : list[int]
            Target user IDs (e.g. ``[2]`` for user 2).

        Returns
        -------
        dict[str, Any]
            The send result for the direct message.

        Notes
        -----
        Uses ``method=chatbot`` which is the correct endpoint for
        bot-originated messages.  The ``incoming`` method only works
        with webhook tokens, not bot tokens.
        """
        payload: dict[str, Any] = {"text": text, "user_ids": user_ids}
        return self._post("chatbot", payload)
