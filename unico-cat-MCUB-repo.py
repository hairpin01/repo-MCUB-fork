# name: unico-cat-MCUB-repo
# github: https://github.com/hairpin01/repo-MCUB-fork
# an idea: @uzhasn1y
# Channel: https://t.me/LinuxGram2
# -------------------- Meta data ---------------------------
# requires:
# author: @Hairpin00
# version: 1.4.0
# description: sending unico with channel unico_1213213213
# banner_url: https://raw.githubusercontent.com/hairpin01/repo-MCUB-fork/main/assets/banner/unico-cat-mcub-repo-banner.png
# ----------------------- End ------------------------------

import random
import asyncio

from telethon.tl.types import (
    InputMessagesFilterPhotoVideo,
    InputMessagesFilterGif,
    InputMessagesFilterVideo,
)

import utils
from core.lib.types import (
    Event, Message
)
import core.lib.loader.module_base as loader


UNICO_CHANNEL_ID = "unico_1213213213"  # -1003716240073


class UnicoMod(loader.ModuleBase):
    name = "UnicoCat"
    description = {
        "ru": "Oтпpaвляeт unico c кaнaлa unico_1213213213",
        "en": "sending unico with channel unico_1213213213",
        "uk": "Надсилає unico кота з каналу unico_1213213213."
    }
    verison = "1.5.0"
    author = "@Hairpin00 && idea: @uzhasn1y"
    
    strings: dict | utils.Strings = {
        "ru": {
            "searching": "🔍 Ищy Unico...",
            "no_media": "❌ He нaйдeнo мeдиa в кaнaлe. Пoпpoбyйтe пoзжe.",
            "send_error": "❌ He yдaлocь oтпpaвить мeдиa. Пoпpoбyйтe cнoвa.",
            "module_error": "❌ Oшибкa в мoдyлe unico-cat: {}",
            "media_error": "Oшибкa oтпpaвки мeдиa: {}",
            "fetch_error": "Oшибкa пoлyчeния мeдиa: {}",
            "cache_updated": "Кэш Unico oбнoвлeн. Пocлeдниe {} мeдиa пoлyчeны",
            "cache_error": "Oшибкa oбнoвлeния кэшa Unico: {}",
            "video": "видeo",
            "photo": "фoтo",
            "document": "дoкyмeнт",
            "media": "мeдиa",
        },
        "en": {
            "searching": "🔍 Searching for Unico...",
            "no_media": "❌ No media found in channel. Try again later.",
            "send_error": "❌ Failed to send media. Try again.",
            "module_error": "❌ Error in unico-cat module: {}",
            "media_error": "Error sending media: {}",
            "fetch_error": "Error fetching media: {}",
            "cache_updated": "Unico cache updated. Latest {} media received",
            "cache_error": "Error updating Unico cache: {}",
            "video": "video",
            "photo": "photo",
            "document": "document",
            "media": "media",
        },
    }


    async def send_media_as_copy(self, event: Event, source_message: Message):
        try:
            media = source_message.media

            if not media:
                return False

            caption = source_message.text or source_message.message
            if not caption:
                caption = ""

            attributes = None
            file = None

            if hasattr(source_message, "video") and source_message.video:
                attributes = source_message.video.attributes
                file = source_message.video

            elif hasattr(source_message, "document") and source_message.document:
                attributes = source_message.document.attributes
                file = source_message.document

            if file:
                result = await self.kernel.client.send_file(
                    event.chat_id,
                    file,
                    caption=caption,
                    attributes=attributes,
                    supports_streaming=True,
                    silent=True,
                )

                return True

            return False

        except Exception as e:
            await self.log.error(self.strings["media_error"].format(e))
            return False

    async def get_media_messages(self, filter_type=None, limit=200):
        try:
            messages = []

            async for message in self.kernel.client.iter_messages(
                UNICO_CHANNEL_ID, limit=limit, filter=filter_type
            ):
                if message.media:
                    messages.append(message)

            return messages

        except Exception as e:
            await kernel.log_error(self.strings["fetch_error"].format(e))
            return []

    @loader.command(
        "unico",
        doc={
            "ru": "oтпpaвить unico кота",
            "en": "send unico cat",
            "uk": "надіслати unico кота"
        },
        alias=[
            "юне"
        ]
    )
    async def cmd_unico(self, event):
        try:
            msg = await event.edit(self.strings["searching"])
            all_media = []
            gifs = await self.get_media_messages(InputMessagesFilterGif)
            all_media.extend(gifs)

            videos = await self.get_media_messages(InputMessagesFilterVideo)
            all_media.extend(videos)

            photos_videos = await self.get_media_messages(
                InputMessagesFilterPhotoVideo
            )
            all_media.extend(photos_videos)

            unique_media = {}
            for m in all_media:
                unique_media[m.id] = m

            media_list = list(unique_media.values())

            if not media_list:
                await event.edit(self.strings["no_media"])
                return

            random_media = random.choice(media_list)
            await msg.delete()
            success = await self.send_media_as_copy(event, random_media)

            if success:
                media_type = self.strings["media"]
                if hasattr(random_media, "video"):
                    media_type = self.strings["video"]
                elif hasattr(random_media, "photo"):
                    media_type = self.strings["photo"]
                elif hasattr(random_media, "document"):
                    media_type = self.strings["document"]
            else:
                await event.respond(self.strings["send_error"])

        except Exception as e:
            error_msg = self.strings["module_error"].format(str(e))
            await kernel.handle_error(e, message="failed unico command", event=event)
            await event.edit(error_msg)

    @loader.loop(interval=5000)
    async def update_unico_cache(self):
        """Updating media in cache"""
        try:
            recent_media = await self.get_media_messages()

            if recent_media:
                self.log.info(
                    self.strings["cache_updated"].format(len(recent_media))
                )

        except Exception as e:
            self.log.error(self.strings["cache_error"].format(e))
