# requires:
# author: @Hairpin00
# version: 1.1.0
# description: Kick users who send /kickme command with proper async structure
# banner_url: https://raw.githubusercontent.com/hairpin01/repo-MCUB-fork/main/assets/banner/kickme-mcub-repo-banner.png

import core.lib.loader.module_base as loader
import core.lib.loader.module_config as cfg
from core.lib.types import (
    Event
)


class KickMeMod(loader.ModuleBase):
    name = "KickMe"
    author = "@Hairpin00"
    version = "1.1.0"
    description = "Kick users who send /kickme command with proper async structure"

    config = cfg.ModuleConfig(
        cfg.ConfigValue(
            "kickme_chat_ids",
            [],
            description="сюда id/username где будет работать /kickme",
            validator=cfg.List(item_type=cfg.TelegramID())
        ),
        cfg.ConfigValue(
            "logging",
            True,
            description="Логировать в чат о успешном kick?",
            validator=cfg.Boolean()
        )
    )

    async def on_load(self):
        await super().on_load()

    @loader.watcher(incoming=True, regex=r"^/kickme$")
    async def watcher(self, event: Event):
        chat_ids = self.config.get("kickme_chat_ids")

        if chat_ids is []:
            return

        self.log.info(
            f"eceived message in chat {
                event.chat_id}, configured chats {chat_ids}"
        )

        if event.chat_id not in chat_ids:
            return

        try:
            chat = await event.get_chat()
            is_group = (
                chat.megagroup
                or chat.gigagroup
                or (hasattr(chat, "group") and chat.group)
            )

            if not is_group:
                self.log.imfo(
                    f"Chat {event.chat_id} is not a group (type: {
                        type(chat).__name__})"
                )

            self.log.info(
                f"Chat {
                    event.chat_id} is a group, checking admin permissions..."
            )
            if not getattr(self, "me", False):
                self.me = await self.client.get_me()
            my_permissions = await self.client.get_permissions(event.chat_id, self.me)

            if not my_permissions.is_admin:
                self.log.info(
                    f"Bot is not admin in chat {event.chat_id}, cannot kick"
                )

            if not my_permissions.ban_users:
                self.log.info(f"❌ Bot doesn't have ban/kick permissions in chat {
                    event.chat_id}")

            user = await event.get_sender()
            username = f"@{user.username}" if user.username else f"id{user.id}"

            self.log.info(
                f"🔄 Attempting to kick {username} (ID: {user.id}) from chat {
                    event.chat_id}"
            )
            try:
                result = await self.client.kick_participant(event.chat_id, user)
            except Exception as e:
                self.log.info(
                    f"error in kickme watcher: {type(e).__name__}: {e}"
                )
            try:
                if self.config.get("logging"):
                    await self.kernel.send_log_message(
                        f"✅ Successfully kicked {username} (ID: {user.id}) from chat {
                            event.chat_id}"
                    )
            except:
                pass

        except Exception as e:
            await self.kernel.handle_error(e, message="Error in kickme watcher", event=event)
