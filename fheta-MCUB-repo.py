# name: fheta-MCUB-repo
# github MCUB repo: https://github.com/hairpin01/repo-MCUB-fork
# github fheta https://github.com/Fixyres/FModules/
# Fheta Updates Channel: https://t.me/NFHeta_Updates
# Bot fheta: @FHeta_app
# My channel: https://t.me/LinuxGram2
# -------------------- Meta data ---------------------------
# author: @Fixyres && @Hairpin00
# version: 2.3.0
# description: FHeta 9.5.2 for MCUB with signed module verification
# requires: cryptography
# scop: kernel min v1.1.6
# banner_url: https://raw.githubusercontent.com/hairpin01/repo-MCUB-fork/main/assets/banner/fheta-mcub-repo-banner.png
# ----------------------- End ------------------------------
import asyncio
import base64
import binascii
import contextlib
import hashlib
import html
import json
import re
import sys
import uuid
from pathlib import Path
from urllib.parse import quote, unquote

import aiohttp
from core.lib.loader.module_config import (
    Boolean,
    Choice,
    ConfigValue,
    ModuleConfig,
)
from core_inline.api.inline import make_cb_button
from telethon import Button


def register(kernel):

    THEMES = {
        "default": {
            "search": '<tg-emoji emoji-id="5188217332748527444">🔍</tg-emoji>',
            "error": '<tg-emoji emoji-id="5465665476971471368">❌</tg-emoji>',
            "warn": '<tg-emoji emoji-id="5447644880824181073">⚠️</tg-emoji>',
            "description": '<tg-emoji emoji-id="5334882760735598374">📝</tg-emoji>',
            "command": '<tg-emoji emoji-id="5341715473882955310">⚙️</tg-emoji>',
            "placeholder": '<tg-emoji emoji-id="5359785904535774578">🗒️</tg-emoji>',
            "module": '<tg-emoji emoji-id="5454112830989025752">📦</tg-emoji>',
            "channel": '<tg-emoji emoji-id="5278256077954105203">📢</tg-emoji>',
            "modules_list": '<tg-emoji emoji-id="5197269100878907942">📋</tg-emoji>',
        },
        "winter": {
            "search": '<tg-emoji emoji-id="5431895003821513760">❄️</tg-emoji>',
            "error": '<tg-emoji emoji-id="5404728536810398694">🧊</tg-emoji>',
            "warn": '<tg-emoji emoji-id="5447644880824181073">🌨️</tg-emoji>',
            "description": '<tg-emoji emoji-id="5255850496291259327">📜</tg-emoji>',
            "command": '<tg-emoji emoji-id="5199503707938505333">🎅</tg-emoji>',
            "placeholder": '<tg-emoji emoji-id="5204046675236109418">🗒️</tg-emoji>',
            "module": '<tg-emoji emoji-id="5197708768091061888">🎁</tg-emoji>',
            "channel": '<tg-emoji emoji-id="5278256077954105203">📢</tg-emoji>',
            "modules_list": '<tg-emoji emoji-id="5345935030143196497">🎄</tg-emoji>',
        },
        "summer": {
            "search": '<tg-emoji emoji-id="5188217332748527444">🔍</tg-emoji>',
            "error": '<tg-emoji emoji-id="5470049770997292425">🌡️</tg-emoji>',
            "warn": '<tg-emoji emoji-id="5447644880824181073">⚠️</tg-emoji>',
            "description": '<tg-emoji emoji-id="5361684086807076580">🍹</tg-emoji>',
            "command": '<tg-emoji emoji-id="5442644589703866634">🏄</tg-emoji>',
            "placeholder": '<tg-emoji emoji-id="5434121252874756456">🗒️</tg-emoji>',
            "module": '<tg-emoji emoji-id="5433645645376264953">🏖️</tg-emoji>',
            "channel": '<tg-emoji emoji-id="5278256077954105203">📢</tg-emoji>',
            "modules_list": '<tg-emoji emoji-id="5472178859300363509">🏖️</tg-emoji>',
        },
        "spring": {
            "search": '<tg-emoji emoji-id="5449885771420934013">🌱</tg-emoji>',
            "error": '<tg-emoji emoji-id="5208923808169222461">🥀</tg-emoji>',
            "warn": '<tg-emoji emoji-id="5447644880824181073">⚠️</tg-emoji>',
            "description": '<tg-emoji emoji-id="5251524493561569780">🍃</tg-emoji>',
            "command": '<tg-emoji emoji-id="5449850741667668411">🦋</tg-emoji>',
            "placeholder": '<tg-emoji emoji-id="5434121252874756456">🗒️</tg-emoji>',
            "module": '<tg-emoji emoji-id="5440911110838425969">🌿</tg-emoji>',
            "channel": '<tg-emoji emoji-id="5278256077954105203">📢</tg-emoji>',
            "modules_list": '<tg-emoji emoji-id="5440748683765227563">🌺</tg-emoji>',
        },
        "autumn": {
            "search": '<tg-emoji emoji-id="5253944419870062295">🍂</tg-emoji>',
            "error": '<tg-emoji emoji-id="5281026503658728615">🍁</tg-emoji>',
            "warn": '<tg-emoji emoji-id="5447644880824181073">⚠️</tg-emoji>',
            "description": '<tg-emoji emoji-id="5406631276042002796">📜</tg-emoji>',
            "command": '<tg-emoji emoji-id="5212963577098417551">🍂</tg-emoji>',
            "placeholder": '<tg-emoji emoji-id="5363965354391388799">🗒️</tg-emoji>',
            "module": '<tg-emoji emoji-id="5249157915041865558">🍄</tg-emoji>',
            "channel": '<tg-emoji emoji-id="5278256077954105203">📢</tg-emoji>',
            "modules_list": '<tg-emoji emoji-id="5305495722618010655">🍂</tg-emoji>',
        },
    }

    STRINGS = {
        "ru": {
            "lang": "ru",
            "author": "oт",
            "description": "Oпиcaниe",
            "commands": "Кoмaнды",
            "placeholders": "Плeйcxoлдepы",
            "morecommands": "...и eщё {remaining} кoмaнд.",
            "moreplaceholders": "...и eщё {remaining} плeйcxoлдepoв.",
            "list": "Вce нaйдeнныe мoдyли:",
            "search": "Пoиcк пo зaпpocy {query}...",
            "noquery": "Ввeдитe зaпpoc для пoиcкa, пpимep: {prefix}fheta зaпpoc",
            "notfound": "Hичeгo нe нaйдeнo пo зaпpocy {query}.",
            "toolong": "Зaпpoc cлишкoм бoльшoй, coкpaтитe дo 168 cимвoлoв.",
            "added": "✔ Oцeнкa дoбaвлeнa!",
            "changed": "✔ Oцeнкa измeнeнa!",
            "deleted": "✔ Oцeнкa yдaлeнa!",
            "prompt": "Ввeдитe зaпpoc для пoиcкa.",
            "hint": "Haзвaниe, кoмaндa, oпиcaниe, aвтop.",
            "retry": "Пoпpoбyйтe дpyгoй зaпpoc.",
            "install": "Уcтaнoвить",
            "collection": "Кoллeкция",
            "modules": "Мoдyли",
            "installedall": "Уcтaнoвлeнo мoдyлeй: {done} из {total}.",
            "counter": "{idx}/{total}",
            "code": "Кoд",
            "success": "✔ Moдyль ycпeшнo ycтaнoвлeн!",
            "error": "✘ Oшибкa, вoзмoжнo, мoдyль пoлoмaн!",
            "overwrite": "✘ Oшибкa, мoдyль пытaлcя пepeзaпиcaть вcтpoeнный!",
            "dependency": "✘ Oшибкa ycтaнoвки зaвиcимocтeй! {deps}",
            "inline_unavailable": "Инлaйн-бoт нeдocтyпeн.",
            "bot_not_configured": "Инлaйн-бoт нe нacтpoeн.",
            "search_failed": "He yдaлocь выпoлнить пoиcк.",
            "cmd_error": "Oшибкa пpи выпoлнeнии кoмaнды.",
            "installing": "Уcтaнaвливaю...",
            "unsigned": "✘ Подпись модуля не подтверждена; установка отменена.",
        },
        "en": {
            "lang": "en",
            "author": "by",
            "description": "Description",
            "commands": "Commands",
            "placeholders": "Placeholders",
            "morecommands": "...and {remaining} more commands.",
            "moreplaceholders": "...and {remaining} more placeholders.",
            "list": "All found modules:",
            "search": "Searching for {query}...",
            "noquery": "Enter a search query, example: {prefix}fheta query",
            "notfound": "Nothing found for query {query}.",
            "toolong": "Query is too long, shorten to 168 characters.",
            "added": "✔ Rating submitted!",
            "changed": "✔ Rating changed!",
            "deleted": "✔ Rating removed!",
            "prompt": "Enter a query to search.",
            "hint": "Name, command, description, author.",
            "retry": "Try another query.",
            "install": "Install",
            "collection": "Collection",
            "modules": "Modules",
            "installedall": "Installed {done} of {total} modules.",
            "counter": "{idx}/{total}",
            "code": "Code",
            "success": "✔ Module installed successfully!",
            "error": "✘ Error, the module might be broken!",
            "overwrite": "✘ Error, module tried to overwrite a built-in!",
            "dependency": "✘ Dependency install error! {deps}",
            "inline_unavailable": "Inline bot not available.",
            "bot_not_configured": "Inline bot not configured.",
            "search_failed": "Search failed.",
            "cmd_error": "Error executing command.",
            "installing": "Installing...",
            "unsigned": (
                "✘ Module signature could not be verified; installation cancelled."
            ),
        },
    }

    def _e(text: str) -> str:
        return html.escape(str(text))

    class FHeta:
        def __init__(self):
            self.token = None
            self.uid = None
            self.userbot = None
            self.sync_task = None
            self.init_task = None
            self.config = None
            self.token_lock = asyncio.Lock()
            self.session: aiohttp.ClientSession | None = None

        def _lang(self) -> str:
            return kernel.config.get("language", "ru")

        def _s(self, key: str, **kw) -> str:
            strings = STRINGS.get(self._lang(), STRINGS["ru"])
            text = strings.get(key, key)
            return text.format(**kw) if kw else text

        def _emoji(self, key: str) -> str:
            theme = (self.config and self.config.get("theme")) or "default"
            return THEMES.get(theme, THEMES["default"]).get(key, "")

        def _localise(self, value) -> str:
            if not value:
                return ""
            if isinstance(value, dict):
                return (
                    value.get(self._lang())
                    or value.get("doc")
                    or next(iter(value.values()), "")
                )
            return str(value)

        async def client_ready(self):
            me = await kernel.client.get_me()
            self.uid = me.id
            self.userbot = await kernel.db_get("FHeta", "userbot")
            if not self.userbot:
                self.userbot = uuid.uuid4().hex
                await kernel.db_set("FHeta", "userbot", self.userbot)

            default_cfg = {
                "tracking": True,
                "only_official_developers": False,
                "theme": "default",
            }
            cfg_dict = await kernel.get_module_config(__name__, default_cfg)
            config = ModuleConfig(
                ConfigValue(
                    "tracking",
                    True,
                    description="Enable usage tracking",
                    validator=Boolean(default=True),
                ),
                ConfigValue(
                    "only_official_developers",
                    False,
                    description="Show only official developers modules",
                    validator=Boolean(default=False),
                ),
                ConfigValue(
                    "theme",
                    "default",
                    description="UI theme",
                    validator=Choice(
                        choices=["default", "winter", "summer", "spring", "autumn"],
                        default="default",
                    ),
                ),
            )
            config.from_dict(cfg_dict)
            await kernel.save_module_config(__name__, config.to_dict())
            kernel.store_module_config_schema(__name__, config)
            self.config = config

            if not self.token:
                self.token = await kernel.db_get("FHeta", "token")
                if not self.token:
                    try:
                        async with kernel.client.conversation("@FHeta_app") as conv:
                            await conv.send_message("/token")
                            resp = await conv.get_response(timeout=10)
                            token = resp.raw_text.strip()
                            if token.startswith("fh_"):
                                self.token = token
                                await kernel.db_set("FHeta", "token", self.token)
                    except Exception as e:
                        kernel.logger.error(f"FHeta: token fetch failed: {e}")

            if self.token:
                if await self._api("GET", "me", retry=False) is None:
                    await self._refresh_token()
                if self.sync_task is None or self.sync_task.done():
                    self.sync_task = asyncio.create_task(self._sync_loop())

        async def on_unload(self) -> None:
            if self.init_task and not self.init_task.done():
                self.init_task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await self.init_task
            if self.sync_task:
                self.sync_task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await self.sync_task
            if self.session and not self.session.closed:
                await self.session.close()

        async def _refresh_token(self) -> bool:
            async with self.token_lock:
                try:
                    async with kernel.client.conversation("@FHeta_app") as conv:
                        await conv.send_message("/token")
                        response = await conv.get_response(timeout=10)
                except Exception as exc:
                    kernel.logger.error(f"FHeta token refresh failed: {exc}")
                    return False
                token = response.raw_text.strip()
                if not token.startswith("fh_"):
                    return False
                self.token = token
                await kernel.db_set("FHeta", "token", token)
                return True

        def _loaded_modules(self) -> list[dict]:
            modules = []
            for module_name, module in kernel.loaded_modules_view.items():
                if module_name == kernel.module_name:
                    continue
                source_module = sys.modules.get(type(module).__module__)
                source_path = getattr(module, "__file__", None) or getattr(
                    source_module, "__file__", None
                )
                origin = str(getattr(module, "__origin__", None) or source_path or "")
                name = getattr(module, "__name__", None)
                with contextlib.suppress(Exception):
                    name = str(module.strings["name"])
                module_sha = None
                if source_path:
                    with contextlib.suppress(OSError):
                        module_sha = hashlib.sha256(
                            Path(source_path).read_bytes()
                        ).hexdigest()
                modules.append(
                    {
                        "name": name or module_name,
                        "origin": origin[:2000],
                        "sha256": module_sha,
                    }
                )
            return sorted(modules, key=lambda item: item["name"].lower())

        async def _sync_loop(self):
            synced_lang = None
            synced_userbot = None
            synced_modules = None
            while True:
                try:
                    if self.token:
                        lang = self._lang()
                        if (
                            lang != synced_lang
                            and await self._api("PUT", "me/lang", json={"lang": lang})
                            is not None
                        ):
                            synced_lang = lang

                        userbot = {
                            "prefix": kernel.custom_prefix,
                            "bot": kernel.config.get("inline_bot_username"),
                        }
                        if (
                            userbot != synced_userbot
                            and await self._api("PUT", "me/userbot", json=userbot)
                            is not None
                        ):
                            synced_userbot = userbot

                        modules = (
                            self._loaded_modules()
                            if self.config.get("tracking", True)
                            else []
                        )
                        if (
                            modules != synced_modules
                            and await self._api(
                                "PUT", "me/modules", json={"modules": modules}
                            )
                            is not None
                        ):
                            synced_modules = modules
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    kernel.logger.error(f"FHeta sync failed: {exc}")
                await asyncio.sleep(10)

        async def _api(self, method: str, endpoint: str, retry: bool = True, **kwargs):
            headers = kwargs.pop("headers", {})
            raw = kwargs.pop("raw", False)
            headers["X-FHeta"] = "9.5.2"
            if self.userbot:
                headers["X-Userbot"] = self.userbot
            if self.token:
                headers["Authorization"] = f"Bearer {self.token}"
            try:
                if self.session is None or self.session.closed:
                    self.session = aiohttp.ClientSession(
                        timeout=aiohttp.ClientTimeout(total=30)
                    )
                async with self.session.request(
                    method,
                    f"https://api.fixyres.com/v1/{endpoint.lstrip('/')}",
                    headers=headers,
                    **kwargs,
                ) as response:
                    if response.status == 401 and retry and await self._refresh_token():
                        return await self._api(
                            method, endpoint, retry=False, raw=raw, **kwargs
                        )
                    if response.status == 204:
                        return {}
                    if response.status >= 300:
                        kernel.logger.warning(
                            f"FHeta API {method} {endpoint}: HTTP {response.status}"
                        )
                        return None
                    return await response.text() if raw else await response.json()
            except (aiohttp.ClientError, TimeoutError, ValueError) as exc:
                kernel.logger.error(f"FHeta API {method} {endpoint}: {exc}")
                return None

        async def _signature_verified(self, module_id: str, sha: str) -> bool:
            try:
                from cryptography.exceptions import InvalidSignature
                from cryptography.hazmat.primitives.asymmetric.ed25519 import (
                    Ed25519PublicKey,
                )
            except (ImportError, OSError) as exc:
                kernel.logger.error(f"FHeta signature verification unavailable: {exc}")
                return False

            trusted_keys = {
                "GzhspkHH72Sjf6xzteXyw8AsTdXVxitG5vm55_7KkZo",
                "RVg3DTLh-9TSe1wq7ELhdZallFrnwFyc1EGyD7uJ75I",
                "KkcMl6EeaddA4gBIosZ3AIUl80aqlJd7wZ5mIiDbNxI",
                "TkbnI9wj9eBirZ3CBveqkYjwyfsl5lsCLwAR7C6J--g",
                "H_E8wCCxuBTBrmffefaNwSeF_LpzJQxx8qyv2kxr93Q",
                "Cn4nfSzQaQGGSJdzh8_j4rX1u4bTgexn6c7isvwCMHA",
                "px2HE0Vh8RZa9EfOvJ7HTwRYyrfIwF15XXkJU6MtaKk",
                "oERylJK5_5T4ztVvq15Hdu7PlkFTfVXu1lCm2hRYsmk",
            }
            response = await self._api(
                "GET",
                f"modules/{quote(str(module_id), safe='')}/signatures",
                params={"revision": sha},
            )
            if not isinstance(response, dict) or not isinstance(
                response.get("signatures"), list
            ):
                return False

            accepted = set()
            for item in response["signatures"]:
                if not isinstance(item, dict):
                    continue
                key = item.get("key")
                payload = item.get("payload")
                signature = item.get("signature")
                if (
                    not isinstance(key, str)
                    or key not in trusted_keys
                    or key in accepted
                    or not isinstance(payload, str)
                    or not isinstance(signature, str)
                ):
                    continue
                try:
                    details = json.loads(payload)
                    if not (
                        isinstance(details, dict)
                        and details.get("v") == 1
                        and details.get("module") == module_id
                        and details.get("sha256") == sha
                        and details.get("verdict") == "accept"
                    ):
                        continue
                    public_key = base64.urlsafe_b64decode(
                        key + "=" * (-len(key) % 4)
                    )
                    signature_bytes = base64.urlsafe_b64decode(
                        signature + "=" * (-len(signature) % 4)
                    )
                    Ed25519PublicKey.from_public_bytes(public_key).verify(
                        signature_bytes, b"FHeta-sign-v1\n" + payload.encode()
                    )
                except (
                    InvalidSignature,
                    ValueError,
                    TypeError,
                    binascii.Error,
                    json.JSONDecodeError,
                ):
                    continue
                accepted.add(key)
                if len(accepted) >= 5:
                    return True
            return False

        async def _install_signed_module(
            self, module_id: str, revision: str | None = None, name: str | None = None
        ) -> tuple[bool, str]:
            if not module_id:
                return False, "Module ID is missing"
            module_id = str(module_id)
            endpoint = f"modules/{quote(module_id, safe='')}/source"
            params = {"revision": revision} if revision else {}
            source = await self._api("GET", endpoint, raw=True, params=params)
            if not isinstance(source, str):
                return False, "Module source unavailable"

            sha = hashlib.sha256(source.encode()).hexdigest()
            if revision and sha != revision:
                return False, self._s("unsigned")
            if not await self._signature_verified(module_id, sha):
                return False, self._s("unsigned")

            # Pin the loader's second download to the exact revision we verified.
            pinned_url = (
                f"https://api.fixyres.com/v1/{endpoint}?revision={quote(sha, safe='')}"
            )
            safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", str(name or module_id))[:100]
            if not safe_name or safe_name.startswith("_"):
                safe_name = f"fheta_{module_id[:48]}"
            return await kernel.install_from_url(
                pinned_url, module_name=safe_name
            )

        def _url(self, install: str) -> str:
            s = unquote(str(install or "")).strip()
            for pfx in ("dlmod ", "dlm ", "loadmod "):
                if s.lower().startswith(pfx):
                    return s[len(pfx) :]
            return s

        def _render(self, items: list, kind: str, char_limit: int) -> str:
            """Port of FHetaUI.render() for commands / placeholders."""
            if not items:
                return ""

            lang = self._lang()
            prefix = kernel.custom_prefix
            title_key = "commands" if kind == "cmd" else "placeholders"
            more_key = "morecommands" if kind == "cmd" else "moreplaceholders"
            emoji_key = "command" if kind == "cmd" else "placeholder"

            lines = []
            for i, item in enumerate(items):
                raw_desc = item.get("description", {})
                if isinstance(raw_desc, dict):
                    raw_desc = raw_desc.get(lang) or raw_desc.get("doc") or ""
                desc = _e(str(raw_desc).split("\n")[0]) if raw_desc else ""
                name = _e(item.get("name", ""))

                if kind == "cmd":
                    bot_user = kernel.config.get("inline_bot_username", "bot")
                    char = f"@{bot_user} " if item.get("inline") else prefix
                    row = f"<code>{char}{name}</code> {desc}".strip()
                else:
                    row = f"<code>{{{name}}}</code> {desc}".strip()

                extra = f"<i>{self._s(more_key, remaining=len(items) - i)}</i>"
                test = "\n".join(lines + [row, extra])
                if len(re.sub(r"<[^>]+>", "", test)) > char_limit and i > 0:
                    lines.append(extra)
                    break
                lines.append(row)

            body = "\n".join(lines)
            return (
                f"\n\n{self._emoji(emoji_key)} "
                f"<b>{self._s(title_key)}:</b>\n"
                f"<blockquote expandable>{body}</blockquote>"
            )

        def _fmt(self, mod: dict, query: str = "", idx: int = 1, total: int = 1) -> str:
            """Port of FHetaUI.format() - identical layout to official FHeta."""
            limit = 3700
            name = _e(mod.get("name") or "")
            if mod.get("kind") == "collection":
                owner = mod.get("owner") or {}
                author = _e(
                    f"@{owner['username']}"
                    if owner.get("username")
                    else owner.get("name") or "???"
                )
                text = (
                    f"{self._emoji('modules_list')} "
                    f"<b>{self._s('collection')}</b> "
                    f"<code>{name}</code> "
                    f"<b>{self._s('author')}</b> <code>{author}</code>"
                )
                description = self._localise(
                    mod.get("descriptions") or mod.get("description")
                )
                if description:
                    text += (
                        f"\n\n{self._emoji('description')} "
                        f"<b>{self._s('description')}:</b>\n"
                        f"<blockquote expandable>{_e(str(description))}</blockquote>"
                    )
                lines = [
                    f"<code>{_e(item.get('name') or '')}</code> "
                    f"<b>{self._s('author')}</b> "
                    f"<code>{_e(item.get('author') or '???')}</code>"
                    for item in mod.get("modules", [])[:40]
                ]
                return (
                    text
                    + f"\n\n{self._emoji('module')} "
                    + f"<b>{self._s('modules')}:</b>\n"
                    + f"<blockquote expandable>{chr(10).join(lines)}</blockquote>"
                )

            author = _e(mod.get("author") or "???")
            version = mod.get("version", "?.?.?")

            text = (
                f"{self._emoji('module')} "
                f"<code>{name}</code> "
                f"<b>{self._s('author')}</b> "
                f"<code>{author}</code>"
            )
            if version not in ("?.?.?", None, ""):
                text += f" (<code>v{_e(str(version))}</code>)"

            desc = self._localise(mod.get("description"))
            if desc:
                text += (
                    f"\n\n{self._emoji('description')} "
                    f"<b>{self._s('description')}:</b>\n"
                    f"<blockquote expandable>{_e(str(desc))}</blockquote>"
                )

            plain_len = len(re.sub(r"<[^>]+>", "", text))
            text += self._render(mod.get("commands", []), "cmd", limit - plain_len)
            plain_len = len(re.sub(r"<[^>]+>", "", text))
            text += self._render(mod.get("placeholders", []), "ph", limit - plain_len)

            return text

        def _mk_btns(
            self, install: str, stats: dict, idx: int, mods=None, query: str = ""
        ) -> list:
            url = self._url(install)
            buttons = []

            if url:
                install_row = [
                    make_cb_button(
                        kernel,
                        self._s("install"),
                        self._cb_install,
                        args=[url, idx, mods, query],
                        ttl=3600,
                    )
                ]
                if not (mods and mods[idx].get("kind") == "collection"):
                    install_row.append(Button.url(self._s("code"), url))
                buttons.append(install_row)

            like_row = [
                make_cb_button(
                    kernel,
                    f"↑ {stats.get('likes', 0)}",
                    self._cb_rate,
                    args=[install, "like", idx, mods, query],
                    ttl=3600,
                ),
                make_cb_button(
                    kernel,
                    f"↓ {stats.get('dislikes', 0)}",
                    self._cb_rate,
                    args=[install, "dislike", idx, mods, query],
                    ttl=3600,
                ),
            ]
            if mods and len(mods) > 1:
                counter_btn = make_cb_button(
                    kernel,
                    self._s("counter", idx=idx + 1, total=len(mods)),
                    self._cb_show,
                    args=[idx, mods, query],
                    ttl=3600,
                )
                like_row.insert(1, counter_btn)  # between ↑ and ↓
            buttons.append(like_row)

            if mods and len(mods) > 1:
                nav = []
                if idx > 0:
                    nav.append(
                        make_cb_button(
                            kernel,
                            "←",
                            self._cb_nav,
                            args=[idx - 1, mods, query],
                            ttl=3600,
                        )
                    )
                if idx < len(mods) - 1:
                    nav.append(
                        make_cb_button(
                            kernel,
                            "→",
                            self._cb_nav,
                            args=[idx + 1, mods, query],
                            ttl=3600,
                        )
                    )
                if nav:
                    buttons.append(nav)

            return buttons

        def _mk_list_btns(
            self, mods: list, query: str, page: int = 0, current: int = 0
        ) -> list:
            buttons = []
            start = page * 8
            end = min(start + 8, len(mods))

            for i in range(start, end):
                m = mods[i]
                buttons.append(
                    [
                        make_cb_button(
                            kernel,
                            self._list_title(i, m),
                            self._cb_nav,
                            args=[i, mods, query],
                            ttl=3600,
                        )
                    ]
                )

            total_pages = (len(mods) + 7) // 8
            nav = []
            if page > 0:
                nav.append(
                    make_cb_button(
                        kernel,
                        "←",
                        self._cb_page,
                        args=[page - 1, mods, query, current],
                        ttl=3600,
                    )
                )
            if page < total_pages - 1:
                nav.append(
                    make_cb_button(
                        kernel,
                        "→",
                        self._cb_page,
                        args=[page + 1, mods, query, current],
                        ttl=3600,
                    )
                )
            if nav:
                buttons.append(nav)

            buttons.append(
                [
                    make_cb_button(
                        kernel,
                        "✘",
                        self._cb_nav,
                        args=[current, mods, query],
                        ttl=3600,
                    )
                ]
            )
            return buttons

        def _list_title(self, index: int, item: dict) -> str:
            if item.get("kind") == "collection":
                owner = item.get("owner") or {}
                author = (
                    f"@{owner['username']}"
                    if owner.get("username")
                    else owner.get("name") or "???"
                )
                return (
                    f"{index + 1}. {self._s('collection')} "
                    f"{_e(item.get('name') or '')} by {_e(author)}"
                )
            return (
                f"{index + 1}. {_e(item.get('name') or 'Unknown')} "
                f"by {_e(item.get('author') or '???')}"
            )

        @staticmethod
        async def _answer(event, text: str = "", alert: bool = False):
            try:
                await event.answer(text, alert=alert) if text else await event.answer()
            except Exception:
                pass

        async def _cb_rate(self, event, install, action, idx, mods, query=""):
            if not mods or not 0 <= idx < len(mods):
                return await self._answer(event)

            mod = mods[idx]
            kind = "collections" if mod.get("kind") == "collection" else "modules"
            path = f"{kind}/{mod['id']}"
            rating_path = f"{path}/rating"
            current = await self._api(
                "GET", path if kind == "collections" else rating_path
            )
            if current is None:
                return await self._answer(event, self._s("error"), alert=True)

            if current.get("my_vote") == action:
                stats = await self._api("DELETE", rating_path)
                status = "deleted"
            else:
                stats = await self._api("PUT", rating_path, json={"vote": action})
                status = "changed" if current.get("my_vote") else "added"
            if stats is None:
                return await self._answer(event, self._s("error"), alert=True)

            mod.update(stats)
            try:
                await event.edit(
                    buttons=self._mk_btns(
                        mod.get("install", ""), stats, idx, mods, query
                    )
                )
            except Exception:
                pass
            await self._answer(event, self._s(status), alert=True)

        async def _cb_nav(self, event, idx, mods, query=""):
            if not mods or not (0 <= idx < len(mods)):
                return await self._answer(event)
            await self._answer(event)

            mod = mods[idx]
            install = mod.get("install", "")
            stats = {
                "likes": mod.get("likes", 0),
                "dislikes": mod.get("dislikes", 0),
            }
            try:
                await event.edit(
                    self._fmt(mod, query, idx + 1, len(mods)),
                    parse_mode="html",
                    buttons=self._mk_btns(install, stats, idx, mods, query),
                )
            except Exception:
                pass

        async def _cb_show(self, event, current_idx, mods, query=""):
            """Counter button → paginated module list."""
            await self._answer(event)
            text = f"{self._emoji('modules_list')} <b>{self._s('list')}</b>"
            try:
                await event.edit(
                    text,
                    parse_mode="html",
                    buttons=self._mk_list_btns(
                        mods, query, page=0, current=current_idx
                    ),
                )
            except Exception:
                pass

        async def _cb_page(self, event, page, mods, query, current):
            """List pagination ← →."""
            await self._answer(event)
            text = f"{self._emoji('modules_list')} <b>{self._s('list')}</b>"
            try:
                await event.edit(
                    text,
                    parse_mode="html",
                    buttons=self._mk_list_btns(mods, query, page=page, current=current),
                )
            except Exception:
                pass

        async def _cb_install(self, event, url, idx, mods, query=""):
            """Install a module or collection from the FHeta API."""
            await self._answer(event, self._s("installing"))
            try:
                if (
                    mods
                    and 0 <= idx < len(mods)
                    and mods[idx].get("kind") == "collection"
                ):
                    collection = await self._api(
                        "GET", f"collections/{mods[idx]['id']}"
                    )
                    if not collection:
                        return await self._answer(event, self._s("error"), alert=True)
                    modules = collection.get("modules", [])
                    installed = 0
                    for module in modules:
                        module_id = module.get("id")
                        if not module_id:
                            continue
                        success, _ = await self._install_signed_module(
                            module_id,
                            module.get("revision"),
                            module.get("name"),
                        )
                        if success:
                            installed += 1
                            await self._api(
                                "POST",
                                "me/installs",
                                json={"module_id": module_id, "done": True},
                            )
                    result = self._s("installedall", done=installed, total=len(modules))
                else:
                    mod = mods[idx] if mods and 0 <= idx < len(mods) else {}
                    success, msg = await self._install_signed_module(
                        mod.get("id"), mod.get("revision"), mod.get("name")
                    )
                    if success and mod.get("id"):
                        await self._api(
                            "POST",
                            "me/installs",
                            json={"module_id": mod["id"], "done": True},
                        )
                    result = (
                        self._s("success")
                        if success
                        else f"{self._s('error')}: {str(msg)[:80]}"
                    )
            except Exception as exc:
                result = f"{self._s('error')}: {str(exc)[:80]}"
            await self._answer(event, result, alert=True)

    fheta = FHeta()

    async def _init():
        await fheta.client_ready()

    fheta.init_task = asyncio.create_task(_init())

    @kernel.register.command("fheta")
    async def fheta_cmd(event):
        """(args) - search heroku/hikka modules"""
        args = event.text.split(maxsplit=1)
        prefix = kernel.custom_prefix

        if len(args) < 2:
            return await event.edit(
                f"{fheta._emoji('error')} <b>{fheta._s('noquery', prefix=prefix)}</b>",
                parse_mode="html",
            )

        query = args[1]

        if len(query) > 168:
            return await event.edit(
                f"{fheta._emoji('warn')} <b>{fheta._s('toolong')}</b>",
                parse_mode="html",
            )

        if not kernel.is_bot_available():
            return await event.edit(
                f"{fheta._emoji('error')} <b>{fheta._s('inline_unavailable')}</b>",
                parse_mode="html",
            )

        bot_username = kernel.config.get("inline_bot_username")
        if not bot_username:
            return await event.edit(
                f"{fheta._emoji('error')} <b>{fheta._s('bot_not_configured')}</b>",
                parse_mode="html",
            )

        try:
            await event.edit(
                f"{fheta._emoji('search')} "
                f"<b>{fheta._s('search', query=_e(query))}</b>",
                parse_mode="html",
            )
            success, _ = await kernel.inline_query_and_click(
                chat_id=event.chat_id,
                query=f"fheta {query}",
                bot_username=bot_username,
                result_index=0,
                silent=False,
                reply_to=event.message.id,
            )
            if success:
                try:
                    await event.delete()
                except Exception:
                    pass
            else:
                await event.edit(
                    f"{fheta._emoji('error')} <b>{fheta._s('search_failed')}</b>",
                    parse_mode="html",
                )
        except Exception as exc:
            await kernel.handle_error(exc, source="fheta_cmd", event=event)
            await event.edit(
                f"{fheta._emoji('error')} <b>{fheta._s('cmd_error')}</b>",
                parse_mode="html",
            )

    async def fheta_inline(event):
        """(query) inline search heroku/hikka modules"""
        raw = event.text.strip()
        query = (
            raw[6:].strip()
            if raw.lower().startswith("fheta ")
            else "" if raw.lower() == "fheta" else raw
        )

        if not query:
            await event.answer(
                [
                    event.builder.article(
                        title=fheta._s("prompt"),
                        text=fheta._s("prompt"),
                        description=fheta._s("hint"),
                    )
                ]
            )
            return

        if len(query) > 168:
            await event.answer(
                [
                    event.builder.article(
                        title=fheta._s("toolong"),
                        text=fheta._s("toolong"),
                        description=fheta._s("retry"),
                    )
                ]
            )
            return

        found = await fheta._api(
            "GET",
            "search",
            params={
                "query": query,
                "userbot": "heroku",
                "official_only": str(
                    fheta.config.get("only_official_developers", False)
                ).lower(),
            },
        )
        mods = []
        if isinstance(found, dict):
            mods = [
                item
                | {
                    "kind": "collection",
                    "banner": item.get("avatar"),
                    "install": f"https://api.fixyres.com/v1/collections/{item['id']}",
                }
                for item in found.get("collections", [])
            ] + [
                item
                | {
                    "install": item.get("install_url", ""),
                    "kind": "module",
                }
                for item in found.get("results", [])
            ]

        if not mods:
            await event.answer(
                [
                    event.builder.article(
                        title=fheta._s("retry"),
                        text=fheta._s("notfound", query=query),
                        description=fheta._s("retry"),
                    )
                ]
            )
            return

        results = []
        for idx, mod in enumerate(mods[:50]):
            stats = {"likes": mod.get("likes", 0), "dislikes": mod.get("dislikes", 0)}
            install = mod.get("install", "")
            text = fheta._fmt(mod, query, idx + 1, len(mods))
            buttons = fheta._mk_btns(install, stats, idx, mods, query)
            desc = fheta._localise(mod.get("description", ""))

            results.append(
                event.builder.article(
                    title=_e(mod.get("name", "")),
                    text=text,
                    parse_mode="html",
                    buttons=buttons,
                    description=_e(str(desc))[:100],
                )
            )

        await event.answer(results)

    kernel.register_inline_handler("fheta", fheta_inline)

    @kernel.register.uninstall()
    async def cleanup_fheta(kernel):
        await fheta.on_unload()
