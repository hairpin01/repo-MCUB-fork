# name: OpenAgent
# version: 1.0.0
# requires: aiohttp, PyYAML
# scop: inline
# CubKit build info:
# CubKit source sha256: c9f849153fcbd04d3a02933eb5905b82186ae9931be9f99ddfb86bf2dde71788
# CubKit payload sha256: 1e4b38e88ecb4e7eb9cc65c98e3b6206743329923bc88d63561c4dded03390d3
# CubKit signature: d33cfb6a41a9c7f74ff2b78a9f42d9760befa5e17ad822d1ed5bf78904e1c94a
# CubKit signature algorithm: sha256(cubkit-sign-v1 + module id + source sha256 + payload sha256)
# CubKit source map:
# - generated line 1546 -> OpenAgentMain.py:1
# - bundled files are extracted from the CubKit payload at import time:
#   - Locales/en.yaml -> en.yaml:1 (lines: 113, sha256: 662f33fdd715fdf74f5cb3be968d9688234ce90d7eab1df3e767ec84501523a4)
#   - Locales/ru.yaml -> ru.yaml:1 (lines: 113, sha256: e8f4aa48a8a5a49f39a0035c9db079c4b0b8b21f3f155ea4f5cf396a4d0c4b1b)
#   - Locales/uk.yaml -> uk.yaml:1 (lines: 113, sha256: 06d51f73ce079ac6426d5da001a8d27662020e0880a807a31031d6e8e49402c9)
#   - OpenAgentLib/Containers/__init__.py -> __init__.py:1 (lines: 38, sha256: 7c2afb4b276f291fdd68bdc02a7c8e6ee249e482d81125c75ff1bc8abd4ca886)
#   - OpenAgentLib/Containers/droidspaces.py -> droidspaces.py:1 (lines: 70, sha256: fdba6fb801bd2c3ec0764fc97a3ae73e97f2b3793361e4d9ae00b6d9d133dfaf)
#   - OpenAgentLib/Format/RichBoby.py -> RichBoby.py:1 (lines: 180, sha256: e81b9d4982f5f7b6c731e69ce4da3c2724c2efe588d19a9ae20e730295354303)
#   - OpenAgentLib/Format/TextRender.py -> TextRender.py:1 (lines: 865, sha256: f641b870e2bd160a614be5813b4eca9bf95c2fd31961f28da95ec2cde6d724e6)
#   - OpenAgentLib/Skills/__init__.py -> __init__.py:1 (lines: 85, sha256: 6003cbc7791e76e09b85d57b77831eb79b31824a310faa4e791ee8c855bb9c95)
#   - OpenAgentLib/Tools/Builtin/__init__.py -> __init__.py:1 (lines: 1, sha256: 5384bfdb2df380b6557cc7a71d16891415bccaa87699406e236f752c6415389f)
#   - OpenAgentLib/Tools/Builtin/context_manager.py -> context_manager.py:1 (lines: 323, sha256: 99955d5d95c2e87ca39eca6adcbc570573a1171a0628708702dcaeade452c949)
#   - OpenAgentLib/Tools/Builtin/diff.py -> diff.py:1 (lines: 37, sha256: e436d74075d4c9c16749d70a0d5121216080aa2eb199af363d906c888a2475d9)
#   - OpenAgentLib/Tools/Builtin/edit.py -> edit.py:1 (lines: 74, sha256: 30cb0ece0c2bbd1d905841ab9a2a961ea28a734a9502636d305d052ccbf2f902)
#   - OpenAgentLib/Tools/Builtin/get_reply_media.py -> get_reply_media.py:1 (lines: 131, sha256: 878e0f378f5eebba75b60484ee8e332a21b8beac1f6ded1d0aee747482b9f909)
#   - OpenAgentLib/Tools/Builtin/get_reply_message.py -> get_reply_message.py:1 (lines: 113, sha256: e5b5824827934752c27d854300cbc9ed53db86d944aee0d39f7d8bb050c5ee85)
#   - OpenAgentLib/Tools/Builtin/help_tool.py -> help_tool.py:1 (lines: 77, sha256: f77fbb84208280d147f3bf70bda7d4d147cbe767a2d49b549985c1d9b59e33f5)
#   - OpenAgentLib/Tools/Builtin/load_skill.py -> load_skill.py:1 (lines: 70, sha256: cb8bd0c089914e62a3f368463d6864fbede0231186df6f01414539fafd8ba994)
#   - OpenAgentLib/Tools/Builtin/python_telegram_exec.py -> python_telegram_exec.py:1 (lines: 141, sha256: 3fd3d95cfb645102d83673acb3f04cb2e8a6e4cfe6b26c5a3c421f3a40ef0acd)
#   - OpenAgentLib/Tools/Builtin/read_file.py -> read_file.py:1 (lines: 35, sha256: cf03fe946fadc1e8e3417294b32b8375e4fca7a9bc2a4697111a854039930698)
#   - OpenAgentLib/Tools/Builtin/recall.py -> recall.py:1 (lines: 158, sha256: 05b630bc9e1baceb6b7cca61c77e22c4c9714d5fb43142c1733a170872173cc1)
#   - OpenAgentLib/Tools/Builtin/remember.py -> remember.py:1 (lines: 89, sha256: e8f484ffb831c4ba3391b58e0e70c0f5eb3a1f4c972c9f4ebb71a58d4575f902)
#   - OpenAgentLib/Tools/Builtin/run_python.py -> run_python.py:1 (lines: 65, sha256: 445bf34e5fd77fa952375439d03c051a71d5e6aa3f2d68d0f3ebf86c1a3248b8)
#   - OpenAgentLib/Tools/Builtin/shell.py -> shell.py:1 (lines: 63, sha256: 45a05a7f737e01821ccebf9599935999434bc0466459926af24c87906e53aa89)
#   - OpenAgentLib/Tools/Builtin/tg_get_messages.py -> tg_get_messages.py:1 (lines: 86, sha256: 51a50c60c107b890e1646c7457cc7ac56dc6361ce76d65be654d5d9c5b31ea48)
#   - OpenAgentLib/Tools/Builtin/tg_search_messages.py -> tg_search_messages.py:1 (lines: 106, sha256: 27289605abb5d66ec36260de8eeff7eba068482aab81216c896fa0b6e201d667)
#   - OpenAgentLib/Tools/Builtin/thinking.py -> thinking.py:1 (lines: 78, sha256: f208b9cb11d9688f2d6eeaaf211b95b8e7bc27326c9321df3a6fb88b05e2ec3e)
#   - OpenAgentLib/Tools/Builtin/time_now.py -> time_now.py:1 (lines: 23, sha256: ce0868daf1ec19066eca1177783a39c81b7d63149919ccd44a1428371d0a5876)
#   - OpenAgentLib/Tools/Builtin/todo.py -> todo.py:1 (lines: 92, sha256: 51d0207af233279b475789b02b16bcf58dd2018232a2806afbcd2477db653cce)
#   - OpenAgentLib/Tools/Builtin/web_fetch.py -> web_fetch.py:1 (lines: 99, sha256: 1d69a03b783e08c6f9edad7690e3f4886252c36b6f546c6c81e8ed898df693ff)
#   - OpenAgentLib/Tools/Builtin/web_search.py -> web_search.py:1 (lines: 138, sha256: 1e9465f1955446be1190f4555bbfd5eee5c4720bc1a7463b0a00cb02042ebaee)
#   - OpenAgentLib/Tools/Builtin/write.py -> write.py:1 (lines: 45, sha256: 69327edfb2a38bf3c7a9a5baeed217fc705231c87523abd484bce50be9f1b83f)
#   - OpenAgentLib/Tools/Custom/__init__.py -> __init__.py:1 (lines: 1, sha256: 5384bfdb2df380b6557cc7a71d16891415bccaa87699406e236f752c6415389f)
#   - OpenAgentLib/Tools/Custom/_example.py -> _example.py:1 (lines: 24, sha256: 9cb9290290d317a0028e05cb6f2c654f751817751fc9a4d52a25fc2711f69ed6)
#   - OpenAgentLib/Tools/__init__.py -> __init__.py:1 (lines: 23, sha256: dc1c72a5826c58b4dc905ba3cbd3e46dee8d96895e251b190e3106a74ab85c57)
#   - OpenAgentLib/Tools/checks.py -> checks.py:1 (lines: 142, sha256: deb8f3dd5c89af97614fe671792c58f785a0ab6f34535a7e85dc8009112fd3cc)
#   - OpenAgentLib/Tools/core.py -> core.py:1 (lines: 416, sha256: 0ffc5f617111c0bbed242e58094d95985fea9d9aa5490d29d239e3aaeda9a719)
#   - OpenAgentLib/Tools/workspace.py -> workspace.py:1 (lines: 51, sha256: 94718847bc2521cd5a4cf047b6b12021ceabf7131714d3ec30897528c5e9af34)
#   - OpenAgentLib/context.py -> context.py:1 (lines: 280, sha256: 56a5cde2ca16cd130840ae5a04e88f1268fdf553c716e44585dce4d8a7e886c6)
#   - OpenAgentLib/harness.py -> harness.py:1 (lines: 611, sha256: cfa17df9095e0a76bb197415c3a4028a2a77a49cf601199a21f26647b4e7ae22)
#   - OpenAgentLib/profiles.py -> profiles.py:1 (lines: 276, sha256: 34981ba78a702b43d64bceec794ef9fe8d7e9a0e55b736fd55f4da667195ac59)
#   - OpenAgentLib/providers/__init__.py -> __init__.py:1 (lines: 5, sha256: ab0ca84f83bd391a270d95f8ea007ed9a2265594cad8d2e02b2d9626c9234ff1)
#   - OpenAgentLib/providers/openai.py -> openai.py:1 (lines: 427, sha256: e8a2523e29a2f6932997acd1fc7094591f222fcff003a4e90bbfc9103393c155)
#   - OpenAgentLib/reply_context.py -> reply_context.py:1 (lines: 45, sha256: 3e3fd2b5bdbc6cffe461372da73e6c1c9c48443c10d07acd456d8e2d140b90b1)
#   - OpenAgentLib/review.py -> review.py:1 (lines: 127, sha256: 731a707bad6d4371aad552ba3835bfb04c53f7d31e9a5af7bc3ebd2302f999eb)
#   - Settings.py -> Settings.py:1 (lines: 313, sha256: 043c9831c0450a96407fb197fc4596ad619e263079805bf75d72f85681b5effe)

from __future__ import annotations
# Generated by CubKit. Do not edit this header by hand.
# CubKit repository: https://github.com/hairpin01/CubKit
# CubKit build notes:
# - Metadata comments above were generated/normalized from cubkit.toml and entrypoint code.
# - Bundled helper files are stored below as a base85-encoded zip payload.
# - On import, CubKit verifies the payload SHA256 and extracts it into CUBKIT_CACHE_DIR or ~/.cache/cubkit.
# - CubKit import-debug comments below explain sys.path/package wiring for private relative imports.
# - Vendored libraries declared in [libs] are exposed as `cubkit.lib.<name>`.
# - `load_strings()` returns project locales in MCUB's native class-level format.
# - Plugin resources and metadata are exposed through `from cubkit import ...`.
__cubkit_module_id__ = 'openagent'
__cubkit_package_dirs__ = ('OpenAgentLib',)
__cubkit_lib_dir__ = '_cubkit_lib'
__cubkit_assets_dir__ = None
__cubkit_locales__ = {'en': {'usage': 'Usage: {mention} agent [--deep | --direct] <prompt> | {mention} agent models | {mention} agent reset | {mention} agent profile [profile]', 'thinking_prepare': 'Preparing the request…', 'thinking_sending': 'Sending the request to the provider…', 'thinking_waiting': 'Request sent. Waiting for the provider…', 'thinking_streaming': 'Receiving the answer…', 'thinking_tool_start': 'Running tool {tool}…', 'thinking_tool_done': 'Processing the result of {tool}…', 'thinking_finalizing': 'Finalizing the answer…', 'quick_reasoning_mode': 'Mode', 'quick_stream': 'Stream', 'quick_context_enabled': 'Context', 'quick_use_tools': 'Tools', 'quick_save_error': 'Could not save this setting.', 'thinking': 'Thinking...', 'todo_title': 'Plan', 'thinking_title': 'Thinking', 'models_title': 'Available models:', 'prompt': 'Prompt', 'tool_calls_title': 'Tool calls', 'tool_info_title': 'Help', 'tool_in': 'In', 'tool_out': 'Out', 'tool_time': 'Time', 'tool_ok': 'OK', 'tool_failed': 'Failed', 'models_empty': 'The provider returned no models.', 'status_done': 'Done', 'status_error': 'Error', 'status_cancelled': 'Cancelled', 'cancelled_body': 'Generation stopped.', 'cancelling': 'Stopping...', 'already_finished': 'This request has already finished.', 'btn_cancel': 'Cancel', 'btn_supplement': 'Add', 'btn_copy_prompt': 'Copy command', 'btn_copy': 'Copy', 'btn_back': 'Back', 'btn_again': 'Again', 'btn_next': 'Next', 'repeat_empty': 'There is no request to repeat.', 'history_title': 'History', 'history_first': 'This is the oldest saved message.', 'history_last': 'This is the latest message.', 'models_first': 'This is the first page of models.', 'models_last': 'This is the last page of models.', 'model_changed': 'Model changed: {model}', 'err_context_no_chat': 'Cannot determine chat id for context.', 'err_no_key': 'API key is not set in the active profile. Open the profile menu with the profile command.', 'err_http': 'Provider error {status}: {detail}', 'err_timeout': 'Request timed out.', 'err_network': 'Network error: {error}', 'err_attachment': '⚠️ Could not attach the file “{name}”.', 'err_bad_reply': 'Provider returned an unexpected response.', 'err_tool_limit': 'Tool call limit exceeded.', 'err_unexpected': 'Unexpected error: {error}', 'error_detail_title': 'Provider error details', 'err_config_save': 'Could not save the config: {error}', 'cfg_api_key': 'API key of the LLM provider', 'cfg_models': 'Comma-separated models for quick switching', 'cfg_model': 'Model name', 'cfg_base_url': 'Provider base URL (OpenAI compatible)', 'cfg_temperature': 'Sampling temperature (0 to 2)', 'cfg_timeout': 'Request timeout in seconds', 'cfg_system_prompt': 'System prompt', 'cfg_context_enabled': 'Keep chat history in context', 'cfg_context_size': 'Message pairs kept in context (0 = unlimited)', 'cfg_use_tools': 'Allow the agent to use tools', 'cfg_container_enabled': 'Run shell commands in a container. Other tools run on the host.', 'cfg_container_api': 'Container runtime', 'cfg_container_name': 'Exact name of the running container for shell commands', 'cfg_container_user': 'User inside the container; empty keeps the default user', 'cfg_tool_rules': 'Add tool usage rules to the system prompt', 'cfg_context_window': 'Model context window limit in tokens; older history is trimmed before requests when needed (0 = fallback limit of 16000)', 'cfg_stream': 'Stream the answer while it is being generated', 'context_cleared': 'Context cleared: {count} messages removed.', 'context_empty': 'Context is already empty.', 'review_checking': 'Checking the answer…', 'review_gathering': 'Gathering missing evidence…', 'review_accepted': 'Answer checked against available evidence', 'review_revised': 'Answer revised after verification', 'review_inconclusive': 'Some points could not be verified', 'review_unavailable': 'Answer verification was unavailable', 'reasoning_tokens': 'reasoning', 'err_agent_timeout': 'The agent ran out of time. Some actions may have completed.', 'err_reply_truncated': 'The provider reached its output limit before completing the response.', 'err_filtered_reply': 'The provider filtered the response.', 'cfg_reasoning_mode': 'Final-answer review: direct, auto (tool use and longer answers), or deep (always)', 'cfg_reasoning_profile': 'Provider protocol: auto by API host, off, openai, deepseek, or openrouter', 'cfg_reasoning_effort': 'Provider reasoning effort. Use a level supported by the model.', 'cfg_max_completion_tokens': 'Output token limit per call, including reasoning where applicable (0 = provider default)', 'cfg_agent_timeout': 'Time limit in seconds for one agent run, including tools and review', 'profile_name_label': 'Profile', 'profile_field_api_key': 'API key', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Models', 'profile_field_model': 'Model', 'profile_field_temperature': 'Temperature', 'profile_field_timeout': 'Timeout', 'profile_field_reasoning_profile': 'Protocol', 'profile_field_reasoning_effort': 'Effort', 'profile_field_max_completion_tokens': 'Max tokens', 'btn_profile_delete': '🗑 Delete', 'btn_profile_new': '➕ New', 'profile_switched': 'Profile switched: {name}', 'profile_missing': 'Profile not found: {name}', 'profile_created': 'Profile created: {name}', 'profile_exists': 'Profile already exists: {name}', 'profile_field_set': '{field} updated', 'err_profile_name': "Invalid profile name (1-32 chars: letters, digits, spaces, '.', '_', '-')", 'err_profile_value': 'Invalid value: {error}', 'err_profile_save': 'Could not save the profile: {error}'}, 'ru': {'usage': 'Использование: {mention} agent [--deep | --direct] <запрос> | {mention} agent models | {mention} agent reset | {mention} agent profile [профиль]', 'thinking_prepare': 'Готовлю запрос…', 'thinking_sending': 'Отправляю запрос провайдеру…', 'thinking_waiting': 'Запрос отправлен. Жду ответа провайдера…', 'thinking_streaming': 'Получаю текст ответа…', 'thinking_tool_start': 'Выполняю инструмент {tool}…', 'thinking_tool_done': 'Обрабатываю результат инструмента {tool}…', 'thinking_finalizing': 'Оформляю ответ…', 'quick_reasoning_mode': 'Режим', 'quick_stream': 'Стрим', 'quick_context_enabled': 'Контекст', 'quick_use_tools': 'Инструменты', 'quick_save_error': 'Не удалось сохранить настройку.', 'thinking': 'Думаю...', 'todo_title': 'План', 'thinking_title': 'Думаю', 'models_title': 'Доступные модели:', 'prompt': 'Промпт', 'tool_calls_title': 'Вызовы инструментов', 'tool_info_title': 'Справка', 'tool_in': 'Вход', 'tool_out': 'Выход', 'tool_time': 'Время', 'tool_ok': 'OK', 'tool_failed': 'Ошибка', 'models_empty': 'Провайдер не вернул ни одной модели.', 'status_done': 'Готово', 'status_error': 'Ошибка', 'status_cancelled': 'Остановлено', 'cancelled_body': 'Генерация остановлена.', 'cancelling': 'Останавливаю...', 'already_finished': 'Этот запрос уже завершён.', 'btn_cancel': 'Отмена', 'btn_supplement': 'Дополнить', 'btn_copy_prompt': 'Скопировать команду', 'btn_copy': 'Скопировать', 'btn_back': 'Назад', 'btn_again': 'Повторить', 'btn_next': 'Вперёд', 'repeat_empty': 'Нет запроса для повтора.', 'history_title': 'История', 'history_first': 'Это самое старое сохранённое сообщение.', 'history_last': 'Это последнее сообщение.', 'models_first': 'Это первая страница моделей.', 'models_last': 'Это последняя страница моделей.', 'model_changed': 'Модель изменена: {model}', 'err_context_no_chat': 'Не удалось определить chat_id для контекста.', 'err_no_key': 'API ключ не задан в активном профиле. Откройте меню профилей командой profile.', 'err_http': 'Ошибка провайдера {status}: {detail}', 'err_timeout': 'Время ожидания запроса истекло.', 'err_network': 'Ошибка сети: {error}', 'err_attachment': '⚠️ Не удалось прикрепить файл «{name}».', 'err_bad_reply': 'Провайдер вернул неожиданный ответ.', 'err_tool_limit': 'Превышен лимит вызовов инструментов.', 'err_unexpected': 'Неожиданная ошибка: {error}', 'error_detail_title': 'Детали ошибки провайдера', 'err_config_save': 'Не удалось сохранить конфиг: {error}', 'cfg_api_key': 'API ключ провайдера LLM', 'cfg_models': 'Список моделей для быстрого переключения через запятую', 'cfg_model': 'Название модели', 'cfg_base_url': 'Базовый URL провайдера (OpenAI-совместимый)', 'cfg_temperature': 'Температура генерации (от 0 до 2)', 'cfg_timeout': 'Таймаут запроса в секундах', 'cfg_system_prompt': 'Системный промпт', 'cfg_context_enabled': 'Хранить историю чата в контексте', 'cfg_context_size': 'Сколько пар сообщений хранить в контексте (0 = без лимита)', 'cfg_use_tools': 'Разрешить агенту использовать инструменты', 'cfg_container_enabled': 'Выполнять команды shell в контейнере. Остальные инструменты работают на хосте.', 'cfg_container_api': 'Система управления контейнерами', 'cfg_container_name': 'Точное имя запущенного контейнера для shell', 'cfg_container_user': 'Пользователь внутри контейнера; пустое значение оставляет пользователя по умолчанию', 'cfg_tool_rules': 'Добавлять правила использования инструментов в системный промпт', 'cfg_context_window': 'Лимит окна контекста модели в токенах; перед запросом старая история сокращается при необходимости (0 = резервный лимит 16000)', 'cfg_stream': 'Показывать ответ по мере генерации (стриминг)', 'context_cleared': 'Контекст очищен: удалено {count} сообщений.', 'context_empty': 'Контекст уже пуст.', 'review_checking': 'Проверяю ответ…', 'review_gathering': 'Уточняю недостающие факты…', 'review_accepted': 'Ответ сверен с доступными данными', 'review_revised': 'Ответ уточнён после проверки', 'review_inconclusive': 'Часть сведений проверить не удалось', 'review_unavailable': 'Проверка ответа недоступна', 'reasoning_tokens': 'рассуждение', 'err_agent_timeout': 'Время работы агента истекло. Часть действий могла выполниться.', 'err_reply_truncated': 'Провайдер исчерпал лимит токенов до завершения ответа.', 'err_filtered_reply': 'Провайдер отфильтровал ответ.', 'cfg_reasoning_mode': 'Проверка ответа: direct, auto (инструменты и длинные ответы) или deep (всегда)', 'cfg_reasoning_profile': 'Протокол провайдера: auto по адресу API, off, openai, deepseek или openrouter', 'cfg_reasoning_effort': 'Глубина рассуждения у провайдера. Выберите уровень, который поддерживает модель.', 'cfg_max_completion_tokens': 'Лимит токенов на ответ API, включая рассуждения, если применимо (0 = по умолчанию)', 'cfg_agent_timeout': 'Лимит времени работы агента в секундах, включая инструменты и проверку', 'profile_name_label': 'Профиль', 'profile_field_api_key': 'API ключ', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Модели', 'profile_field_model': 'Модель', 'profile_field_temperature': 'Температура', 'profile_field_timeout': 'Таймаут', 'profile_field_reasoning_profile': 'Протокол', 'profile_field_reasoning_effort': 'Усилие', 'profile_field_max_completion_tokens': 'Макс. токенов', 'btn_profile_delete': '🗑 Удалить', 'btn_profile_new': '➕ Новый', 'profile_switched': 'Профиль переключён: {name}', 'profile_missing': 'Профиль не найден: {name}', 'profile_created': 'Профиль создан: {name}', 'profile_exists': 'Профиль уже существует: {name}', 'profile_field_set': '{field} обновлён', 'err_profile_name': 'Недопустимое имя профиля (1–32 символа: буквы, цифры, пробелы, «.», «_», «-»)', 'err_profile_value': 'Недопустимое значение: {error}', 'err_profile_save': 'Не удалось сохранить профиль: {error}'}, 'uk': {'usage': 'Використання: {mention} agent [--deep | --direct] <запит> | {mention} agent models | {mention} agent reset | {mention} agent profile [профіль]', 'thinking_prepare': 'Готую запит…', 'thinking_sending': 'Надсилаю запит провайдеру…', 'thinking_waiting': 'Запит надіслано. Чекаю на відповідь провайдера…', 'thinking_streaming': 'Отримую текст відповіді…', 'thinking_tool_start': 'Виконую інструмент {tool}…', 'thinking_tool_done': 'Обробляю результат інструмента {tool}…', 'thinking_finalizing': 'Оформлюю відповідь…', 'quick_reasoning_mode': 'Режим', 'quick_stream': 'Стрим', 'quick_context_enabled': 'Контекст', 'quick_use_tools': 'Інструменти', 'quick_save_error': 'Не вдалося зберегти налаштування.', 'thinking': 'Думаю...', 'todo_title': 'План', 'thinking_title': 'Думаю', 'models_title': 'Доступні моделі:', 'prompt': 'Промпт', 'tool_calls_title': 'Виклики інструментів', 'tool_info_title': 'Довідка', 'tool_in': 'Вхід', 'tool_out': 'Вихід', 'tool_time': 'Час', 'tool_ok': 'OK', 'tool_failed': 'Помилка', 'models_empty': 'Провайдер не повернув жодної моделі.', 'status_done': 'Готово', 'status_error': 'Помилка', 'status_cancelled': 'Зупинено', 'cancelled_body': 'Генерацію зупинено.', 'cancelling': 'Зупиняю...', 'already_finished': 'Цей запит уже завершено.', 'btn_cancel': 'Скасувати', 'btn_supplement': 'Доповнити', 'btn_copy_prompt': 'Скопіювати команду', 'btn_copy': 'Скопіювати', 'btn_back': 'Назад', 'btn_again': 'Повторити', 'btn_next': 'Далі', 'repeat_empty': 'Немає запиту для повтору.', 'history_title': 'Історія', 'history_first': 'Це найстаріше збережене повідомлення.', 'history_last': 'Це останнє повідомлення.', 'models_first': 'Це перша сторінка моделей.', 'models_last': 'Це остання сторінка моделей.', 'model_changed': 'Модель змінено: {model}', 'err_context_no_chat': 'Не вдалося визначити chat_id для контексту.', 'err_no_key': 'API ключ не задано в активному профілі. Відкрийте меню профілів командою profile.', 'err_http': 'Помилка провайдера {status}: {detail}', 'err_timeout': 'Час очікування запиту вичерпано.', 'err_network': 'Помилка мережі: {error}', 'err_attachment': '⚠️ Не вдалося прикріпити файл «{name}».', 'err_bad_reply': 'Провайдер повернув неочікувану відповідь.', 'err_tool_limit': 'Перевищено ліміт викликів інструментів.', 'err_unexpected': 'Неочікувана помилка: {error}', 'error_detail_title': 'Деталі помилки провайдера', 'err_config_save': 'Не вдалося зберегти конфіг: {error}', 'cfg_api_key': 'API ключ провайдера LLM', 'cfg_models': 'Список моделей для швидкого перемикання через кому', 'cfg_model': 'Назва моделі', 'cfg_base_url': 'Базовий URL провайдера (сумісний з OpenAI)', 'cfg_temperature': 'Температура генерації (від 0 до 2)', 'cfg_timeout': 'Таймаут запиту в секундах', 'cfg_system_prompt': 'Системний промпт', 'cfg_context_enabled': 'Зберігати історію чату в контексті', 'cfg_context_size': 'Скільки пар повідомлень зберігати в контексті (0 = без ліміту)', 'cfg_use_tools': 'Дозволити агенту використовувати інструменти', 'cfg_container_enabled': 'Виконувати команди shell у контейнері. Інші інструменти працюють на хості.', 'cfg_container_api': 'Система керування контейнерами', 'cfg_container_name': 'Точна назва запущеного контейнера для shell', 'cfg_container_user': 'Користувач усередині контейнера; порожнє значення залишає користувача за замовчуванням', 'cfg_tool_rules': 'Додавати правила використання інструментів у системний промпт', 'cfg_context_window': 'Ліміт контекстного вікна моделі в токенах; перед запитом стара історія скорочується за потреби (0 = резервний ліміт 16000)', 'cfg_stream': 'Показувати відповідь під час генерації (стрімінг)', 'context_cleared': 'Контекст очищено: видалено {count} повідомлень.', 'context_empty': 'Контекст уже порожній.', 'review_checking': 'Перевіряю відповідь…', 'review_gathering': 'Уточнюю відсутні факти…', 'review_accepted': 'Відповідь звірено з доступними даними', 'review_revised': 'Відповідь уточнено після перевірки', 'review_inconclusive': 'Деякі відомості перевірити не вдалося', 'review_unavailable': 'Перевірка відповіді недоступна', 'reasoning_tokens': 'міркування', 'err_agent_timeout': 'Час роботи агента вичерпано. Деякі дії могли виконатися.', 'err_reply_truncated': 'Провайдер вичерпав ліміт токенів до завершення відповіді.', 'err_filtered_reply': 'Провайдер відфільтрував відповідь.', 'cfg_reasoning_mode': 'Перевірка відповіді: direct, auto (інструменти й довгі відповіді) або deep (завжди)', 'cfg_reasoning_profile': 'Протокол провайдера: auto за адресою API, off, openai, deepseek або openrouter', 'cfg_reasoning_effort': 'Глибина міркування у провайдера. Оберіть рівень, який підтримує модель.', 'cfg_max_completion_tokens': 'Ліміт токенів на відповідь API, включно з міркуваннями, якщо застосовно (0 = типове значення)', 'cfg_agent_timeout': 'Ліміт часу роботи агента в секундах, включно з інструментами й перевіркою', 'profile_name_label': 'Профіль', 'profile_field_api_key': 'API ключ', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Моделі', 'profile_field_model': 'Модель', 'profile_field_temperature': 'Температура', 'profile_field_timeout': 'Таймаут', 'profile_field_reasoning_profile': 'Протокол', 'profile_field_reasoning_effort': 'Зусилля', 'profile_field_max_completion_tokens': 'Макс. токенів', 'btn_profile_delete': '🗑 Видалити', 'btn_profile_new': '➕ Новий', 'profile_switched': 'Профіль перемкнено: {name}', 'profile_missing': 'Профіль не знайдено: {name}', 'profile_created': 'Профіль створено: {name}', 'profile_exists': 'Профіль уже існує: {name}', 'profile_field_set': '{field} оновлено', 'err_profile_name': "Неприпустиме ім'я профілю (1–32 символи: літери, цифри, пробіли, «.», «_», «-»)", 'err_profile_value': 'Неприпустиме значення: {error}', 'err_profile_save': 'Не вдалося зберегти профіль: {error}'}}
__cubkit_metadata__ = {'id': 'openagent', 'name': 'OpenAgent', 'version': '1.0.0', 'author': 'unknown', 'description': '', 'requires': ('aiohttp', 'PyYAML'), 'banner_url': None, 'scop': 'inline'}
__cubkit_bundle_sha256__ = '1e4b38e88ecb4e7eb9cc65c98e3b6206743329923bc88d63561c4dded03390d3'
__cubkit_bundle_b85__ = """
P)h>@6aWAK2mk;8Apisa^Jd)#004v(000jF002yHV_|G%b1!9XE_q>XY<*bUZX7ofeb-kIda(>h13L@sL$V2=_>whZ$3bi(4?!^C
bXU(1>LEK#_KYTqfc(K?9~J=?o6FOF!+wu{Ao+xxDqgy0G+IEIZWgPGWbxFgY7Jg5=|gq;E<SJ8WP@?`R$*v^`sU)IChF7=3NNOo
DtxQ{*7a`Pg-;+nRA0NAT7P7sCr{ys9IhJElKLjSe0zElR>oc#yPS7Db-L%xeJO8{sjwpW`feZ}-
v9XDiLxhK;|b+A@olQAf|DT@*_fL8ebcQrA)0=b)Zr}5)Ynn28rT0HYae>j>ug_<+2qBw_1i=3;9Lt6-
3L}5tQBPl)eZmN9?`CyjWKW)c|V@a4{cDcIcnG#t6TGZ+|~0kINa8EgQ>3O*uQtYkvU%<3|`@pC*$!rtn!k@m9v4a!<?*Mv{YmMN
t9%T!INy?W9ltGi$lGkIrY8k#b{`2WgS8eF}7zsf*&~Sv++3WBE8OLEO)h=2NPO}ORMcPWJ#P2PER5x%f#hIo0d17!203oNyKxEF
<y89#J$q(#Ej3NM3knDZN^Rfo!YL*F@9mw$PMiG^^lzgvlef7WQ{9U_&kjoY)-
=YTwcoV3H#c~u|^yM17YYbaRAd{5FCIj3_hdgDIP_ZqyCJaMOtZFQJXF?zn`8I@qFQGUive#)N4*&<%8=ws%J$jWgd(3CFvG;sdo
%T<5%MSEnja=$(8mh>8Pv&vqi9JM`b%v=!dRriRptcv96P<>vr>Ue@`${m0Pd1oy@0+C|Kx<1O6!<QJ|MvuI!SZQDlK*NWKs_gL+
7Z=>_zpa1O+L!Y)w@`^OQ3>vtnE;&_~BOz%Su2L3oDU0Vz7AO~u-MwWvdC%#&J$D-
ANEk@mhlVjdRraI^`T@;`si=)o()t^@@ZI^PJ%o0e6Jid|n+tU-Etk8pXY!KpAa+=o^s0UjT8wO=+Vb`QSi^edzB98UtmoF6FVzi
l+VPGSNRl#g1SC5%`-I2{4E%gLA8PwK<)t)p#BdxOvp^Hf$(@D}p-
NdxG#fh+4WMMiIXKu{qTqRgiE6DP`DQsPTCCHICl@jhop2?36L07AU<M;pm?f3uvLya^TXVbM|$M1jq&yCe<0>A&9mRaZ;l-
;$v>D~(!XsZU`w?n1I2vwqU)>ASSifPT-gejvbktn*Zh-%8w8NG0KFuFW)CfCnns76xWk7=Cs1sjc7N*y>>0r-
|!VX{QkEa$p22dDrxS^MS7SA`LyYT|YFjqASf+&gIAdg@LXaZ-zv2STcqREc6(kj-I_@`Xk*8~S#7FqWxzU%gakjJ?YjjI9prh{E
zPS_M!B6XqZ-%p1M#S}DP!Se-p$?)V@Z97Px;jCxN9OYNhk-+8zhdGC#kRhP;atK2QnpK~84S(kW)-
B!73Pi?&UUfO_2E?@!>2twY4i3RWdV?a%?Lv=dBwCZ2Bt=q<Il~xZY#k4d#eq0ZvOZ{Y*=!q0c0Z^He)$^iS6<s7deD=|g>Y?sp>
aU#VOx$-
2*reV>#;hMqzSmKW@0ttaHHbwnKBKEoEm~0(^z3i&&>2qIOGgcDV?E%KVI37dQc_G1QR*V$*3@Y3=GZb}fitxqTJo{l#U62x`w($
%Y5o0IzcsdY+mWf$#YJ&SdgfDiMb>{LMW`RKffahQW`<i3&RlwFueK|Ytrf0_C}=<;TvwA%gzoWQA3b`MFmcd9PI^#yVvgf&c&x&
4UdARv8jy61swI2{Oj=A;BsZ1Aect9W$j!ytZDM1R@t^8;wl!ndAyZIAiQgF7qEb<n+RZ2F^{`=1noG?PjH;jIceOULJtt-eG%iy
MT~){*ImKl>yR629&3y-
QU6;Nz+ZSVg_^E9YDBYl%stuNJOeL*Zu`w1AsM^6Bq1iVMnC_ghxWB4U?t+pr$2%Dgw(MkFaJq!rqH~*Qv1R^%h**MM5v8KX3@{<
Mw}lmY6fCAV&NocYl<bu2JL;BN>m3@!jZ|)Qf1y+-DS-
2U^sID9&E;Naj4Fx%85|ehJ1h{fnXsJPO+KckWfGMaaiy`$?)lEMhn9@>JD*bW?RBBYYa=9N{E$9ZdO#ANrOalW)v9&qruqaq|L|
N%^#pOB>2|Ak{^8*|skNDwCWwNo9Lkj}u-GXsnM{vx*EIM+#nR?n9DAZGS%rl?VwD+aT!I?JEbMn1X-
>ttnR>_jS1oNoG~B5}$jq^mAW2<K5nAi(d5*rbBVb;~Tat0QtB$h-
)N&4%0+QvUeq4Dgjkv}~0dUD_BUDswDN$;Q*B$)fZDhbyTZP*3y_AtT*y+l#-
tZm8YXonk*h}?5AHAT|A+YeY%p$wm`fmSns4!_VSOcxap+@OzgwOra={$Qlx!;Vu9Y=Q*_hRJu!*yTb9_R_;?$<3CdL}P-
_I?j4Ug_&ppW>HUw!#TP22l9p*Ps5Wp2}!n!*ZgXzW?Q4>I=TBERG$Y5JtKvHHu=VJt`+cpXf4aHmEsAlq(!I>^UxyLshy)k@XYJ
QjyZcp+O81zJFkIBZFHtbakwg%ve(-
%D*2ry2ZCu{_c^E=IrssUq0Xlu*V7r7&6_11I!X6d9Hk?E5h@^>;Zn}{B!Z(;l6h`9j5Nnc<=M31p40gzQCr~{RvP@0|XQR000O8
001EXoggIaxC#IO#U20v4*&oFOmAahY-MvVa&<0wVQp-cS>0|M#}&TUQw($^1G1o`KrfWGKrVy2NKv3yK|rj?p|sF)m)%`jR#X8J
WkoS0m{8p|K^j|jjJ6j+0g4taiXth%Pq6z6eu4H8dVXeRXMZR-Fkn)<bIzPOKi~PzuoF2Oa!o8I-
=zo1Z8A%4($nM$J_kuZnI@xTxF&X6(vRK1-xILbkHr`F?>D4ui$4qa;)b#we<^+iLjB}6-
A`ue!EfMIQK%I(q!(4Z2xTPWis$VxXu6&hUns4Q!5A>^%f*Fw)AhGpf1}n8W!nkK{AaMDOJ?7sPlavF`~81eB9ZhP@QETXKmgbDN
vKy46a0nzaGhKx!*oAA%<I~A+*s-Q))t)Eij!e7T@lIOlgspwUkyN4H|bYwkn{`2#-VgtYKwCU&S83-
^ubinFighjLE6nJ&CAC@;DHh+j8VZ~(i4twGUd~b;0q|ggC!HR6O`?u%wC0>M&Og9UnCcFv<on!3mOM(&OXRrfgXqu+JR<OsE1Qm
ZP0Xm$8*0jad`|!+6NgG6>~n4`cucPZ`HstQQ)I6CKiglge~5}rW3t{y@#(}p%wP4df><MQCyS0v+l_TuK6B3GtIoJS9T&v=Z~mH
$|p)s%y!O0S(9NHgt+v1G8C}t5<GQ-
S&^O!D6m<2M9zc40?|_eU;3;OcE5(54_7j`pqjtZPT=8{6?_vkf?Djxp5%nMK~;93^eZE_xWIL1y&`M6u;3Q#KLImg<qY!=)Q#2_
7ohH1ZAzGPGHU{P+Qq#g3F?k#>%xp8tVmC)!ws*Lr0X{=(_fkT7$<$Rf>j=&HR@T=(V3fj9J?*GKc?Lz?dj!P@bvTFs=u0!t77{i
{RYgt;LVgnBph-lJEc{H7!~l!fGTo|IgL+7g1j`vK;>Kpae)$xJCP}o42x#wok@(GE$U_6@$1qv#vWjy&`t_JP>)$tTMrsLybZo0
*hs&Igz5<nZ9%rbVuVeB=~awSBQ9b}F~@_VY3yK0y3r<E^dCG8R<sR|;Fq`PrYll{==e=~22i)SupayBL>gr$YzV)KI_<V65$shu
YEa^uQ1U^0r<P^nD{vRC8|hea^^7S!@gM-Mnc!RrUb61gx41<6Wc?*Sb~YSN!E?&!E@6;mk`I7ENe5c-
xMwH`4M;k1mQ2qPrgDx#pua>U6Le0k7^AZ3MsX1CWM%Ok1%~(SW$&AA7{w+Kh$DSUKtLD@Bpq>>!xsz%WdT2ie;4T!iUM?WYirN3
HKT>F9P<V<eK=2Al~BPh_6zyCClsnN)P0Rk$Vz6ITxUw|vH;-
!gEiIan~uN13HyUyfJrifXmA2j5+a?!^?Qp8P?M$;_yH=2=Rh~65@C(1c}hQAUvnEKyyJWap%CL1pn6MUc6|E#&u|qGl=N7E4CNo
54e&<5=NRO$95HkgVKX0ayr5zlbF;vWgaX>9g_Vd<R&5YuDLSQW+Kl6N0gWp8h}dO_+5@*WWDJO^{Du&0&{?4{x(Pe*r3zNBR0tz
-%n+TB%(Q!Cyd8vFMQcC+8O;bbChS!EI&tjOHx+uk|NiBFN3cs(#BQnMkIA-M6*2G+p6y1w`)SvAT5|8*jWS~0X#k~Yd-FO%p&1N
wC&e~;ZP65^lbVp{wp`OphuA6Mj6;k!;_d_u6Zlkd?ir@RoKC9Lb^wUlz_~fqpBHVR>H}MhC-
V*r!WzfXW&}hX(I8uJRGAQ_YMSl_QJ$YccDO(=N8eaR)tehNr|nkONL5BYc<?(GVgONe0#gf?jtl5uit_>-
uZh;146KHFFGe?nn`8CjN@s5m*%DGIvuV~n%#@U)1iW<J0q)odY4sVcCZ+^N{qYYEs?WCcd0YCQes-VEGQi+d!9b#*+&$JCL${G3
R3%S7KVtEz<Mhc?)C7mju>%O_5;gHvbjeJ7td(VT{3DrywDGW_hYhGAk)jf$^wT3&5bZ=@P_9?&Dxc`exV4ES3RUp$f97*#WVOPl
f`*<hn^D5qVP0qCekC&ofaC0#;|+bX+|I5=F-xm<5KF7#*N{Y<7N&BOzVc#jN_dH}#uUO*Vx4^s2S$gER-
ClenXAVOeK?>eGPGTmALvSq=tKa4^Sr`|u2oiWJ7FS-mZ({v(gvX>z8SHNr<fg6gy<thIFS?Nt%QOu=0YDKA~zOuizu6h>}FKdh<
MFeI)iLrYD0x#y3C;p>Qt9_g=UQh<eB0Y5XCT?w5{N1Dlxzgz_Vnf_D=+vL7B_l9pU&`GpCH7(}e?5#Zo5FX3Q1^1p(h5s|-
~rM6D(4crwx)`odgebanT`2S^9{l_{s)Kd0HKg8%SR-gf;)u#M*YBWr8`$doB%Zj{4I+N?{fiKC@QpJV`inTI0eMTYiLud|_|#}z
)NcTYeJd<?I9iVx`CeZk`-
8OkvkafvhXD;}$koHgo?e!053s!Be)T{tJhvF1;*S~g^W14&T6k10@r%c?QaF7WOR?x4I{_oNe6UQh_CgAwQaTGoDPTok+YpyS7T
6?nIjDK}F~QMI1!R5F7I3_1^8xeXjy*7e<lrb##qRov4ki47;-l%W!NO@TVr7f@4T)T$@|SDsLn5K9{)?$~;qdR?|-
JtAx8!ubX&Po@Iz-YyH*8xstAM$-sblt%oBN(v8+iD$^t%si4cY}{^a>2ZB<Xx-~XF0-
M3t2>=jWgTTX_nMpza|Ki+PeyaccOC*&L%=UMoC$mGHqmk>pB~9tc1;!sThd3kpv*gfe;8zK+EB4;ym_tW_E`(S%O2Cv%B)^k4j}
#4^m@P!m=HJ<C=Igq#lFBoRV0_Vcr6Y)e%(<)uVCf4G1IkM^qyU+7Mu{8A?LC0Dzg4#IZ<s6b5bm!>h7Ef&=KlNTG7e@+hC6Y2o&
X;%DdvYCiq5uSvZ|I0M1t3kU6Vw2rpFUHcHZydxC&}B<Pxc2|SI|?G5JGy`oWSE;M#2$Ib946%=)i?P5@a*_C(><dOj5zAS=f6aE
7Z>$uCbc_ihQHU^)EkXJG++8~?FfbXcE;T1Qe*@y{7MXF*d9#)zLnTL$%LKhd+m3B3F>2#U;5cdkz&8Q2o{9C>UW6U<qDLqwTY&n
mh*R|T7#2+cLa<bZ8G3Tba*s_P{%9AIKzN)J731QigP-mp)*omrBuuE~#YI>l;TdHHLCl9!!S>at}U1t0x^Y6&c99rV-
+=9w9VsbSAHJ+o+?H_j*&7!6&y~domu(-
+^v~U?rSH%_CsA#T+5Wp)I6|RqpYd&Q5D#^?lv5M<Hq$cOfWHs~}c^hHFuyn+EN&Ew~+=G=u4)e{Y)&cI3F<SM%^KZ{Y@>=yQ>yF
ffSRxaA|Ke|WH>0NB%$8`|jq95hs_XEVrgH4TYl81;GWnJpMK%Y?#OY3LszISjwhkVPtF|Vlbj4JmEG8ehQ5;oBF;l_<MvBFq4jw
|imz8h~B8gGjr9burQFnD+kEi7hWS5G*<+-
Fw$U}W0kQ;#PUr2jm>7)1i&wlYS@po7_pdJgz4K(l&JPXlS7W9k3W5mH_U8@(A^6>Y&pH|-
8;75%=?!UXam$&Po<8|&ftT6f%Zt+Ye{JaaK+z-
K)%KrmUO9KQH000080000X0Enx=DX|Iw01zJl01p5F08DRVVQgh{FLi4!d0}mAm08_RBgqxM=P63ugpp<tyODCiCXx1Xm5DZrl&j
UsYT9LJ(e8G-
+b}Fa!Z0%sX$0CCVx;{Ub~n=Q#oicWz}Uu?<_WrAVO}74gq)wM?&=?p$PLEbRi{p!^PTVfxE)&Sa#bwGuj64nil@nbJWM*tLEMY)
<NM@vRqQsU7dgJSCt#%)i7%c!sY}@s{}Awx6G%JyQv5!?g$*;<dhkbhQQXq>>(UJ?UIa3fQN{CC;5QssiZ9|BC^Su;C*63Qy!vu+
A=+@fO~+fWwF23)0#f}AtT;#xlM|7t@qYhjV{s_GI(*{d?_tFt>A-EraWA(;@L_Qu9^A!)_&V874)b!hEhkcP&a-
XzB(e)a$7HtYvWS0)ufd#j0K67)A8s&!4O9Lvc~x;*+$(4u1=4D&^WMT0!8h@QE(#6;`RJ&!=x$z0<ohm&vVzEPGq{$-
bm5;4N=^>r35dK0fxEb4uR=)O_sHIF<4aQg5`1!sQublzEl2<tA#y-Qm0&PKmFR}!S+4U{dd=qq!U+gFLF<(aN4x*tcI?d>m?!i-
6oLrD?LWX#H)tijgl&kge$)okuWa9o<g=(IJ!{RCbzJieSthluUfB*MSs=tUFDq^~Opmj+WK9NvA28Og;R2w350Ej1U8e}QOY-
$~e1#hsJqX2P#4y2u0&h7p5sEsa(*RG)%lO8x`?bi4T)OlH<IZ%KewA)pT;L!yUXez4<_ym33RpKq9D?DytBVT|g3T5|=7O9(0lX
gI$p8e~a!pB$sWJT>R=OUZ_0?X-Yxp@Ol!qZ$(iJ2$d4bQ>Grz6Tn|mBNO%n49T(P5<Zo-q#|D?V(EJykFf-Zq!Pe&<pNVw!qc1t
4~(KFyaLLPbS9^E4VUT7wW^5i^cGjIz;S=0{GI3Zr5?bGyKij9Ig>a}fowse)o=j59q>VfAiE~Ia3Ykqx)kHA;N9mz|eAmp?BuH|
%_CNBLRW0%lmxez1u9gIXL+~Bi+hTV52Il`_Rv<E&RdnCu{0c(+`G^ao#;_EP&IXG}Z*lx94iA1j*&!)Xc@p_T%w{~h7^nN6+n&H
K?FhP$d6efe@Fxxg~Jug_Z>`l%7c!L2yw$?31+Xdn9K;^%5n+N>B+V;@Jiwlr+q!neTfe5GgIx|d_916h17=wM5iA@f{P#aDd`N2
+x|Cf|&@pU&j&E7YhAdHk7m?7>sDbvDZ_Jih;8^(ahNRkXRrpL@ATCQsuVy8x)Kl{*b6)Jh9W(os6kzE0Hj4;`yQGp=J1k64C^r1
3p_J-xHGeW;hL+=$@V?tXAkyx|f>b=DU2)C5yJs-D6^N6_*F>#BwPL3D?0$10Zdg{$lK0A;{@c<CKDG?5z{^c`Vg_-
L}(FcKzs{(=S(SyApn{YqHWG-
?gP8Ujt*UX2MtnTnQp=k7^uomSR!2mB#bmgQp+lZo8iEJt>53$P(v<Jqk%LrIgSq~{zu`jVKdhQ6$9+}CifPOF~7!l>pR6(Q+C8K
RW*sRcKqOlCQN9+<ws`ITVvg{2-8}GmQ;Xgw-t;&BhGT4YPG*cdgVgm0t7Vm!D^{l4cdpB09tXXv^A6o7_?k~|kVykd-
x@xgJQSvGIxK7jI6soR=hWRIhRFDS&wN%1o8I;^QFNZ4OZQ!LA6y6*N-<LHbCz}?|8`TeL>|-
+#UsE`au@W%14lCi3MpnaFr=sV<<qiiCBKXQs%5JRJtd>(5M^$Kj`t;AdiK&ITAHCjzrK19S=l}+`LPHNohbwf!OzAcu`=?}dq#o
a@_`)=k9+st%evYRwJ>a4>3#!F-K<mDybyGU_PW<h!PpfaUMA>peEyO)7g`+=jN$=Co9<k5}GL8%&K)K`jiFBT+#E-
oXih(=jtATT|#IO`AXoIQvSc}Vo`X|x^bJ!swF(1dk%fxnv#4o+%1#b^`LQp7|r@3iFt<(i(X4QzBD$4D11_xq6C3iGInh;OW6Fs
d;iGI6zxuNrwR5bv1iweA$G%K?k=Z&HUl_!a%74ZjwYY`J^;3kL4p1B4AOB)2o6a$)N_SiKkJLWoVR4lEPsynA)c2y`?WMCT6=;$
hIB=`zNo$CrbJG<E(BZV>!wlv3Z%j&b)mxw56$l&EGZfTPjs)4}DH?JK;auF3hJexXdGi#L8fmf6AZIQYetH5*2ZueOP5@Z3ridZ
?aD<o?gAZrwl01pPL1JsUD_B;Z^VHgl245)DKR?7c`P)4x7;gU+16W3;zL{J=a$v7$>rY^)wCxne7(`MMdQUqgu3EHkqAvd7Hyk~
ffkT$02L-
lZHZk|D`;Ed$KLA~vGb$=UG`8LaHg)qvTgMm0=KN|E&e1qXIB7*_je3CKrz@R2nLFjrIk!X?z){^S3m=q6_GlZ;8Mw}OE5^xRSJm
kP;vZs^!`l?xW{^)lrD=R9{vvI-&DcYlUD>ZxNln42jh^$k|(8~T@Rl#22Ny@6WE3Ke%GC@^XR!po4mDzf#aG#1@+i!c(-
W=vz&JIa?nc@+;<1<0srCJ=?pe;vkLpd#NJ)lTS9Jtj!jfLinZq(j&E838O+Wc>F-x1ch=|;?n2pZ(2=elk-
C0MpCTdD?nT{iqJtD>u|Tgrgh!~-
Wm=rS(OhfF(4GJb^f1d~?GLrV0FXMf!A8CJjql*)8GFu3iuLuV^3xK1%u3Bx;zP>XVgdQw!ZuTtr4&)R}|4wFL38C+qPri5J5=55
kLfqJGE`J2)sdYP~olZRAsj?>z5i=d{1(?ar7OjKwMglUQa#RRd!6*6T?T|@{6#7L*A3a0YC76on3wiFC13i<qjeKW8#vf*B8KsY
JPH;A`O##1Uls})Iz&=0l}yhV+$71#Dzm#XdoX{J2be27O^1<&Ij3#%RZz$|mpITggH<W+_~L(C&|8F)|7n14xG<OXx!qoR7M-
Ar$;ObVq>Wu?2ynlTaM&>XIWB|8K?)clWy-)O)eD10sFF&!UDxvAB`=K<hM21PAoqv7*-
`wcZwmo)yu>{14<NL%i_YJkJHx)`J)hd8;<bop2yKy?m8D`ms@Gc$>42R5x|kQ<vVSK`kaMkswd7kzVnCLp_j9;zKm$*kgP$YHE0
<OPPZN{k&fX`8BihZ6|Z;g+ft<>OLl8=4>SeD8yCUTPhxZc+U+0Tc6GnN6oS$6ipFqpGk5l*cXEh519#V!Ei|NVh(xwJfeOIyYPf
?OJg~)@^3fr*7q<!i1{0<{|xDY0sRdt+?(X(K&xl7E9+;_hJP(M!qjxavs3Hqg35lF5sKzsaggYNJgmFe=p9z7SzHFRB4>fUQ;(q
tSjHY{TGgXR4bin6K*?^y<xDwhJe}JkBrG6je)ZLO(zU>1(V-?pT-
80MD>0fEEiQBPm$NB(rM0C`OFEUuwp0IT|5myf+=rhAA}P9v`b&0(3?_$-
PaW$XDBmR^stC0W!N%xhzTZiT0HrU9;0bpPQ=nj@Au#Q_G4-WV4Z4eS1F5Psfdz*a$bVtp7Z~TTQ5-net-
At^1Cs9)cE7cyYZvEYFn1u{-AC}hAK=5Qz-mDW2oHk%7(!I0Z>Z=1QY-
O00;m803iSmdKFcr0RRB>0{{Rc0000_aAj^mXJu}5Ole{-
LvL<$VQFq<a&s?VUukY>bYEXCaCx<pOK;mS49D;K6ogMUkof}`$bg{jfL^kqdt8FTP-UtWU{jtR*n+O#eU$u2lkGAL^TC!W@=yLq
Njp10+v*si!?p!8jMfE^L^jA^EO{Yx@(IV$(9^QNqvHndoDEjle)gz4XHDlvsn9Qe*C*4Jr63KV6GEt7dJn6mT$HLt06$3bvB$1~
N1N1>N%|ux=uiXxKvjC|^#+t321)GagX6#N(+YmV-
V(w#e=2zQ9zq;@JQxa_<nYiyUDubohP2JPIifQv9I`B<E&<}|<NovRc7Jo<?(S|safX-
T4Rq1`k@s~4zBWFCty>drQ51X2FtZVi2d)EEzz(!^5S|fKbPg$i!*3CNs5wTw?G@MZLG~X1N4K(MdYm*K;XYC@1Kv1iU0JLwIaN$
YCINIaYEk`FpZ_(LNEwtv8L(X&T22*=W=1DD;JiFLX&Z>1XOg?J<*A5V;l;3w2EH0=;HhBb8$`d4xU7~iE+B^*g7b59N&Qv!ac0)
V7xHmTcZp|wIwBm_zzZwB7L)#*{#^LL4i9C*ozS-FRf%6vO9KQH000080000X00B~dfr$eE000R9044wc08embZb4^dZgfm(VlP8
)ZggR3Ze?<FFJy9WX=HP7VPj=;E^v8`RoiacI1qjJR}g$C<U*GBaS^};irQGDHIkrC`;rX=MjAOxX;RC}#)0d9?~s(Ni@oUTLE>e
2=FFMlsM2aj^1O1^X~=WJceT=%Fe#N~mMdu{lXlI#$%3nP`eKx9$I7%L^DJP0n((b;VltU5zusOiH+LUDtu|yq=)7c>&4ntMm@l>
BrKwo~X8y$GyzJ%_PZok1LwZJ^l(dXX&{q?J52bXqhr(GPh1%_yEDhn3Fe2FwN}`>VTyFaSXxAWQcz6;}K(Z%+<_mJK9mKT~Dinr
GZu2||EB-Mcsx*LK5o2{qoIxsn=mVoEfxyPYwX4101I(1nK9CzF;c9@Ic~CU>pW%jgfgAoa+~|Dab~lOqL%L!Vs6rBnzh`>ub|9?
@>;e_*Y5@;i+SD&ScC2_sunKzQl<p>(u}oX@%I$MPXLQ;f^N(iS0Qt^@gO%1wCv*c?LF8X1c-dtj53rc8+ZyD@E%HJK)?&sCot^-
j#OBD|V4x49*i%x`*~}v?4kvm?`q+=-
q~nlgA30++k|+}o<}DjAKRlk3K^~#hvlqo>^6<Wo)R+0OJ6UUm<>w<{uZ*AWQ&wnT7INdB8jIY=mJEne<7hfunH8gzhQe^s*pkad
>#FmSEmz-fzOC11*2>vS=6Bb3t20~B`jYMDetG-ter%1^l1q5a4VqwIS@@gQ*>o~l{WeSzGO8UGXMR$yb>t&<k{2jn(g9Q)n~oTP
U=6gVG+?ijg(|V~%;+NiCy5goll|aA)Z3(mt9h9=oi5v4|Mlg1y`G*Og?$0FC3o@6TB#qd4j1FHml~Vi*~Tz-Kf$0o*<f!`peR;W
f{!nu&Q`NOeOL0n%z|pD1vbH6Jx4VziG#QOk2K(p8%n6p*if3HYnoy48b{=3&=vXk&;RN&4G^{!&Fkd1?WDbim_gXp_N^BY0(u^o
?gkR7Xi<_wyu1H6g_VQG(<6EJjvN}RBOR*~r4RieG*gN%R24ggf1Bqp7I-
0BN7J!nTvjSb7Q`rdVIP8G>gfdv+n1yFcOB8leOl5c#iz^AW96MhTK@P@k{-
k*ZNEBc`L0p7qW%A+M<o^G{s)=Bp8H&3c^rC($LZDI@(_s~2gPNa@KimYOej{GBw9_!`R9g9Y!b47B%VrxO1~|HGp3Oia^*7qZ9Z
>qZ_W!oI+^?eP)h>@6aWAK2mk;8ApiqjR$#UW001`_0018V002*LWo|)dWo~p#X<{!%Z*py6bT3kAV`xHeVtFobdA(TMa@)ueedk
xqLMbm`laO3_T85;{Ytb85<V$%~NhJ~k4S}IB_TUm=V3{kcDqoP7d_dmvVfli5LQc;NNRWgTCAGDzl1R*@r!S{Z_h3~O8H=J-
qnk=Z5tCV2RGRTTFErP($m_wtjiowM?e9tqR<x7G!jf0DsM@W+J%4@n&WzY4CD*Bv%Xa!59tU>jN1?UMuj_WoA258LpPjw^!~8Tl
fBwUdLo@RGx39X7-
=DpG@jLSzy?p!r`&Xx@^Ec6}H_?mv*%_7ugTWwHyslaFUdE|a#ouZbj0Z+cB33Y5=2AzIUkkMwGOjg`(@f;L9<xNo`l8m=km28ge
PM5kT(GJ68nVYj7*=V?)tD`dLSf=1SG5S(Xl9m-
%^~zTVsVjw5|xhPlvkBlLAduw>ECz^kMfhK8Lyc)@tDk6%JW2tDB+qT2nmyQM@}V1qK<hf5~fp83Fhxho*E@sEftJVYnD_+Nz3sh
wG?%*kybY)+!BNv7aWK>uNu)=4-bVk{PS_ll&p<w7O?tavAd*b^!*ED9>qezZ8F!GKG~h^gaDJBr`=`F_gLb7bz-
{Rv<+)jJEe3}DzOQxi|S(06SlgFA>Jn#_(nnyUJLDe8218JRLt`NIHZ!LA9P~$916mf30ramXkwKS$!LX;%n(k702QpM5fnt7vse
{1l7MM`9d5+P6+`|R6>w13;;nx4sRYtC?`}JAB2F~GZRND?-;vWsF62N<p7<;8-~agg-
`K55Zwon}64!@DL74MQ1b1F=pDLM1B#&eQ7w)SR)<PptyiuCu4cW>g=iCCa{{Gs4Jz-C~N9}8x6mdf<Blyp64-
JAX99%*Hxs|3h783a7a1o5V?!!2nPMNn8HqT@t1?1K%E8z{97Z-
`}?%+%<z$q~irN7OPpvSviSlWaCOC(7ZIuoSOrNsLK*A1AN17tV0M_PQ=ev94S^Y<0N;rG(5@k|$2Y{pK0aTPZOV)x`DHc6`)J7y
D^UC-E!)G72p&ebRnDUk6=z{B9iganOQE<k{+fR;qB*}YcWr}@g8++yTz)}JChl-f$guCGJ=p-1*O=+@H-
!B(f<T~Bn{*gcuDr~R3O^Z(!E={avdCp!WkkQDz@LOjH2$K5~))X$$0!290ZcjPZXKM(SvIm3;2O8t(Yn-to7b(TK5C|km}xGsxs
b!<OWB|CMGWqeINppvnqriG>iBSh9F8&N7{Udu!<sSjk4IXLxRkncpY1^X1oe)dm>yQ3ra^ibc!@;EuZ#i<7w-
cbl)BvR?sV_6CQv4gmugYB(OmI4l8NByJ&9sTSe<UX0SbjbeF6k6EEvMbp{DdI{Qxu$_aH`Hx=U#bQ)O9?@I%G@=f))IbB3zgL9k
>Zcc7vXgXR@N1liXh>=e{{NE^37=-DBX|6-
hl1HawmE=NszPQheEn!f&jWqn5GhaUKWvWe6nZEOb4lCCbel~cg^=a?*$6Yk}ICaK=0KRZMwPwF!0;#!UHwhwaGgR_?whlN5$By#
7Z0RhY&V!xS|e;Bn50Tb%*a8K+`rx%O(LaF}IL_ZLSanE?z6J6CDJ=%d&P?4C_(1Yp05nK2sz4Vr=IZT{dwy7g}YEf!nK<gx4_<K
vHJ_9^Va=6^;KF<GqcGZ5?yKneJTZg1zZ*B}C%K6tYd4wf>*BYqppT!m91vH|q<O|2i!S<21Os-EW#uIM6t<Yx#Bq;&IZ)x?3HdF
z;V~{ioMSk8=w3mIVQYB*DVv+HIooL|W!w5zfe2f>%ny8OwD?lK9MHB2G;R%9=Q3eqK}=>|7%iv{txc7N)5|kArM1aXap~$%cG1-
P$wgri4*@Fd)(<mI8LnZE|h&F;`Z#Vh+00OBE|>u{1a?ql>CZ7eo}yJXv}}$U!nLm3ihY#Z_~9>7|;UADMqV^Fo|Ouv!&L6*tx?k
XiEBTx1e?4MYRCN32v_TGYGivT;|&HI>hB01|z5hHmx6+t=^T=I3)nwi01nWF^4vSDycDJi*_^^U<I9=%?dv78ie>%odM>XI~y2J
#(Wcqwf~CC&OPqy$gOt?bQ*RD?xqyrlZ7t4;_*oGRI^enp%%s<(f2VHc@gmIX3_B6tZ)^RIb258YpQ!hW1QkCA>P(iM=PXPh27Vv
<!yKU%xy5V>CaTzn;H2-!;QV%Yz}`z!sf+(P?mTS<e=M?@U-
+T;7ae7N#%j*2LLm{djVG`E=$DHZ)gOO^zmo6!9}&eQZiYbqDlzTA{>QeT8*KJ%mc7;94X=ou7+Z(|ZRjkw9OJK=KkKr_f_73a9x
IY}n1R5502Orjb=(h|P_8Rj})Wux^&Q?*TG)UC_-;0)g4qo0N8gv$^*M*<-
cai&CPmN9`uMqEElo*W=^kcIcT*rnjw}yKfQm&ia|>POXqBqKcM9vbOQ-Eh}Gt&tzYPJ^Y2$;2?zWjRq`3E2+#&JNrIjLs%8KmXU
s;Wyq^5r-
*qmg!%=HQX%1Oh3Ax#uDmY=vDY;+pdv(!X_es)BkF$sfRI$E#5M;Ap;XLdJ0rX+p~cYBC7o!!Pzf7wV)ultL1r}M9;GEd<Y|fXT4
2H_kWduCka)vt<$!E!uLbwgkt)e^@6y87ft#?=Ya;XA^HRuR(M0#K*|45HVy7aOiP6gFTJamR1CcDufZ}W7nWPYw-
##>1iIlMyRTKx*GAGFt<2DL1Z(U|)Q(i|F`q0=_ZPPC}MGsyvIpg+8lrqmGp6Nxlg>*0fc5Uvl+pXKGb#OA0t(@(=g)&FpO^(Z%6
QZm2c3W?!&`FX_GELoge-
~j6c~~1^k@GngrDk*Ug}c~J6O3gB$&@S0s`x1K<0dzPOckKa8#8O2iRKMjV__Xo^OaERK1Ckjn7)8^B<xWArqk&%U8m=5=N&f%gZ
}_fO9KQH000080000X0O>6T`I8+005f&~03iSX08embZb4^dZgfm(VlPH-
a&2LBFH~iCbW&w*WMy(LaCzlD+ioPsb?@^P<rb2eiH1Ych=GJ6iBK!b+GtlRFKNR9O*ES`HDrrD-
J|ZF<uc<j93Y8}1c6}KK`uxlArDp_@)95q3Xp%uKkN_KpOAB@s;;W;9uCP}Cq@R+&UAIvsZ*y;ojSKF20`#N8_$y{7kNCo+$iPCQ
sgon%REjmhMmrVprT2ZPoq-Ag^0vhj-Y;2#xJBu;-
VDUL=@8~NyHRE$zmuDU&#DMJp#Cqgt|rN?5r1E$g~`YQTeieb|#{93~$SMo&wxdd~p2qi5OkZ(<_nX;_U3BER|<xL-
9U!4pnj~qN0$~^F)q2*Kv6%QhA-ksT75rAxc?Z3`CKMXgmh=0oU^+8xge8Wt3iESqy-
(9L6WcnJh$_m7QFEHje>znaxL+Sf{*{Vk(OQu-
!PH#|Z(O%JMQBL*ta*(@2J$AP730NuEtb7*6Ie6d8shp3btogdqWRpi`C>osKHIET@V7UB*+%ZO2g=0a0OWg>Gz$24WJ+WXu)In;
8v)>l~yv1Mvtb9|1)M;`oz~55q?v96tK+@kifQSRKi-gcb(uqwgLaKYJP;K7IDbj|bxE!S}=GhaW%r1ezT@KN^USpFey5@sq>w`1
lE+JaIwpbOd||?6a9n50C;+qd3*DO`+<0_#9a3-
R%5ES762p&$IE3sxdsyvZNSZXZckzi$+q{oJLnN9LJN1t~blGNt{&V(TKkP`0&YlN4nO~A8wCO{@^hT`uQi}M+e`-
kqxL2$Nt{o@xkLKYVch8?7hP$M{dpUeE0FA55uFw<6|H~_~GFvs_yZ#XHUX+51xkz>f^^xp7`Yk0+qO(^*f!;ADKz+(7)n25$I8t
;-X`61B20ODv2}I3Io2EW8hao+zEWHxK$u&hs2ZE_9{-tJEACau?KL3cuNHNJWT;mAbu!<F|058A@e-
T>DMSqM>2us6%YVI!vQeG`Nm%89aSoT$K{R~$D{HDst%AXPXQP%UuZ{P&@vj4#K6TSL1<7bY7cPosMdau*}gZHlW3ll;RM=e`OO|
y>k}r~SSGMKfcfbgW}m=~ve`{oM;wbQoT*V&0p{ZP@cYLh%>H+u93I)o=;d{C!qZ`xJQ%psbvht$JnmB*z+%Zz-
+%V}>A|rBwVclYB>e=ub?r_EMoUPBJkh;0no2^mZ@A&Pya1sK@++zYwHCE=d<Myh%|LP*MnJG2wlfluy-BK|5o=oGKEZZG`qaE<`
HUqU>(KzSapp~;!g(NmPw^`cL2T?3ahisrHkgPu0+P?b;CgpaqeH+&H7J|526NS+LW>E+yUva~cidrUAq$(*jyt7<F}$-
7Rs^<M!#)NQ?$a#Bbp`uLx*?~t((Hb;pIKPLMg%KpPn-
~)21JlPVnf3d@Xj9B@Isb7tFwXV_4}s;=q>S72?N;efLMS;iNcg%fwU;hQp?ihM)V3P1xi~rwjs1qT-
L9aAt2W40U?I8JaOY(Ec=8+Fpq=2UEpKIn*&scCNQM~!7nB$4vCkz;VGI(q(NND>B-
h9HN)Rnmk4xf>VgQ9FQG0^K0WoQhrW1QYzx?<=m}dgSP%xFm&mk7fcgdyJpzD2=4FrI0NNT!K%Xjt7EuDXBIDueM2<Q+H6vqkh4#
n@YBe%7>9~TBR`%i|qFE3s%woggFlp5SF^I#2#pzsHBS95O^SZ55*&wNw3yDTIjApP5#yxu9w-<HrgESZ-BloBx?NGKb3Xm!0MR+
MASOr0!mY8~KTx0DkN{PvxY6F4s7{2SMA@GYDQ53pZ$g?JsXjZ@y*y9$=uc|QUYiPPw4PMoJ8olhHRyLf;d=iebIUt?)0BHt%f)v
Qh07U)Pa7!&4V7E3<lOzLqsLJ|QBig&55^94(S&X8Y>;YAJsuy}4oT@bis?UoU#ZGH|U4xqF;UYCr0T6q8)wb_&s!YQ3d0A#Cj#!
<2mmY^`3cyN1&AR6>&?Hz;yJawN%DHuxh75HUkFG$^E3=CW&`X_~sPXI>)On_qoC@PHOPC<&yN!zSCXstVF&~XU&++;$%Vf_|Tiu
sPu&|6S_Kx$pg-Nwg&ZF@K%OZcEJSI8KK8<@_P|xOL83GwY6tdm^Qg~?C^c;AwcFT*6Squge52QQG<7t%NboUo}=9asgs?NRz_q2
h-{Fx;sZl_Kzr5K@lW9X*l3CNE+vRTgrqHpoA-v{f5t2-HkeFYrY)(3;IJ1OLY09Kl6|F@Z^6)XH^c-
rT~1${4p4{gChGth75NT13!ud>AetApgQLk%o7bTIW`4wD4&jMLJu&F{F)mJ#9jX2%<+-p|%ubHD!L7hefyzzEeDua@kpN5-YC-
&?z?K)8LdI#|BseWp%^5pS9N+MxtCD&jwpstt20RG-
8bZd0sOYiU;4tDpXJpyY`Hw<oq(f6_&r6?9%X@UOlU3p2Lm=E8K`K!dkHFTIj!AqwcABt`a8itEda)aM8dx#$JiyJeJs)`xGkZVM
_H$k2-%<eOHnOIV}?u1?YFWq2MHhBN>ZYnqWYtYdDa8g#1lMv9h!`f%R-
`Cp1fIGJjIJqx(QqSmr+n4=Y4y!!m##X_khJHu~ImPL*6S))TGHrSo*FS?@3S|Rs=Xw3Elqi0yeawKI2m;{!gsfyWbN8yArV#=lu
DgHelk|OuXY2PvjCN3aPRi5X$q_yM;Al9fH31nu91X)pO`evS>vfUT)T6^CO*x`awDAnr{zP@VjA=St~`m^5lW`Atl2CcOkHoo@C
wD&DqU*pH#3wN5<7VeSlJrD?<znwKluxx*|QkAqnE4N_#)3P1gpMI^>El~^ZZIH>k<gxy2o|SSx0J#(>i%c;DimG6D)2?J&a15x)
ZcE2e0&1RTyVYLY(Tp>Wk)wDz18J=Wg0A^&jt+3&>(?Va5S{cge-
V$QC`P$N*+vc$1g3W<R6xmXz`R1mw`rICj+x>*1S$pyTCrShiE%&5>m0s_lDRZer0-bG&W1SKzo(8R0vk-Ly}+7k)r>_kbCf^pbM
y#%6K<E?Yp&loz0}I=?i;LLGm(yt(VPGN^Mj{{N9gVfUVZsj$QG}@{CocTPyYIvzy6EA{)4}M$zNab*H8HCbD*vTH9R_e^z5Ve5c
t+``&-HtS(G5U!bu)YrS=Hy2yzfKco~UM5x3bWW^tOrs-m{EE1jJw2xn)okYE!TTMkC;Fhh+7oe-
)jdmqH6Xuz~Deuq3}HffwWvtOK02d51}1_v0WFbf#+szi)ad|v^hJg*o_U^-+I)&nWRmR>Negz2ZE2f1u;qMO~C?9t)Trr9-
AY;XX1UM8%!!IRgc_I;%Y<rE@Kvy!78q)J0&o0O{<*IiUKe(Ad!U`G=;m(euDw!KxMm>NkrtXh(v9Yl1L7S}R=M~tG;C9+FYi1Io
!5vQoQQf^uSv{9aQBeidJ)&*5S$#v5y^znt(&sdQsG#cyDtIDsZYO0<o*h?koSpLSIs6uHD*dCS-
?2x1?sl`Om85&0k?eG0+<2D{a3n%m!a}V~ED|EJ-)(keTmI^*S#FGlsaeS$#5@%4w-
p3depG3J1d*GzY7cvDSD@M07v2C1=GTg<1+Im{m0304O%ZO%+ov_}pa`_^b*CB7tdUQ_VL*2#mqJ2gCy(>1sRmo+|o@958S{l}F?
5<2#1(|eJe+ve_?9wug_dPAmrxC_;uh1o{$fKWMt0SH1!d~P{FnHbNL`ArT&2mhiu$B~8Mw<+5W;r4}q25IVA~z?bD;jEr%_EDRh
6TY|+CCKvI{8Le1Ot3}VsGT_@HN3q4+C=6>}j7k7Lv0zIBoLOuMJi?;V~kDHloWLi{|}}qcKZ?tYdm?)c<@wse(<E*8)Vc9b+0de
24zrUf(vb?dT4m8T%Vb-oti^Jp(uNQ?om~SP&Ee$We@Ac1hONSaks~Rk(%oKbs@P3YDp$`QI&lQ>(y|0}V!KyI=tOt}u%SkW^U--
eAxS#AyLh#7-ICwO}b2(+m*F(s<OXBBxjK24}pUZ&D#fnzdnD_W7MaJI6zUa46~{qawq&4;jp!1AiPBvm}Cw472W>#+-
y;9K#k;g5_;R5rSx5W?0nhyf&X;EaeRADT`}K6sO(>RpV7LfeOdq)ldI{oRv%f(yW62{z=e?w!zhJp!=*z0Tb`3#5&LH0%*C!aL+
>FvaA{#T>___#s-
z$80>1*gvG#s@uuw*8DxL2(imKFKtF4THO%M+l|#p2*7~HeFQ>s>b7GgBwz)zA7(KLre_?is>hMJ04gMI`eO1iI_qD9@sq}q{6vY
0NxZsd;K*W4oIDnzP6(@0>YzEfJH&5FwR$DPZ=V;gU&nzorlW4*c@jFO(otw71*(4=-
Y`(1ID3=PhXi@1Dz9~uhmN=TvKpUK*KeZR9vpK*}p|uOloSejYfg2qmgP?8-
U^sTkvt@Se3&AD_dtrJB&&$+y1lo>!HR7tmsSjJBhGJCx#6&gq9+o2iJk`5^dQ+45Y@YGk4H!b>47)WPRk@BduoW9No<GWdU7L5b
NAz@)ZE_#8S#5UMuWJM~s<|t4+^)>QM2g0s!_Sf%R&Z;~tAfVX2*J)EITrG0Y}2@gi)nh|H9NJbYg=o2ST&2SPEB$ThGSVqaiXbe
mp#zrdLCU@Ng4!KFk&$}aYk8!=6ie&TN9@vbCw>i5tFWI5s;$p-)M-
s`#K5Zu3{Z6wvan=75<=ko%I~ch^yRc89Abm+Z6k|#e9m}s>?!-
oUZeeK`SidGLg(w8c@(CaajR<Xg34}6kNNP5oky*WNt_G@two+yPJCOt0i}0xZf7ty7XSF`p%2j?XzL^Ham`Ow5yW)IgO!OY^7v`
7o<$6;@(=D?Wz$HdfkEUXHR{@NbQ|?t^F30hrQjlDtgF#^(;)9_762;^9ob_<zClhGj~a*>~-
B(n@tpy0H%6>*{%5(?T#=YKePh!-06Pv-
d3j*2SB~xf>U@eTFo$ron6=7UV?9&Oa?3{+Uu&=@pe@i1KKuoi4|E{h{oHk5kKd%z1*bwPI3qNPzb?&v8`+mP0BW22W8SeoN>}Uk
CLK$x^#mc=PMV2ngL7Ho%3jN(o1(Q^Ud3)6jNWl3B{uO2aAe&D9(-
U+uM*ISiiHdQz%mkc9W<>pl+7H%E;BNYBDSmQa^*;d18BSOvZpeqCzHMP;-
i?mm^?lz72M)X~^sZ7T;CH8Nj$##NiGL1=&?_iq0I-1i@mgJEqJvgx`&gNe8WDQ-
q$(OAb*C7(`=A9NUC7DYr7?4QIjfd?oSzf+@0G@X&w{lGr31+0|iRm|N*scVrDKH&<<Kx`eZxjB_U|YXWFh@Y7*&h15O5#Woa;Si
dbYYOS}*`*%|PM5=*R?X5)~nzPQ(;o2fy(&&XJT%hEE>i4@5=+v9yBRaYWCO@BlkSKuTG(vvog@$6xDBCMt<!@*gGMmEgp4eWI&f
e;5tVm{i8kI3H!FK3@QpZ`UBTncMk+U5{(v{Enc}u)Ij}ts3GLkzO6v}UunI*2Xc`_Cm`uwls0+Tq*ah+6N3ruM|2ip6dN0j5}0{
{$b?knT0S>K7}3V3#$*ZoOu(ozu?qa5t679W=uLP(YdSSwR=X&_~?*K|<O{;cJ~Qd4gT)3Lo8jmJ<F4}o5>WhEQd99g{pX9j(>=V
cnI-y7R~hY`iD;>Qh}9h-
oq7@bwX)NczGPI#L?#Wx^p$}enBRf3_D<m79jzDPlK3D0vGU1^b0l{`dK4@gZy^U&`RL@4MLx;K8hS5I$=191tHo55nkC>hKHo&8
0zg{2^~7&?^X+5F<N(xCLVgD-1}l|pdP78*70gTPJ7nSfkuu;)GHiko+BOa0Zq{rRuH{#-
PuWZ@`@XFYC0ikPvO1CzUO9_3t(&ueDqpMrt{qAQ-pWrMuJq=f{d*Qq!=!zO2EcnB6<>l7`+^W>v>iScYGK06~gPzQ99yfC7F0wB
}|Pct(_uU0gI`Gq+jpkCyX2CARz5Gc~6Uj6u&q)lPM48H5bTBNtER$-AIo|VT-
%7Y$ZJ$>$y&W6vYQ7SkaTyJ93TwKRvn7<vd{jK4*t_I={|6mK#dGvr%wE=OY!%3J=F`BR)Zf$Mh{|$QeB89E9sxaK1EQ4Xr4x(Ty
=$qfefR^Rczy-Yu>RJG=JojndOY7PLQGp`*CSGV2Jv3v2NK8HiomB*Lh}nupyW{;+t-2Tor&1-
*tAUx0o1C0(ri7ujrYP9i<Zfh=8n#Q(>o^@#3~_bdKUZ@!6)p;AoD4MyHk~wce%oIXXRA(Zv(-
crSEXI(V51(L+fsM!*x)~Gk{m|f_#n}s6Rrcq9)ziG`+eexg}mi~HWk*e&fVy^h5xI+_?eroPt!;AP{Pu}d|^$&5)a!ufPUTzsA4
sn3~u`$wKXQTw2^S<<IWB;O3?tZT`fa?e&8B>AMZ1O#W$a!<gQ<=AkbVX2B>%9!lc;KJ9un7PU8YYtoWXlXF8x&&^;e&$1$stfV7
_O)d!GsRDug>W!<-
V*DGSEa|$OLb<}sb2P?UN4tnoVe<uMx1WxoG%S~<~rZ5fY{3djwPI7vI{B@46Ixs2O2D3q}6RG+`Bx*f&u*%kKN?7z)tA{e}4u!?
YRX>hcpySewr(c*!?Wfw23ZQ79Ji6L6L29@(e7F@f^x&bP0Wb4B24>U-
2X@@YTs+)lE<s&MB&GzUifh${I2$Ut(t~&aTMbML%(UWb6;1-
7b{St>Ch$KRyHO$3q__Ya&hiiE=#TL{)iNb`+WZ6!r;Y8cV&+y1d`g^~T?I<ms(cU^J!+sP>TVVyoyTvt2x*l@`9;xY4VuNRCTMl
GLZdZUzw*WYtYr&2E6=5dV`;GvyUosO$W#!&djT?2nOX#evlVL5AQJ2<YF5+EYr5+pt<f=R;Txod&p7iB#ktYawL0r?uAgRVFL~E
A7}Rgj>9_1nst0F(Qe_X^qn@Q6{*(x9b|5<WiqZfE8kIEKd4VbGv}Vm%spajP(3(4rb1s~uo43S;f_aw>#fVUU$3pGg-nA;`&92O
b=CAqHUTtXDEEAgZGnoJ=N$j>%IDv_APJ^qX$mp-
=^^`?LA$c}W`LYx|;ydKw@f{<5btQ`dGX{<XgGB`}vDMHnQfGu6H4;D7uFU5Is!1>xQ;>F!8?fb!J0_biOEw56+G*+1H60X0)>0V
-<S&Q|Z%w^M$KKFpu0VAY-ny4E8+g_KKT32AggOQfemK%cH0ruEa$|j}?)^@axk+eFN}|QP?z9oMZ=-
4WgLL;Ck0SpQm?ZW#U^V5?Vo-
6ej)VF5uZ~yJM8>HORn~{kSs4x%W+8Qv1G)pzRY@IK)pORahX5Gx_rxHV#XKor2M(yVw<FQ2bUT-nFpMUh+tIgITs49p-
k{n}uHPXU2S3g8J;_#P<8W6CWXL7(qV~qNWAcM^(cL}I_q$f03R}7vJB>Dc%LPbG1p9=`@w4}yfl>GT!z0Rz)<<P9M>aTld5U{#o
QC=?0xJCxl_DAG>K!N%r@^v8Z5d~kx-
!mQ#{nR0)dfQ!0o$U7KxtFy)BS3Kj&z{@@s8O_#yV>g)R`#J*9jV>1tF|BaYL`&lQvYeBF2StbgL5N0a1s?{6h`A-
;nDINOjtG#9f0<VojaHQwlt=R<Xap2Xu4q+dFzQJZIWlAf6kD=N3daY`v&hjL6D+1b5Xv1sMbEL(7{W>4^21Z&@tn)82NSc(;;3-
Nr(R<$)E#ZM{KCDLPeEAz#k$6#01~9c|tTbuXZYWs}6H35c;J8ypwc0!O;sT%g~b#%9TmhULGOH%rA}{2R@j()*rR{eaKHgB29%m
`*QCFaQq}<17hLTxQp)zVJi`geYI9@>ykV@#W0D9*1v7X{<`GoXYE+#kTGx`J2BJYo}dm`dKpmj(H0>=(j1gicnwkz`O3(N;0sDU
Qd?6!9_&=f0J!M8aYRs3lpuQI3C?u17ZoiiF7th&+w2}?%^0OY*iWRc(*ZY=VVGJH{$wIl1R?!P;HS-
<uyH&nd)w!97zOBMJyc7D#WLAC_~IQ8E^D2A#TWrbTOo~-
frTUSmzI@AOMVJ5^r9nbPA4ss0fM5NdY|7xfo0<Qk@Sq&FFhoriEsC=UAdDbkf5#bK~My@B3nNQ+$*6oHVQ;(ZZms8QqZSs&zE5`
mY?~nt8Yeqp-nuPVxhZ!mWN438!M~L>~2tUfHdIn4;GuD=a`&4$-
P$E|I}LwW)*9s!!f+5hTtod5EaSeG*Kp<#NXi6XnbtkO8KS;8eH1wq~60S@JCTZB9MWLvOZ4i5_=1KO3*Cc6xnd`6U%IA^)yQH1S
E?m~~>TcFkN`dTFQl#&&<8@);}4t3(x#nQud(MyMb{S*Cku=X516Sev0L4T(N9j<%O(U@Rp=bw;jU(Rlw&w+&p>l5W&M5qExeD|v
E<d1^@LxpkgaPSag-fc!I7B1+<mbgw&-7_aKCb>zz5`|+-L<MgG6*Wm57kM1B$<?!We>0qN9Yt@a)$f4-
@d0o4PFAi2aG&*@(>?y8c@&o!qRN;%B6|W&|_Nr_0dp78k0QPshq*gzI$h4ic=mml{u7q4+_7nQ;=|Rf-fHXk!<UIu468EbI^@wy
$2Y*b*-
Q8J^&W3CZWXD_b_X4nLFXqts1`Z?Gzr8Q4XC350fZh5E^bhs8OumMXK&ORKy0FrVRN63IX0P^2l?z0Fy#a&GpfZSaGS58|;(Iako
=WVQkiw?m^Y!@e5c?f`{Fu*<7r+t474YReO~4#g(5>hLOg*(DlP;RYA)VPZqosr6<mNZIME-
d(1qIhTY61?SG>KmQ_!nLR1`V>QF2L}`1r(j^{JzSy`WN$GEl-
G0tXlz^{;o~umcFioJS#G|Kjsb_O`mqlr{U78RThsP70qekkCjVbgB+COxJ3J&3?7t$9uLw?unj{8h0Xq>*={P+dBZUfD0On6tS}
S4Gx{#}#T8lN@TGEQoY<^aDbs}6o~S_xQ59PO249=AXvnYt1ec|S3zr9d>l}gO^mhHDbH~HV=Mrx51=~a769n2RyyH4Un$jcigoA
xL8n+ypp#g?-
NyW!q$NkeO^&3%E+;!tJT)3dGWnj77sv8?t3BrM%C;m$USk%|Du!2PmR$u1~%vQV2Szpv3Uj5_ezxw*~wria=ddS=j2UQl#o;$=x
p!g7y@W?~{jonW^x)~)F4FX55y600ymst$`D{^`vT^G#yCQ$I}FMjc7tCU~UJND3er^NcSyp^7}(sTt~UE1EV8RAFY$h(s3XMYMz
_v*)g{p&CO_FwDl*GM~N{B?-;zeg<mG#s<yBc!13*^6~47C<<2=E@MWmOgX`fHnu$AY)|m7Rfc5Tr|n6ItF-
e62eoLGgTecPmQ@g<`y-
P+|jK&x7sQFty>k}`?f^br|Ivbp~9$Ey}fVGk~ur|MmbonazmHfyZ2o;Z*|k_{kL!1H&M5ns>}_$onsU=CYb2l4uxLJJwU4r=GT_
Cpb;-%YDSl9%1TYY9fE$#O*(IA?K`(w)o8TVzU-
y(px?pFBUq>XTQ+It)7!S`=51O3A&J+tE5BJ{j3vh9ZlwoT`#(gFhg_f2>DYfhECACI^ceI`)$grFmlfYjVK-
s1XM(Vdq4(E{2Bs37fZ`|nT!|?fXVq_&ZKs~So9paaI_=Q(O&5FW8v3qB_3Ym2gntXLJ{nFfxx-
k9F6y^)?aM#|w6Dc%9Bl(J?n?kW7UvJpM0f_mkH8Lubw-UxB)qtu1F8BeFoPPAgntLipf&&x8k4Q!y45^55dOtN4lp`|ft8$lxXr
T$;odmnKv35t41{;xMpZzUHB^rc1kwV7q(ZfwxSXUvzCXdLU+F3T15ir?1QY-
O00;m803iUpg)^C&1ONbg3jhEg0000_aAj^mXJu}5Ole{-
Q)_8#Y;!MPUukY>bYEXCaCx0pZExf>5dNNDF+@UgARDg7aq6wugA>;i)%7T9D<o8^m76%bril~TPTvp`|ABwVFJWe!>?Yl%ABeQ8
*z@9<$Ir|pj^p>*<;|_KaQ^Z5<Rq&LsFjz6^b+p0UpJkHs*!~@E6~Py+vQ$2#^J&@;MWRT+tjVk;y8|?65nCDEIZ#>wOoR(+s1m3
#x!2CT@>|uRkK>5(_v{<Fs6g^N;;?9V7=K28m;u}N?#AspK%!k{-Nb4!~TW3_s6H3;~r#PMbX*m>BTuLK#-NdKy`&-
CRr=3GCpNz*}AEfNZ>1ov!+!>u22-
y(%tB)a&Z#<c=Yc5(b@9k_|x$PdOLXi_2H{1iV9W2a;;>ctU#octml0g3C!LCZp|aWN0$)98U7WOHcEVxWES^yE8^cwoWN%bh-
b4|91Q5OQac5|$f{FE);3newRVmY{`K9b6F>xvhgy2CEJnx{s+QW2#sbC>vye`8D7d`h<=q;Q7+Ji97u%yr7ge9eywOfJnwS~hG#
hNq>A6O$o3R?HOjBO$q#Tk!DjA65?Ds|+!C@zp$Xq5{yrzO>ThTU`*#atMM&ey4JA<&*+DNYoXe>}cIQ@u=ec(pX_Zv<Mlszi5xU
ii{!BvfS{GLQChI8UfNQsC$4}7I%p<IsHQ&r3f+o<0yfe;o>Rb>iISvuwCRBb6{TkG&X<r7~Z)+&%qM#nI5g)(_Vg}aD5U(OC^PO
lJW>H3?T0zD;eGLZ##^s!7N^yKT#+)Vi)5K9sCQ#d?$^D;?x%zCb{^{&&&-
S0?)>)~eEMY4}J<B%A=WGK_2$%*Z)FsP&ZGO{MxGoGPAWVAJuFa>W_R(4f|%*fZm#+P#T_+s|v>Pzw6e70F6U&JXpONd$&a9F&B*
RP(dZ*6X6r3>J;1BJFK_l<pESAB`|t^bb;=k~tfrkFWdswK5}@q_}&I8*JY`%9B6LB=V@lY35xmf1>q5r@F2chTE(sWG&5=eVfyH
P4Yvf_-kI`oK`Pr;PUF{|s@flTz{=DCr!)w}CSwjVyGbBq7<si<i${in?zxN^A^r5@1up!9RcfP1eY0X(j4dw`s&oMy3|?Erl5Rh
Bk?#t+dBD29g&2Xcjapm7NbWGdtlm^OdgQ5)(*+`>PN;4&#qXwTx@2vCTrD5_-
j+7+_iHTk4M2ohd5Sv&`W%SGg*XNQx&qIqM}0_~TDrmx!fp2yg>DP`7w_`!Fr#;ZijZ8;6rv6@rX2jR2ukj5>q5&sFQ;12&tV8vm
ie$Qbph%N%>LHl2EEc6!drM0ebo+5`ZzJ85Ymi1-KoBEg1=$n@!9GM~FS{;*gnz?8fs&!0?4Z0iy|jMAM3K(|gT-
YDbe#PGp2ZErge_6*;cX4);?LyhC?Mli3r{-17AdV_$zazwJf$L{2`_eic+%r9WI-_ui!-*-so94Bhu!0;dEbkRdhvF*-
;XCn%SUrwXCLR6>CeCo9)hv?anj*2-A{f{PmzdloWhjYI%yiWE~X<w?xlTN*%Q7H8djfR=TX+-
}5P)h>@6aWAK2mk;8ApqtE_x>dS001KZ001Tc002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFJE72ZfSI1UoLQYODoFHRfvyID=j
H4N{x?K$jmLsFDg+;%*)F!Ni50C&nxBv08mQ<1QY-O00;m803iV3j&LhX5C8z4HUI!E0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBhRZggdMbYE>@ZeeF-axQRr#arud+%^*bzJCQzK`*O|tgMSPIBdEFf;@`c)ej`@<qFpjXf3s?T8}+Z^5YEm
Z@-x#MUi^gN%}Z_NGy>Y&Wkg@A-
SICeGpl)cfbq25o`9UENXFGvt8C~(t;&r#g2BOc)1Zp9nNNN1+SY*$mML0y({ES#5IeXs)AM)>!C9JuVB1bGa>6V=QU8R%L`G+5C
$C;Ok9fU20oP;i+Pr@Im}ZQ5l?DSMf7D`mKXkV#^8Ci74d~+X~KA1r<cOaa+MbA@`{P;SctV`^_H5FbOY?IS(fH$&E~+p<cWY*;C
WkSYd<8a?-
Jc3m70QB2aGp$3H+wW!wus*kQ*pFVx>h=l5CZT%RGk;(7!AsQB8}wBt}rS$C8yzy=!WCV^_Q?s3kAgA|nE_*=#^ThI~#2$Wf897C
Tbbv8ZGUePom89CU``>Z&PXP-?V=mJ&XqiGY_~CP>pwr4)S({e-a%X<P9F$}CteavWP0*-
bd}Ja0BjsxoI$lr(7HC}L^8E2|o&EXrETIMd&Lk!7L!*EhSg*tC6L7B`ws7>2D}x()ma%r1#iz%=hsT}HW(5(JlK;I1k!(>3%BOE
3UWTMFcc?~ZkA+dVETVdh6CJtoHu*a=9ioq0BkKKyua@bdjn(TATtoV+=Rj^7_09G|ci1JQpf8^(bMXW#^BO#T{M-
0roCR#pHns6zI(%rfvkFsT%*YBC`M28sgJN-$7N`U1-|U@-Uu3@g8=cp>8|-N8~if%is=ifIL)EAoOh1&o)-
!#_S89g>?>#81uB0(Fgac9pnH%SN`25wNmKL28~Ul9l*R1HJ`3afuGZ!2>F>%Ti>MoCw_kmPC`)GGr$etZIe}uS^&$3N9JAH4oV#
E>#eNWNnGs0x9;w*~coaQG@7*uucP(z`qT!vxV8pBte(cE7a%}7f8!>#*0k@N(jMiL8H~BB9Fq@-
D)l`h<{~p6iZygOvGDS(dv;ez>aY$(E<TZ2nGSw)${_3LD@#Bfs_TxOav^FSisP3AzhV~o(n`4=yTBH1uoz;NufPSGcW|Nw^C_zD
^gg8An%6gsIaB90Ko(nqt#7o{smYY{w%Xgd%l8#4TgXh&@mI2DCWAU_&H8kmA_ETRh}KrUS)z;Fo6_1UV-mg63`047=~_x<U{sPA
$D421<%nNNP>W&cr^-EY1LqK;~4&~wxU2qB~2Ex*QNIIOAIP`3f={@*8-d~19m090g*0>@(Ln)MP0$%q_2=2h-xE7-
4|kcy``2yTv>~RzC+MrSxNIiI?1v<qZ9No@ZKX8WigZ~r`fG(4Qtm6fO)-
cV5x2eM|D8{dWC_*IFxZQ?d7xgmPcuY7*B$+wwKHfY@dKuZF|ZRWa!zkWrd!RXRozswMi)$&(<PgQJX&_l|JX#yo6De&-
T8<Y@<>njCfx*n{AtK!M~U6*JtRAl>`T<RQe5(GWM?oCJ9J5*Yo{=WuhR$K70C<J@ebSAqU1yrY5g>*0Rt>>m}q*S)W3@tWSZV0A
v5znadXqgc!S^H%wExN<Eqcea43*2ZOFy9&SWE_w)zPH(enA!;&sAl*MAM+XK=?N2i<g$!e%QJ*cDkh`o$s2+=k1h9QyAhXNar$_
#t-(J<F_oaPT(15#0sJxbQ71?u9qQ9C4em?~CN;TxLM^Km)d-
VM6*YJ;4C8s^wnje?I2`K=n}S!}isF8;wd{5U;iTCq6JXHSL=$enMy9MJ#|i!;be3~{H1ojOsg+&#DQxNlrsy)%Ula4n6()|l`3d
77m)q&jl=nI*2LFjmyAG-_K56>LDw&}DAq_7v%W0xGOy9T!XJnIjU!rHpK}I0qZsRIU+2$h?l+OH87aJP|b8BN12z3}hA%z$wltp
dlpYV*stNg4Zd}%1wjN5~3`oM^bTM&#;3egTph9fp*8G3;PuR>#E!lW-HGj@jwjIh|wnWVF))-
I}k}gfnXZUXMiSntirj3fE;5mM4=4?wFwdyjgT1#i%9~#HDK516tg2iQ8h;S4Cb>O7_894Z#!auIfb`mUU`n0&<kt@0Aj4r^w56m
c(BLSLh65aD8h08%~%vo4^cEZ^f-ksQ2$5|^saLk{<-
VK!`D7S_s&KrT5bn~=YtN)XNYOEImiW}BVV$|ii5}a@iK*UX?xKNOX&`w$C_Ij);hG~TFPpwgh3ov0E7~4f}W;pi9Vn`C^~veW}0
eWgG3rVmskeBK6JPahje^b<#+CDYrKfUz!&<&Ct2`_+97a)R;~afLk2Ra2NpLK1*G_MftmrpQC=cgn$XNg1Y>26bg*9SP@k$Rsd$
D}ux<d%Vl&kuR1mj7e1dRXB2d%ig@d;P2V4g|gdDhl*a=AP1O$o#2aoEA<l>*tH|7O^+6XdA9g!;Uw<kEb*of+j4f+<+qghQ$265
pW))1I7FD2F?F~&1zNzJj!c-j?W;#yY;{*<o3*-<8d((Q5r_09p7aR8I-
>wrNCS~{x@?cUo1@PCscDVF{5inPPWlro(t(y9h#$0BAzft{{=s1GR0l?ASdO0=14t%{CwNV5r}FIx(SUl2?%F#WEsr*tz2g0_Nm
9BcuH@-
!VJLvNB_>rYQF>ow&yogQ_jx|?Ze1cgA97HJ(tbI9@u;rl~SWd~ek1F325ho+x1H3F{{jtucHmn}<X)y4YY_Uw>=>e#)z{Q#K>aF
o^a#iDEQl`LG|0J27j#I=Z<T97~x&g$!>y;l?vrd~3)vLV6Yt&>|R43G(S*SK5h5V3(m2_1;OzidLlUtfnfN_3<yh1nZZsQmP7X4
e}n2P-q*NF@}hB5;LCXO5*FLjHc0r6IpRtkL`)MW}poxrtQOq=@bhM<I85jtVd)On^+{=w4kRDAXX31!51CobFJy{Tr!W+!e-
yc~6HrpG2ysl5*kC94fjl!41uD-Q+tt3|7MhjgMDez`8l98ZlhW)UHG@23%5|ZA6(IR61i^g-
;AJyX;zFFs{?<#28mMN{cYgew`SZ%BT>$ipnZ#H_j(xJU)({zGI8_V4$`8cPqEc-`FDj`zW<(r5Qgbm6^9;|GVKQ-
~so$xs20v^_FL{XHb7^&4I7a?E+wc_<L2qb~Ap(K|%^)k-`A&0Q6lIc>-
(gO{{ji+;Hci)TkCi7nb^2J%Fs}j}5~Op+!J%BkLZFlp?BJvD1MPQ;Gp;puzwaOIXT^&fo8e2oABc-
n<dX3Uk^loG$l}$1@~KtfN~Au$<G&%^*l-ZQ|C#X~cSZZ35-
OjSwW*`kFSdH9Nyyn{ES(!mF106vmy6huWbA6ABRR9u<hR|IK1Jk+Fu}(HNP^G?QZvWA2#LPgd^idu)HP7#-
zIICO;eF#?bFz=W50r?-aHJ9AW~7t-
47bC_Du6eYJdt9NRb^K5(~$Lt{F{+|{7^~C*nZu2uS(lU$LPlJ)x=ZS$(ps5q0&qzAIEgn9gzFVawMFY}QRh1RIC*F_xgg}KffXw
QTJMS(SnSL6`^<!v<Nk0SG1rJ~|wIMZtf9427K{xwc%Z}QnTPg`R<MP-2DgV-r*`RUD>nL5fpGQ-PrSu6sdmq$poH>V;Ai2a!dmV
armKh&0Jc<O*DzK7_IRv^Y&1nN?$J0t3WbiefSnr^~R3{>Ny57@AC80&>2oGV}LR1ew7YQA;*c%JG3i{MkkBJPv0aqOv0rRcsgv5
2Id6#D7=DtLOtx~B{Z7@b^K0hFZS{`LQrsfrf?|t@!vgbLt&Ac^Us58CqZ1*FVmf`UATScd5Fpe8(|KeFA-k@pb-hn<g(-
#`F8reCX79*hOrnyWdss<QC@_UNBX)TjP3gjABxnWkX1`OhQxXrbzQBC1n$e$oWJKI<6YqwX`g?%L;aC64~vKl+aA24#NCRv_!V)
fC{KtnH;W=uV?R>zJI3*&9O%WR-l=gF!HUKv52KD8t<r}w&M>uO$ALTNN-
E6WTSMOhjyO@b}j5FoJSCScmfG{Y6odp*>JXl6M&DlO(TBp9FH+KUL-zHiUnf}gJeV`I0TW^SOV@A0-
WXt>MMw2ElH1`L!t6|%GKs<F@*6rwX`>o|=ljh*&QyO2E<%Ntx@LhXp+cJ9dW7WP|drbFzun~%aY<c$tuClH6ao}%+Y`#RcpC}`U
~=v{W1keVca7{l1lWU|mcp!Sg=t~CX}<Y|Wa;zhgG*cF$=vP!&|N5;WO`#c0D>}MRMT9*OF!_6eUi8#cTZPa_BT>5O3!Z<hjHqPp
k)P3u<EJST^S#}q8JiXN)wI_R6yBcBd(d(z`bV>rekPxs4*Cmyst<QzB;5)f3>$y(|WLmIk*ssK<3J;G?Ze%TTEJNCAV9CZWVm;t
S9ZB3ucL^$!+(TgG@XZJ^(Kg|VDncj?PTf<mpFz5{pWez>02Kq=<OqGChR#T);*-_a<}-o9KyIT-
a7mX5X#WCG!=~O^+KiGkt3kixWdH0Kq=-VI2S6$SyxpKsX<@*nIhy=G1}Eha_gbV&u5=U8ZfY+ot(?n|L){G`*-
}NYGYDZ*QBDUpwuAzwpUj5>sYoy=OhSEDGPkOdz)Tsm0=TpuvE$|(Dyglykwv$93H;-g!gCI3`id?K$|k0pyP-
4M0L^{2)Tq3T)1W6kVGB>XEa0-
xugJQQgKo56eCnB#dTSE>ZE8rXDPoQWA`I^h_FW7*K5MiqB@xhw?w(2Z0Mpq8I4*JLb_70CyA$3{T_>g;TdHt~Y;RxSvo{h38_*F
{_ZaFQ+RwL+r9J_5D`8JP)4VqPSvH`*?t#%dDk?M0=`sxRjevQDZvkt+wZvCSN%!n}D4K)q3Fk_CZ*#)D;qDh*>FYj??o#w@-
WxL5>M$+$Z*Bw=yBn4V_D`bDtX)UjYE+*MZuVIUQ;gf&4tR^Qsk>W1y`Ky8ZTV$qMZf)==n;FZPm>cc<T;Nox}OuM!pI(v*m<#JK
s#jn&oA^nEu{JU*@fDyG?ceonnM)e&E4)Ijw3u1rEBWWVL<;-Wl)w)AFvFwc#jK=8-qR$Gl_TG(Z73oYm>ig1)dv{`-
{a_cx3JVaKm>CKamZ%MpF%shQ1lWA%Bnr0GHw|P`pJ>EZ&~>Ppm*f|L%Snhmq(J+FQAkqC+=i)OG6-mtymVZVu92n|{Xqh(9j@1-
8lq&s!{D$gj_z;s4}y{(U~82K+9X{nb{j(d9PXY>jprNf#^IOB&s3>K2UeI=sz?%O(D@hH{nMIM+AZC-HtRelAX59UY#$`S%I?`1
1YXyTk9<U)lRNuZ|85-W<MudGhY)@a*SexD%0hd*)&(UawoS+fLZKsS)qpUj{ANE4-
ca*u8uDSY1C+TTrWquje)9Qt8+YtHgu&($c!`N}i~CS3>b>A>cXt=UaFaEXm5N-
bEOHI;aCgv&=9!AZR21?D&TtzkhcKW}3YD>(5S(j(&h1s_X23P)h>@6aWAK2mk;8Api>!NS7o6001@w001HY002*LWo|)dWo~p#X
<{!_Z*OdKFG6)`Y;<XEFJx(EW-f4fRa3!^n=lZ)^A#hXh(!4Sq*SV^c2z0rM(VabWFzE-0lW(~wTEV-DF5EEodER#Z2acUn>Rya%
>ZTDOf*?6OHjjTEP>S8kR)ZaOOnQ8^1Lz@@Asct)U@xXR_P3$jOpX^v(bd_bdNY0`{qVj&0&Ll!?IRQlYvEN`oCC?lDZ^Gq&w>hY
HXmBy6!Qp=)G8TW*}|r3aC{@8~E@M9N8iPUKK~Q=wJ&RlRK7;d5e^a+lAPGv2eKtuxbKN1o+%y6IuK!GthECW?HLDeZV1tkDD3HO
aaVBfzo#s3z=V5Du?h(_7i@w*4VTW+RTD2vZXcF&=_05#j{<-
l3=MTTov~Z2Y)(VlK}K)ddOi8n>|iFE(1k49E9m>al9Wip12a978cB^h}@rD8l@b=(;^Ru2Jx()wa8zM(y7l8IKqabqZanXZ-VKo
Y6UlWzx(;{?K`VojZYfry^O8!aUzR#p{uMK{RD2)xi;~mGbf-
9VbZEmY+cB0ScmG_s+g;WmvaDNt^6q0aI#zx5Kof>v9Pgb>XdK9p9vl1@LN%5CXNB$?F<~Jb0GVEW)6As$gzo1M`>9-
p>^BK!cFH9MFGORykbSSs>01^&4`v1d%|7+Z(ib%@z*(=r(Ee)WFS_K_=}wyxHw;Buz(C0jX_>6u1mJnR>+$D;BeXR*Al+U-
eH8@(D4_v+xX6sO_Dr4KJK`2v4hD!P)h>@6aWAK2mk;8Apm$l(fcC=007<!001HY002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEF
J)wDbS`jty;e<++cprr>sL(Giv%zRay8%ri((T5*lZTTwwE9fXlZ0KOOYx`?OHYb-
#a8_i`p37LxK8Wo7BwXe7t#7Yjg)y)edejSXCgpUK<BoDebruTG=d{_I_BcvaIzEt5v<n`pKTn?{4ltRu4B{Z$2~NeJ{t#pdF-
R@Qg;Z<HbuGJp0`2P`L*=?1W<QsI`pWziZ|2;LaW|+C15w*B3W~ys5keqrZgLRP~;#9r~r!@)@h1yFG&!BOC_9EX%kZRSgZcK(>v
<qIQRMdK`sqc6JSos9g!~ego^wIs^JdG{rlF&Ekl{d#rZoirg=A26<kV!AHxcA^@RwmYin0WIvCV3SX{TCi|16Xn|S+!U|;_S2Y$
18UraT1+L9&qXcL&ifQ?e;ld*P$>o5z#%Qw$kSNeB!s`a>V2c!_;bRh&M3sh8!Y`Y!m-zm-Gxz)%!R-
;OZvsK@sM=+Au5@V2#ED|=R*cVYk^z~8WlIGTs=)(;VvDpQ+VIw)DQO!}4ILWpu=rc_%krklB-
t!5=o~Vca7z{z5&U95H8GmZFjouHrj_}23}K(XQ*Qyg-i`T;TI)giEPb-
8us8>i9vrQxIq%;%c=0q;?Rq4kIURTP9`L|xCr8jkIYw0;sE@~R;3;3g%@IwV2{9Y&C5`y9B@EtAP5u?`wcFF-
K6yXa4iyYaqNQ4pz>F{fbfhR?hq^{=unBDPyop*wlWZ;8uoKj48t+kR?n!ja^;1rwU<QgHj`TV(iB=PSLp!hOehM(D=oL}(5`B;)
P<hEFH1cL4Z`zrTk7b!9E8+2E8VnYK=QZqS$jOe>Tm`{iHAC0iVmgNr$E_E7ZfhYnAGowck}P|;`{U!Mdn!UA%8>^if0JV)T+YHq
gSIxJ_gBMarb>QG7Qmqu68$KJa;?vO0pvsyKdZ57@FLtkG=k>pyf+gi=Wd?&z_u0KhCU|{fqlBJ2eV+`D#iIa(}J{xt{&eeLCl~C
sgN|Xo+3!W_`gz~xf69%Ex{gVCJ_zkLUH`?E)a<vwj=l^Pm@iNKl>Pqesp_H*PHJIOTk9o(S7H1C(956huBogo08v>pgl#V#)4Wp
`3Kexn^goU*~DH$HKJj$o8t`b#vX~Ox!!u8sc+#)Z*-
5w3AFV5xR}f{<Bva${{=5rKEb<KB&6_$AAHar4+?{lUL(AK>yXcu<j>#fzC4XEzS4Y4m+IiKT)l!mEtiYy^IroESJbsQX}-
GP`#Pu7+ezJemO*RyF7k;IYKfe01)bjH|9{Zw1h6<zGx6h93f!hIEN|r#v}~Qe@nu&`NiqK#gb9lI?ecz<Hjph#^F8t94T%XQz~w
{A*PvF>Y&t2v%$ZI6Wf@7?<CiaYq+?OgvVQ<jO9KQH000080000X0Hlp0WjqD|0Mrox04)Fj08embZb4^dZgfm(VlPy0Z)|ffLUn
0ubZKrcXJvF>a%FIAd0%a1WNBe8aCxm*TW{Mo6n^)w;JAlLo2#YS&=tm9V7;PPZ@{v>B!x;#l*2|Q1(HhQ1^MqghZHHwcG7N`9}=
1R&i&)zp(&*&O0~qEGfQf9C0oU6Lzt||np;DJY!qQD)myURwP3ISSWYzWTEXiFR>8V4Y|RTw>1@_$wIOBM^tRW$EQ#23N?Xt;m1R
~aX=bxwO_}gy`KD_`%e}PSc0#U$<Zp62Xf29LX&%?tT-pz9zZP;%Fa-binUa=Y+aPhJ^o8kI6~#0+s=ef8$Lx6k6&TF6ti0$h(!U
&noXuv;Y-L4i-jH+1Qp>Z-UN2JHbHeo6EJ!UXduptnV+<d2^56-
9Z;Kg$55ENO$&!F<;hx>91wn4hjaiqXhPSAvfR&66=3$xUGlvz;4qO-
lIVSIv<lY8;DkxGkG<*Tc^xG&#cxyP8oms0h=hmE1kE3%3$)je}5;aVX;zu(9y8dEq&tGV*bVj8jC%olr%{EaIxdh@v=IN-tLOP}
izy%jQQF`CS;pHJ8QPJR`W3>z2<H<KmLf5TYv6fD~AIvA%yL5g<)CgaYju}IOVTeKZ660rH+kOV1s+fQ)ChU-
|!WG*S!DJ{lC!#h>A#FCHLO#g=Dmv^ehdnAuL*IIx<YuDf*72fIy{rqGDh$~N806k{g^>BFfl(bq0)OL6<k>w?A2d9>h$s6m^Px=
@fKPru{Rbuvf_D<}fMW+6L*OD(M#xr3Ual0@`p|aWcXX%)eWzS!-G-
(b^B<I8O+o=ig?HECz9JV`<a34%U})~3mR09G8icmr^|l0w$!5gnIphdj8bPC3M3idvc}_}@Oq*^t!Y4F^)|kF3xU9{U0DMM&gs|
w@8O`1152_1c%3A1bhjj7v<^tb#OhaAF@<jK1PWZJjwp17HYd(<+XJ1)!gL@zS3A*xom>cbROaH&wsYyI4F>HV;Qy{YVtc1+M5sC
%EXO|gBo9eh^cvP02Aft5<->?f<)FumB?{sz7%^=`u@-
2DQ<GLRTU>h;5w*=jRrG`T)Dp*}1l?e<CI6wG30&Dg=Lkw^eMuWmBGwhPrjw*4-
C6tYhxNtJGv79)Ur#mIl1<b*fkTe&k$wt8bo}n)pXm=h53&S>Xb3+_^X8UdjD{N&P=MysyjBb}k{LK?Aj$5#D7%SN(#jcp)xHJKW
z(?i3l7~mfKaYXoVhIcbO%1(?xLfj+4pciJPQL#-
E#ya!D;_qt<oBpCCGXvmSz;+)6vv?A?b9K%8{uLPUGHG`t5wx+k}(AvB8ZhROLFWUy}Xc6!!SG{_YCMfjjlm|#L9+3L)lGV0c%au
x9zr|^N1W<>Fei<-
F7;`y~GWGWdc~N;uP`+*3b12z>LK_pa&C$m?4F?Bufjp+FEY%sh6+czQ9=;r7#yk=f^`tS(2ZQe|hvc=`(se?Q__R33ii&bC6gK*
@f+`Y8cs<w71QJ$1tP8nbJ(f@#9WcH;pzha<e*{wnA5wf^}e{&h~`qvq8Gk{8I3%#hLu{>C>5{d&nPxq0`0j(b3Vz1AvU4NtpX7W
}$_U27#PBAt>SpVM_A@qSV=)T20P}>xy@lym0@ZrR|;-#`x@q76bnK{_TPXcFsP$`SaE5caWpxg5$G+>{-
%uByuOddk3Ab(!!Zsj=7`HL*K&57i?+)V~V@e>5aRMO|Ev~^bb8cx#NxT(l|PW5ha7xYC2wt2Eb&zspJJgdK;(99R}D*g}HFvBpQ
7(5}fB2GILHMjpt5GxfmH-Sn;YhaABBFbDs-1dm&SnYqPu=jkr#*fCF*$nO8R1DYVl-Yi;4+g7-
I*g84~jcXgr<_99R}(H9X(O%V7#c#fx(kUsq}Ts)uPJO$Sj9G#FT++{8!;o5CgL7wx5^(|b>u|gd0sZ4JNM3gReoVlHTP4ANTMg}
JNn(KcP+9q~Jw+ES!c$3H54l)*>?J#OiW2t(L^OA>s$^UTMyU+R4(fe4Uk6#YtnY-
E5?%EWygwr~3<Wj(?P>>Mo9Df4X3jlq)$N%J!vbq*t)rXXTFB$Y64;#?_X9m6W|NWYUh7KEd`RHgqgRXJ%{{0(h8NPSS{sB-
+0|XQR000O8001EXvsI1+`2+v}8xH^gF8}}lPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoPWprP1WpHeHUu|V`b75y?E^v9BS5a@
<HV}UIuOJ8*kuXOqur~u9RwP|lAWefL3ovwrz(|zCRw4zGZsQvM@4F)@iL$LAm>%Nj?!J%5yHC`KQhKjcP3#l1L`c)}!Wy{aMDw;
5ygavxG~5`r=HPdpdtURkW(_F-lu=4&vr4Om<axER8_n~ah^AHA5+<dx%nBt<h_TyN$aUv`E4RU(Wrfnbx39UhH}z&M<bq&+{_lm
7mOtALkztD4yztfztGQA2cb<D^NPRY&F|(BgDS1Vnm@I3a6!v);(=G_pYqKP!DC}or^#arTl9Kb^3EVAb1TOv^5+f@D*v$R!tOXR
RH-{ThjqVJAN|0+MIpMY8WX+*2Rws^RL8y<T3m1|)R%GbW4heaO41&ccg_mXmSRYuu;qSCoI-ycUjq*H7cW`VZaD>v)bk?o-
zv!n(9TM9BrC~pqm}pK{1gw{kwU9i2R5lmokd|jTPK$%yBuRP$Ui4ap_)fQ#+Cb%!Vxu)C+RNED#l@m1LFr8Ps5GNJZAheKmcv$(
XnlZYXwE<)l@$$7==`7ad2>E5$^5V7{Nr+d7b+39(skZpq4S6y_1)<VH9|M?n^Zrf&%-+nmnGM^WDRCQX>1fFm=5WC-?X-
RWum?YuE;Y~-
0JOeRPBx7x^J)N%pivxeudp8JzY9N!TJt(a*gg9@3q?);$UCEUiWoFWhX~?yehgwKvoHDtfzw5v$H+%_L_~&6dNhpBt6L{@bEBk8
Ursq4RM_W&g39}{Bf|w(C74+;@A>N=$Oh?<G7NC)%;}zg(1lwz6KqBpAL%W&joKSdFOuM{2p_TJA=DB=ritmfV>cnWgqtMAG3y+g
5^S13Zg%M=>&VI?Dk1nb-
d>Row2rsbrO2xBGW0N@1o?dBYJR=FB9b;=o76t!FKD8B?lr7G)=5T@jA{2jO>oEX+pLs#p|~G)<sSdm8#e@(VJ`F0uQt=oRA?Zb{
;<0U~<n>&GT5yP9Xg%L#E;c7>zkh7~_X(kfHc_j6oxWze!&xLPak_0wmdWsqYtLhYR8_lI+Rj)^d|h*UDH?eB=7KRKd}gE8O>fR@
*4=;KeT1Sa(Wa&iyX1Cp(CTXB<;QM*ofp-
s!AcRoAb3$}n(}2B!j6oY2V$ri&0eNw$9F^LnKUH+^;|i<=YU7x*D@_uxe0I}CBNO)SpvdhTBw?iQyQgU46DR7Gz`L&=BBCE59Yi
*ipFQQ!p*<IaDu_!&;zaB7~xzd_$;=@@$n;{*V4su(-&+>r~e=rrDw#4Xbw#~=@nnLKs<<Yragm~}K&3~g{bAJlgnO;-
Skw|zjhANoDCa+3EWh5!|oBKxX@Oa@TeQH?P49y+%?<?){nm6wNqEE3+dcIz#_`h19z^)~IK6h=?_ucUr?#|X~Z&DG!UKU_oaqpu
jRI4t>!;&e2ce?!SjZVFHk>UA|Jl)mRUT31RpPRedbb7{Fb8>jlpeU){(a$j<2=*HbbH4TD>!;`|;6;Hhh$hiCD+qyBB;D?~7MA6
aWn>{19Zqp{b&|O-Km={&I2-U)K*ev>V!!(`xy|xU#8@T1#tabz39o<Vp)#F!=N5$Z2wQ9Mxf*bJf_K}B`rNFwd`X-
L~lR+DOScvvteR}18y$uI;wXv(;-YjO&y8BO`uApzefwTVrP)h>@6aWAK2mk;8Apo-}!dk-
u007<x001Wd002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFKA_Ka9?z9Z)`4bd8Jj`YTPgoefL)kda}Xw2N+x^ftEr@0!^QmWl?N
-SBWjTlH4SO{rApDzV4+j@x!h>b7nMijz+GHZeh2pd)FJW+ktF5Z5(i=wBt@{Wus`YJzK4!sHT7{E42|L_}gA6_t5lvsZw~<x(UB
GS~>CNqA23_U6oLY8V+1ljfhM4mM<|WaI?2LRI+pleEAC2nLGk~9D*zqfDu_(YXh6D_bJ{AbRjmT@N6$!%*e<RLNS(P=#yQXL>@0
|z^;5)NKTIt*tzn}WmVsHHlAGce5~H+Vfuw(@unB)xzCq~?#-
FYCkxf(Af0G4TBpD&VM{EMxE?(V)A3@W8rvfzNEH}5Lv7c^9oMfyS(2OEQp(~xZ|tI%fh<ak<SJArj{RO|n-
ZZ@Cr}ig*(8NKtwb_1?(<0Njh|-yq}0hNjL`=DHS5)j(yyVw96qR`BfAj6|8m*zr-szn%uSs2_-
P(HqdQ@o6m*IyW!7<nTRCBd6FVcqx%~*58}X-
?MpSgd5q2?j#Du`jHn5Jv(6=~}wBwMB`g#%XDcDYw)ZDyjM*Z42nZ@y#Vt}H=Rx0bbDn(4DbeK|s-
Hz#3yKZo!Ep5G`in;fW$fgvbcyCD7gw7r1R4-LJT26rLv6-
_j?J3;>bKEf+h`oCDPD;Kq>Ejf8N&FQ5uQZQZm`=d9JcyQ$xLM#6*u*X(r}d(>d3o(j;(3f7Zh!yyd5798uIzZaOAB@oO}C>$hLK
s6UCb=8UkCjP?jRr(k6(*wDry;nmvs$1bOvmWzu`>-uhJcK?-r-
kX=tQH3wo#d3}cvu=t0bxrD9fWJYY;eJ&V#UhJHC=`KiW(mKScEF&}+H)c(>XvKE@r2h9_i!F?;;s-
K~YtGCHw$#_*s%E_CDW#J1g2Xy$Fnj-wC5lZ}ce}9Ym2BD*WP)h>@6aWAK2mk;8Api+=r{z!t001Tm001Ze002*LWo|)dWo~p#X<
{!_Z*OdKFG6)`Y;<XEFKlmNWM6Y@X>4pRaCv=J+iv4F5PjEI47gZ8LKGo=DNtjxK$@l(AWec?iUk})VC0d_jYO&>l{m=y-
#Zj(U0m<_!IsFG!<jQ@hGvXiY#L<{>>9y5i>iWxTVAOZaJhs^@g*3nu&}rUA&u2-
VTF<gl!PVLWRx++qNvoWhCDA@+iJ{n5Ot%pB@n4B?>wStw`SgCA=K{mt5MRs+qXu@)z0-
yz6IDjw3ar^Zs+f_FZuoT^<{qjaDVe~pP&DEc6%3Wvn;!FY4pZRVG8wvdbeFDjr|cTl=h}-
S3;(6uT*ueq{WSmqNu32F>p!wcX08@G?_&}AIWQkQ(%sxyrYhF>q|6+7LCi9w&QNieb_DXJq}Byfd|?vVLZpcU%06FQ-vPYWWWZH
hfphxM6@IaRh9-VSOo<IFJy~UHOJ!Upv(g#-
FL$^MQ%|W3h#YDCiaodfT^diRBo0IJB?NiYAevt{@~H=ITqY%?@p&utyl_dM1<S8*zm%JWIL~II)(C?Ouz({V};tG)k2E8t!ee7!
!CJSIpdQN%;=G6{I?Yvmt->cQ7-)MHtK#l6;iQEQgUwIi2ORIMC-
=JB=|Cg!fs|`Q6zBunbcI+Ii;8aeJ$V{Tq%jO{#0Ku;+4O0(JMW(Dz|G*<&Sr2?BFwMGs-UM-QAj@cELI8kn+%rY(bD7ySEi3P-
}(N*@Q{2jV`nSI&?La+>tT!j@ekOPK|Ca4Mid;1_25p$Hd7t+B;!S3;V()>f?z;ui&9)x>Gexm=`Wd#oRoT-hUgSGQg={Nw0iK8K
k3D7$itEOw|4;860(UC0n+2W8#o}3Mh>mPuvtjoc_)$gUJMMc>AA9aDzo_@jK#3Da@6bjr2j|Ytc!D-
iGpoq2Y|P724P<GdWPEUJKrCs)rQbx5>T~gmElzSzsK>XmtXisNO>E4mc<ncITUuEKAkO!^3DOK$tw^Y(fjCa59O`wR7zE5(+cKV
qI(j<P)464vDTOfBA6olE)HPbep^&gvk*6DXM7?Is$#BbC><1-
(6D|lG`biKHHh^hwY>Mm6I@+G%^aS^c$`F4r#bu)0d|4PevrI9_j<!qCri;n1&bFDcOzYFo(Na4{ENT>AWW_-MvHYPk6<eR*FhA?
z+o*yh_x<(RuKCgJY;r#y)(~75wt^m|^ex>GXRvI;nzcZPVIdYn1|1^U#5wv|XExifoCB38GW`4+fkk%{``}HfcEU2!0wwftvyw3
-R^ch1QDN<sV+P*gYqN>h`C{4&yR=<ysPPF+1=6U4T0*B=C`1@S`F9`34}A<Of1;Wv}jxYFTPDYhS_8g;YQHDqYI%K0#wg)P%Nkg
d8UQO7)X;bm?<)SyL1A${m-
HO6>2N&z`k|+`FIotlM7@ttESu^Yh*1|0?V{V4uE+?mF^d+XdU7;GrFkApGsQxqSHJuPZuZ_~(;E{{c`-0|XQR000O8001EX-vzs
*dj<di{SW{EG5`PoPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoYd30!RZeMg|Y-
MM1VQpV!cx7WQaCxm)Uvt|w41d?B;JAlKo1?CM^rqhBx^&lTugR_1`rzbbMWSuC5~-
0?8ecBoeE>mORFigFZ+fsL0t7(dhd<<;UufMjx2qg8gR<;=?{-
=}xe%?u7gp;=FsZDBKerRC+6v{4EJKE^sXAa#PTabjbDks{qdQiXo52l6lqHj0uZ?4sQrcBcYGspTT(fR^-K$#a@$-
Y#YJ4|hd_yIlOx2SPx9^1=#lHX>FJNJkE%na1KG>7zwKig8KEVT=x5HMd1;fMB?+ZFck|d4Tuo5+;c=jc;&SdQPIdenbiq)uVf$L
Yxguw$xf1$fxwt@{-81J(MbEZ<ZuMDVb_skAGs+VfZobHcXaU)u`URR$g>DKE!@q&IA;5P`udhK<W`uc;Y-
GX(x8Cp@QsuLM7vsW7*3*>=NwBSmxrgEYKT})c=w-
+aFdn2p`w=bA<mfckCAdp^HJqD<Oz&Z`u$`bg7)|KUY%~EaHwWxIm4hAh=61t;@lWhi7V;DiJ@wSr8EFb;g|G#G!W)Ie(OZ<U@tq
|yA(7urdVvmf@?8$@lAp|QB7dd#%3h#m}9HbV#WAFCLRkx?cX!Bs(Tdf2+Q3=u5(qjtNJsFfDox#Z}wNDRwr3GZWO4TA&K4vLuKf
#zRydftj<z+bZuVNFgY7>3Emu{D32f-
WAq$qPd&!?*Wn4&4fl98oy157S9csdr)kUziH%^r+yVp|V{)$!9SGU60MolU#(p=cMAn7r40n&p0d#yN3dlvR_?sQA!1t=y`IG%u
ktTj6Z6LdLfM(^NJEpJ2rotai5rQr|g9#x%>W7LQ8u))oHuAw!mY`3q%l<ZanWuv2ZzR@YQ<BERDka7*YUUoIH`rT2BObfK)3;#S
np!EBB%JR4t<0Py#a5R^Rxv@tP$W>sr7>nm69e9pybLP1vzWGUocaVTjyt$D!bkQ+uqoIoS8^K6!Y1>11a=*v_Ih^Rk4E6X%nUaG
rM_Wh;e$r#yLP6at6bTm2!$?B)85t}3VQ4G$AU&P^v!5R0XIGl4lhQqI6@c+Tz7qK^?C;N{EQ$<fn@;@8*Mpq5k_L#nZgYR#~HXa
7BolMZ$LA*f(7`BZ2BShJ3?UFUJcD^eDS}EMVz!&(PB1;bONI5Q|BA#V=z;#^te1n}bvyxV@Khagb#?y8z-lFT>K4bzkPH1ukx-
9qaqd+2rQvWrnN>9^E*rcFGVPB*}@@!1=b0ap8b=bhLvtOglt;8)fg}^%X<|iM8QP9!#O<<P_TAyIBgS<n#$n5X|HpgGqyTtb?(S
pg|v_K^pFr<|d3&(^r@N(tA<(?TF9eBX!C}`|9_}lqHfUPYUgApnLj6}8oUteE{g_I))5z^q2-
bgGkOV&#3RyYE|memyzeMt(lMd>-
yA3X8_Fykm=Mej!{*v6r_A%y1f3L3_Y0{;AimMTSH(XipWYnWw1WwlwbPpBJdw8BA%Kni;94zf9&oG*h5rYz_Fz(62JMmvH-
m!tb5S|?z+i)sZYXTd7HL==B4Ak6&}F@zx)Si)OOqj?r-^cK-@S_T6CMXLr)GqGu<A0MIGEWsEm2m&-
gd||NV#CV?^QaPSI5joRDJPj{IDncEZLWrO90X7Ot+=;RNf$WG%Wh1JMA?YC@zFmHR^u)8`Q|IJYBewP6`T_Ylv`+$E0OO%(1(8v
%&L%dJFdxH$)E`M~@^E>>N$Qf_(aU${p2y`pumb4$*=q)qYFNpzVxPbH<F{9D!RY8-L*)U(UGT?he~5M?Yz-wDn@BNL6n+XEgA?H
<_}K+eMmIl8cZ-
~z+*GoyuHpK#ZS^$_Kmf7NbB?8B0iCXvo&fEKif~#F1}{q!gI~w?^dKD<Sk4X`M#=v2MUcoAV?{e~(f3>&CE+3C4(Ubd1OdpQ`Hi
<Vf)RKi+~uH1u?r~mkvxADi?3Y)Kp|oa4C2w*>m!sx(M2Jrw^avsOKOL)xJy1O*mwe{*w(@&JPqw(^vBUo9%Yw2r`;Jv7-
l{IffL3SQ4z$uGgble6rU9-4a1?6!UFwn24iaFuzJ{z{akIayGKAmLJS-jkOko>=l7GQ`&p^_Ymjgmg{>>naut`prjaPPYR_ZiUI
NNObqlg+U@-;#)0&f=0M8dspZ&B*Aj>b#&fY+(P|hTO15ir?1QY-O00;m803iU(a08?J0RR9r1ONah0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WVPs!sX>4UKaCwbW!D`z;5WVXwhCNB32y!*3PznhJ)0mQ;(jeB-NZxe4tIm#6o6>*p?8<Ru_fmmvY2KTs
nSIYa`8_mEKk-D^G+_3lCkE}DXU)dDkY#=3R8{K<-
|&wEI^Ni6Fs_70@9q5k$vegazjgfb^dpSAJ+~3+u8E9NZiBb4*o>NYS(fQ=bS-q)!%n--V&1fTSS>|M&@_Y<bf)D3ZazR@T4f+tl
qkXJJwkn<o5zl7K+aWsR3#`?6sgA=hau5V6XowJMHNPCI8pK<OZ>oE=C5I|54mx?P)<k_$*KTPa9fn}NloZFX}P3JZ9%r^^7Nk5S
cKw(1NGgh>cyKA_%y%$25w;$MW1D;Y_tA$|M`pPFTBW;NZg@TX|vu~RAs7m7+Nx8^t4uA1q2OoafqA}d_uIfN2!x`1A_18W2#OHq
b5;iq)`7(g?K4Gj;L0k{PqP~K2Z}gk{^-SU=aMhW5%K%*VPL>vDdg^p?791Hi^VLnLlL!azZPieMMjoyhGS}h8RK-lH5={alMs%O
e`i}N&mTgT>2_=p2re5aX^Y$`ezOboK8#vaI@6`yGmWFp6&lX&9y#D8rRw>$Z{8=i(7I0=VS;wX?&Uw_<4cqt~0a6o24&z+6J6yC
$0GpNcH?%W)il?hljN!ZH`>_7f?$B1QY-O00;m803iU>DkZ&s2LJ$*6aWAu0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WV_|G;E^v93SZ#0HHW2>qU%?T`B4M(cYy-A>bBCZv*KExTnsjU7dIBR+wi=1jNIHpUc)xvjBxO-
{lV<+l7m9p%ynF7sqba3tYB3vXE-
O;;s+LQlIFspoL~i)<u9n#|&1OXMl$9l^Z@DB&*OF&M)S9c9QaTvqvaU#y<O{u!JV{7VHMP`)37ErlQ42K~xUo;F7VY<1wcjMS7#
Y)C7Zq<2+TRhu_kU{P<~2;u%i_A7b^$-_1HEhtF>A-
KK3p6pFJB+O{QczYS7&A%r(k|N<7mc(z9<*7LPX@Mu1ov=vKE@(Yp^=+gNz0QUJX-lqSNEk^S2+8i=(U8WNd5*Y89htF~4t^$QFv
rfd2a|t{W~G?)1#MI7Tm&Gz<r)NAHv4v#Yl!$CrR{cyM4wu8!Yd!InpFaq!y%7#$2Uo|Cd>SpqP!;3^2o@C7Lgr6*aD>Z!F1>;<0
_&$PHuNnVsZ2<;4fNe+P$WHL1)4shgw!M5&UUP~Ak;4slcl^je#9|c^bbp}o!(}m85KhiK(O<8DMr2I_{%Gi9w3U+LQaP!QWjnBF
T_(~xVg;?;-
pq9)2j6(AYV9}#7`bPzb(n0h4lsB6E!O8_cma>*#*Z@o^R3VgRBIN<1M+AKm_SZS5#jJtYW@et<)A`mtcY#atN(UNT3<o!HgHMas
JC9r2vOY$_7OI9AR1DXL=(rpo1$6JjaIYHfWn}O5Xz!HT%^x|e!`5gLQ%jK&G;9tu1#Tp%z90F_j|h`9u-
BZtXYk((4jM7WfdJ>kGp++_MrlMSkh+a7gyRkpz*+_(qL5X%Oz%uFG}Fj24-=Qrkie74G{m^{*IIs-MOA13E`;`$no+y<@F46>tk
`{U7?G+Fff<U3mxGXzej0UvAbtP`&NAcH2kkGk)AKVc6!#(!&_>p`MaJ!_$V`vWGLQ!XxMM9BoVtx2Z7@%Ix$axl=IeH7>8aK4LJ
?jydKr^5lxR2wZ#Da_&~u{a9F~9*U4xiwh<QvOJ9W2@D+nfzHzs5^7&3D%oAiN+)6LXd(&*0%3%(EnPqRdronsl=02dwE%tXfw7;
VYslgv-fWwJ%N9jf_&9@VCOdC9wDw*d#Y1ieY-qzGxuZT&(CjX%}Ev(B8b^ID7A1KJW9eC-
I7v&x*VwMfAsEdI}9^TXTniI5nnR?W<6PeM1O#7UN?rSg=zo8Z1ph9<X0(;lm11tm9tgO5vAU1yB&k&Ubif^sp9fS%B3C_cV|)OZ
s2b9z>{{Yz^NXl6PmfuZMkWj?-=Yny=M6~3>-
mii7Ru~M5zt`?<MfrE;ydW0J_|LiQE=WfLab*ZnPYF^(7&r>5au@y66yg13}t9k*kU6ow4@Zp+l%s~+BbIfyt7_LXOtJs^QGS511
eL0<+xK2j>K4jX9^(MC-
NTF^&HcJ{NanGER$!b3$`!*+RQf?)qCG2`iG2Grp$Tl#q*Gg<kZ%&6~WeRNnSo>PxcE9Y0VYptkmaIo)h38$<Ub&_pg-ce0jgd}E
=<>*0)A-
sBG4Q%YmsVXRtwo}i3fh1K^d96lP`u0|vRzocbcELVD9ebQK9s!Vw@g42wB3*E8YCM;U2@>C())_ojoeDpf_GWGk!X~GUWQ9(C<>
9GdPzF@>*Jpvvt+vZK3YTU(RE-dgdchj8&HdGLkiT0Q>J)cmst>Y%COVHwfm2@b~a8v!~T8qz@(?8`vVoBUjqMUVd&4cbloVjVIP
}0{=xm`;d0Oi@}0Zm&t&=yY@Sm~Fk&T!`i|>^sX4=<Jno|QHQB8R$lNDvi<>>X6@<r11@0J<7jUh><2ehy?l#%27A{V0x&=PYHy)
~w0upX($PPgq+SB=Ai^f)|+EfrTX+#3^IXReGCfi?!)2+I)Raid5V#lg&fuC4PB3Y8C<EOI_HvKN#E=VhCugr90L0tfh1YnW=4sL
Z;*KlYu`u6$rAEw|>8pknRgZx~)dH3td85q-3AhV5N6(6_wkr~RkN<p~su08IYMK8@&-
gJEC{t4Q#BQL>km*;11>~+5F6PYHRraXLu4P$c50N;9K&Y%QpMS_#db8}w@F{v7Gx(8+N7A747td@XqRF<xx-lRdbP`WMONa-Qm$
GA|1E^he_9I+`3mm_k<@7y`Q-
1CxmSW`Nvwi8FWMa#^Rs#f^tL<$GoG%<Ef7`cA}Bm@K82_1!J*0SLccv@e7;;D8aGEYEM8!k2A!1Gm))$R_pJ=_Dt>MUj+;AVzL0
GxQ)u#^uKNBcB5p>^#~*t~lFjmf!L!{8FoM_u=ST1|Y^I3^`qe$F<$9GkV<=U9LFAm^g&I=VT##jeNv6P06tFnv(>o_q?Mk&hhW8
o0rkc!G;hW&;06%8L@iZ(8xkdGoks_R9LGZO}{d8JAD6?UdbboCbV$niL!k4-
XE)&RY?7E(|0NZpn|>=Y6HvgcOigu*+oXjk7E(Ea-(#@mCBa&Q5bE_8$j1wx7`eTCJ<|^Edbpno+#Le^5&U1QY-
O00;m803iU#@jXb&1ONa63jhEn0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WZDnm@WpXZXd4*O{Z`(Eye%G%!a4!<3XlVBmxNw1>$l3u-
6SV2jAqyNvI@xSwQX{E2Zjk@JkCg04X^`o`63OGo<9FZPSqSmb=;eWDyQVd-jos45D$g^LZOghMqnWhvOnxOjU0qo&Wz$?;Q7JXm
3KosT?m`HWB(*hbS}f|$ca|3mQtQ@OPf`OxdS$drl40(<GrG60u-
~gS@2q#@oWk!9I4}SgMQQBb>}bi_pEcc5>734uY5L!HMti>V!;aqD-IkN1Z;SKeZ|945AC5kM$?4?y<n;63i?gHi4>>hPRtrE{#q
ctk9=-oUb2{7&`fZr`{dJNg(rtA~71y+qx@tIGl>Tlu_8})}mu^OtDt$%=Z^?N(O9;;|bP8H)Fh`BjAbaq$wMu(OvS-
}r$bPVhy8<Ro7bJ@BM(GrAX*i)+vQI@=6&V>zLS%(&8|Bk1iyKuP0OS7t{P0+*9MfO2>G;@MV|xTrj(FYrt=MmESf^nrqqk2Od;x
5~5}sPb`vBS-
1ETek()&H^190!Bzz^9Qaw~+4H7PIlU|G@=Ap@<Aa{dAwT!NE}%eYYE_Ev64X&Mm&>z<g4%SVqf`;<%Ud?c=D%!X~6UCbuYzuW_W
nSg=V$9EtY$41vCmk%>VpG+yfv;7Tle0c2-0Crp(G>GM~B-
4F7q~1Q#JGlUll#mA*{Cpjn&!Y}@<2_KIj>8RhDG>P{MVOJ(I;L$=b?eqmLwqmHjez=XhrAU|-g1TEAF^>_Y*}I-
Ca|&|>WOSHTWyK&5Jx8-
@(CVm7fOh9rBd@A=BWyTqg$|a|40UKX8Zb4XtPOoC8X$lnH9<z+;c5`oOdmkbK$r&x`IOT5l&!m7Ks|q1|iL2(E8bj_&cg1MJp}b
D%LlZvS~kX^PZG=&xN^(!)z!6M<}7qP+J@0AR(kbs;X>A^Co0IZA{lxv_xi+-
<ZgqL!7*s7Kdm6L5rPC#%?LM2<IUDL9XK!hq|0XCVt`64}J{yM)}pm&_KYcu-
C{W2^UvWk=LujG2f&IuX1{wO_uhK1*c#aqMp8rLcA9LXhDqNQus<<I9Ni^tV>fVy_}2A*9V6`djj;>ywZ5)uVb-BvE<LlDuZ1(d=
S+OGJjs;!*IwNOoX~Ni~{znhv!aB1|277AHTl;^Aq?PwX^<6jZB#%bI_Hq*@|9q6}!@^Hnh_Ds0e(4Gj#gtxG$PRzwRsTq_wBD>2
@8PuD3(m$qITbvEp59m>%kCwj}Fd=~qmh!-
rg2<|;sk>%*#mg5zmUZXIocj7LymUu(^GF8y!bw5mi4$YI5nBc|nsZ>9Dz3DEW|m<$4~xKu9uTNs0(J|R(W!BSj_DT7Rge_XwR6N
E%Y^l*S4dQ4+bd3%H*xsj1z6<geVTs5{WhuUPWgQsGY@o>In>-
)goPh`ET5!2ZT9!fIQD)OH#Mqz|uEzVbcQOv1p1G`V#A(bm>ahEC7lajfsPcL{Rt(Dv79758p<KCyvKm4!v_ydVfQc5K84R1HbRt
Nz)Q89$LHBrh1eT`Q;eBl<OPYD0tPT81Z7d_XPqg7c|Dx5EyvvG(<jbgy+|C`x)|IQQS-
1+J0M<iUIdC7lJO9KQH000080000X0GsPC(I*1{000L704M+e08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrca&>NBaCvlSZ*DGdd
6iVbZWA#Oz3*2HKJ7}|g%d)Rf`p);imHuJ%cWG2>z$-7UfbASNK{qgBltqTgt5Jw-5@|Bha|RV-pst2d5p13V-
$ot9>De5!*Unyj0Ry^1gU|8?{BR$0=<V)8@NP;8^=4c&;hrhY8Ychv390|)oR^`-
r;Hmva`ko;98r&gEZO~#dzm;T1Yb<@4eCEf4}nsRMQCKaD;iaK^>N=-$-
3UOgMkP&M6c{kuagfHQaICDlAtbY>($gHE_4_$Iwa<DmZ!xKDgro=#xra#B&)<nhl1M#Y<KLV^!7Ai?n5xjO7}rqU4jk<HvF75k7
L&<B4;|Wp|Jsu(M&usv?<28YvL}#^s)cMmXdFR};%C+@dJ=*hEPaZ~DM*71sNEc67?-
Cowz4=+nuER_etVZwl1BIr(^gb#``OY5MRd)8*;%<iHM{`?p=DE4bZ66Jggtj(ZNG7xlU8dMyR9FmQ}pfi^%n;=krvpi<Z-
a;f#QL&8d@YJ#WMBtVBWgL>@1xzV#ujcsT?OQnWz`wr$V#bKcgDL~U=L@8Mx)<-W`%H24>U=FR~0@>kcq*wB!-
~aTq+yzgb*Ei#g#U!Sz(|g0MMctNZ=|;PR`xnDCyUvZe`J^9`;Un8S{?62s1w8vZ4sPWz^YHMS=i|))ny-
L;(yX~RQkMy&0^)>SyieLeoZ3EABp1c<?CRa=In_K{?L73FcSuC_dS#Oo4RhV17sObUlEt(g>_e~rAX!MUX`T+WOM0W|uB~CNVr+
sEN>VDozjCSKu2rO7?O2wi2Icj5nn`WoigtcY)mc)!102&)l}Yq!XnEi;<RJB?PMBYMDLzB4$2X)>_DJDZRKr@#u;Kt;Tv8o2>L9
l8^ZO6@=D5xJG1WY*3ei@QBIgaP$KfJI1Jd|COu%7hksSjwxA!Q*TuCTdi!Mm?^!{+LIaw9ycJCgiSZ|_G&iWG{<~<1pvVvj59;Z
mNzqA*`iNls$uXB`}*(+~b8G*T4&Xaq~l^=9&z{=w97Wp^dg{&5f=g;bbg!uB};*7>F&tLHiP)h>@6aWAK2mk;8ApjrcgAx-
1008_3001KZ002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLP*RY-}!Yd5u-yYuhjoe)nH-XfH9O-
jAmd@L;rEDGO~_)9zs#MwKtFRz>n8nIwe%?>kwx<FsWgki^m5efsY1yUWU&H5A3F@r}iz0J*M>^}w|@o_lGuOOpP~?X-
}l|7l$R<Yc9}N|IH;$}(Xr_Bfv_)PA9wO6n;rjZyLQ)M$@epCm~O3MH=Kf$LJ?q!4~P8#_&b+se(Ll)|TQ@(G-
`vjpfR%z8~hkcXp5@X9Lm6V{!xDKM6%85w0gN!t*)0!plpj4<J4xpWA3Ts3%Zt+4|LNC&vC{f?zcj}RzQmfCZv(PpUmy}~gVQZaQ
QOo>wnDG)=x;nKf|+@hEaVWX6$AU0(_%4k!v6pV!{qj3mGpWO&6hFcl3D{%(<5sjyxdLM{9v6w_{jTlIEea(bL?y+#qeK4bQg?m7
y4g`C0!-
4aq)OjC&2+YpT@2+m=^CM5w_}5$)my7cwKeYBWznkUR_3iTD`HupP;kfmM#!cY}gVdZaZPVFf^}O938b=iCh6Gm(wF$RpA@4>@LD
lJGw2~xvHHv%#OSwjh4;%#70@Vy2rBdJ@5H=4+A#|BQWld90TOAs$cCANS=>d&2)?OSt7#bL47*d-
ZspW|Lkc7*^#dS4lF=|O_iW8dMTwZ*=oX^vv7~Bf1JuD)-xiODT-Oj*E=$bosbT}$fc$#!G(rG@HGb=G<Fky{foqVLB!~pJcX0cX
WAd7TfmGHAFjAfiG=C>D@S9Hy2$3(4azQ&xjC1tVKB|1S%AnddJpl9~2(ZFNvhh-Ap9T(|o_Ioz1ft>DXa!X(bkSOi9QMnnMMjS_
N<sK~E;Ee%gbVYj%TTNh@#rQO`tGOk{9;qn%1FqlI$Y#LI{cjYW9YoEjDm7X!(UE<B)R1BKkzqgx3s6^K9ggY{3^zxadlTqp>}mQ
8a`T^X-
;I4F3vFskjE&u8aNQb7dSlelBZ=ToL+;^*9|QScBL`lVGGZ*oX@B9$b%Wf&#s3eR$M1ON<51@BKfIeJB+lja^_&zFrIY*xP)h>@6
aWAK2mk;8Apl;PzaeG>001}(001oj002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLY;LXJvF>ZDn(FVP|D?E^v8`R&8(FHW2=<U
vc0NRN7=ALD4TRTwv(BZa|v^LpESY0)vq#o2^6&B%Rnu{oi*-QkE14$^5|*$$NS3x#OJ}V^>-
?;MUxM5xlbaUkc^mN;G0+cnhttmal|`d&yBwz{U!5r-
OuBYXxN^QKMjtB}r{`3(IA_aT_C+OOS1+jRUTfcHBv=Y?LXAQXA2q|GGj8m(6A+RStwG{D0KSiLFbLgxj4ep%OK$xvCnGmTo&A%j
Ce#%FdyZrOROU0jx9g1n?K&!2(dF2n)Y2>;6buIM+%9arzl9t$=@cvk{++(I#a|4~+C$3h6-AG5}y%;`M)m-
$czfjRU7WU**Oak}r|t_aL@iBTE^UOId-
w7skj636=pD9Uxi?r&tM>vM9+i(8dQL?uqZXeTaqB{$C^{I){#1JD@O>SKz^nchCpa$W{^{sa!gM^1A`j*=aTrZ22}l%b}Gj^;<c
-JI#U!rGD886uQIIjm*UZmPMyVSftRR;Pq`_MQ?l(PyH&CLygX3c~UlF9ZDz6vai~d;>iQFMF99Syv+uJkhvZd7FKVr&>K(Y@4T@
iHUkjlq}qsN*dS!TEZ}TxH0*u|o~IV>@S=S`>{Q$lAH8E*7FfHrldVYE$-lFcc6L(1$shBRuPi&LS)nS7Q*qBGUcLUnncdVK-
B%PzC!3zc2TpYuSi>wV@hROd?V&^$vdWHBF~B3KBO!s@`Es0`OpT!-
j}N)V4)LUTpN|!ha_3A+dO0wJ+z6I?RbP(Bfzq#LkEBr4(pcwB?IG+myx(9%yzJ8Bcq7y`w`13XE%v;MX8>)cPcYNNtI@mquJnUq
*|CXXM{G;cIr!us*hQxtP5B{zN68^#*a#(cEGmj#u)jt@?1%@9ozg>EQ`gZ>&8}NfNj`_i!6L57-
kTWVoBi!jrSX0jyz3BRTC>?~2CZEU`m)-
?4|t^e;9o{T?r+p1Io|gzD#D9KN8L~07*fE_^)SY2yqHzNlJWVCx>2n7rm<s18)!JW{POqbKhH6`(R2#MMIaW;t(J6addn>LXV}S
0B#*MR7)p_S7S2zD2IH}A1c!zp9}O4kzo~92lJW(X6)^C|F1%&l%nz+Qt>U~{Oh!$X9~xV#RkIshj;wj_qoJO~Rtf3Z?A>V&y=iR
m1^ngNvLJZ5KJ?v@u?OkaAgkQBv^-X&@2Zrn_uwmHHpODs`T@i58eWPuMQvhgvcP7?kraU)-
7X#nPj1%<HV3BfzKPOB;{8cybSI3Hm=3JPNvR&@=+lF-
$!msVPOOBXt4X&&t=MgTEI!II0r}{MZ$%@YzM?$y1@yT(@MuY3oTP$HZSSYc!&rO?GNVx{xMHuvyqI!NDDHNXk2>kBXzJHsh2j4q
r~{3!g8It0113+Pzm&cLvu8-eVtfJL=#}xRl0o@$To!()2eBv}zA4QjJi{K%U;GMKygkhm>;_jC7hmv(g`SZ72T)4`1QY-
O00;m803iSewDYI(1ONc_4FCWz0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9aUvp()a${&;ZDn(FVP|D?E^v9ZS6gq}HWYsMuOK)Cl>k{tF!aTPhYel34QP{~%LWWdV9*j}vy(`bq!JsR
|NG7%DT|7|Bzu@1BJ1#6zH?_Nr8i2|#IBhohBIBPxgj^a<}1w_(r{zg3MdbP0S_mg;d-
g8<FIQbNl^<fZB8kjOe(D!vRG7|?KEF3h-g}+En!kB%dAk+1fD!El;-{Uk1Nn{U3V)XGlFRR-*-
w{zOj?Zgqf`@NXaX*X0oh#QrOKb=E(@tD>EadC~Qim-xFi?Y(n7q+Ht)lb0j3lldrf<sH4)1P@1MW9Emnb9lNLqVD(a70X~`u!^t
14?)ZDHl@1DsFoZX)-O_a8czrCu8sN+QN3S&;fyAYf{5jQ94dL&lB*Y#>3-
4`j?i=zGuUJ=GVwFoy(P@qR1tjx3!Z&R#3gJH&q9p2pYb{F1rtrA%0MHI`37j+~N_!_f;ot=dyv_$?ospIqGuYQyK7@HS`~jf$u7
K_V1(wL7;WQmg^l7Zz;jH0g=SX|{FXD#Fl521T&|*f%i2Z4B{dOdAe_#To!U$<BlLb%waR#}73WF+iT2GuWp(-
QbC&2GK>wfG4KD;*kKZ-i;S~LO^3D}|{cT}Isi}Q5E*sx7<k&#Bo#E~-
c_B;)#(A+>t8Q{A0vGCnjftoN4upUF(3(NJQ9}>v{Iwm-aqK#u^?jR3TXL#<-
J7N^Il39*0z2Y1{u}v#08lKRzKc{ES^sFRjzs$})(ez1L7m_t7O^3kRxSR38F$OHji0GVsWY{s@I|$<f-
okE^9!fAF%JfJS>g9;*hzV2dig9!@RtAb3zLTYU+E+lzEQ~mmgRusXYYy`bMO^_LJBm+5cPNloLL2K;L1j5g&3XbI&BqfyubGKW5
4z}S5f=d*$4@Zh%ZcG{`Il6W5~lN!ih;s61#c~R?_RK6#xWYl2kjjt2LnSRlsH?lD0;@e+&$Y-9Kx<Zsj=yxr=qtFF9n;C-
JlV^QQw>3;hX*aP^F>sa@Mv0F{$WuIwg%+4f3MglfTIh`@#K)oZR2Z9U9(8BNgEVrO~wJu$?8KyHvw^uT%#k4SIYwo=Sn4-
pM;j^DhbpMo<V=Cf6T-|M}NTa5dWCzS0oUoZ8jG_x@o-P~YmXg9-
>HW^F!{CjHGZpSXR%zzJKUgNeHuZXZ=w*Hag7Zzv~2IEN*z`PWWpUgqS=*<|(Xu#}QA?9lmWeWqEgDQqN?C|Pf#sNr2Ex)p&?v`R
?gyV%#+psX)++}f3>VS<w77DWAUPA;Zz&ok1ag2|ne&n^pwbS=t6s=UYn&!ezwu$Q^{ne|%^mlcL6_kyWULCYY*9E_X!Zcu2qEvG
X=)$$83EFGpbZMAB-wgPepH8QIAaGiQe9x24;k*i4Ifg`E~WW2#-
f|ov@ZtXz!`&L}45)kB1^z6r<hilAph;AutOTL1QpB>QMzYOo4y8)FELLrB;I^@kDLtIZULGJH7&ju0i7M#gfMDYsiGypu5he0sQ
?dTpatl@R_Ds<t3^gjgkL*E6VWM?GmoFDpr8N&P$Tz~U<Hk1dPFM|8THbV#@t6?O%K21-g9$NMpe9=$Zk0lp4-
$PNbC@V|hbzjH5_kqCz^=v_z|EEaL{oB*<rldMM|Monaz^J~ty7~wc&JXO#KTt~p1QY-
O00;m803iUX0C&rc1ONai3IG5m0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9bX>Mz2Zf7oVd5u<0Z`(K!z3W#D)I+4g(H{2Z#sP{T?H1c6LF+Dd(FP7JjcqnGsghJ(Bb)!eGbAO;O;M~7
#4<nLJkGp%RG#Pajnwy2ufZFmrXboDbpvi=tcTW`wMFMZ8;_1wfZrh4PHWz<r5UltD$nyQTUoP(#bVX@&f;PLa@#V3(6m)}X|&6-
G`8_u71#TH%Rp&-{?E<j;^L3Xi$C97y-
tW#RU3=_ikEBD{zi3csV6WezVZKs(H_5h3a~l`nPxzr0CY{q3ftcase8O(@UX6`s#nHtg|FrW`JQrtwqG894bk4c{Cn~C&DG@xn8
EJ=&%kK44;j+9L+4Z01o5YI?ufEcjAnEi^;T}T*koDO;0hLD`C@CDPGKRK))exAVm^V|f2WZn7I_J$=it1Bf8mON<B4-
FD}oY4!uRz}Z0L{9?}d^zES0J6zjibMJLxwdpq4%slwp))rZXrgaOJ3s2*$$0V_B`y7kQ7o2<!4P?4c4+ptv=X;g3a<g$@kE*wQq
60?t3{&pNNZ7^#a@ekRW!SQ{0(TC`ZusS3s^%g3|d<arJ&ip~Q-
6$}Al$Y=0@Sg4TpFfCS|(#(b6<Gi3_EtSysac?Nn^CkKnqJAFB#hIzH5z%5`PP7hLIzMB;W0s*%lpRYPTyZia#Y?a7BybO#=%6Fe
2hIRZjj-c%Noo*ouWMjUY=mw|459ENrB6scYd3{P*1i|OH09!2W9nW$)(coE;XP`q`o2$)17}DAv`g$s4&Y+?cq)K!2(AvK(r_U-
U@AMyZbBL>%gVJ%`l384J<pFSFQh~GOQ;Sntu;382k8K}t>2Ss`n^j!-
zW_E4wAgf15_`^L5)9`A#3#0?eVUvRw!%{d7^UoD^!Y0xfh*!3O*s^^3WSqbjyN|6o(sBaq83bbnu5;uFE}Q`_vp*jajPP{HeEsP
!<LCiVaQg;O_32(cK+kTGOpJjGcg%omBpmnq;7#L$s9%S6(zt@cUl*{6uaf*6fTs)2U$py9CC|f=a>fWQ`RGEV<lDYM}<E8nFr9L
b<Ra#fweFsimO3wQ*@FxvZh#Fo6h-9GT!GcJeIeX6coZIy4`QBRN5q-
Mszy`pp%Ua&%3^M%H4BvqLf_sZ_4EvgNyJcIfx~Wz%p=3?0<pdMEuwd6Lo*JiVXo968QzBdLw{rh`MP=R0HXp&+eRG%tLZX7g`|`
<hM&8(G&~%TF!2R9V5;Cx&DPFMk*$^*Fj*zDXySoUNZ<FJr*`LMX+ppZqUe`cTuLtKcIwYUsL|w_P|l^#kAGbTgvc#A8><reY3TV
JWp#BR6|E1fgpkbGoU_@(b2Jr8~^f3q_08ORDu04m;v5_LUz;kMN?&j_`&RqgwL9d6IT?vce3O=tvl-Yb>iDP#%weCinRz8}=&{`
hU>5VDq7uDf}i)*S}1yq;;OUDXbFoCX+k|R)YNL7yL$#MDuGWEjAS8Q%vCPXqFp2qTh`3{)z*{WeF=@Gj<lgCmD6q{QCMWwNmV<>
_1RT0|XQR000O8001EX7%L1~F984m{Q&>~CIA2cPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KocX>Da+Zf|!kaCuFTL2JV>42AFh6
(Xk;vanso2xKq{8-
=o#tvv_NR$7n54zj}9mHqcQaa!Vojjd05&#xxeLRHm0_k>jirtKUtNNXKSHqLq>>VeUckxh$N;(E_u*ngeH3Cwfl=!U%<(DJtF55
{J&bFPW|(pkn63n8RGTLl_xI7+J<Oe@8wVh&|cNjmrfv{Af(yJzrBg@CXKgKc~Bl3VwaUhU*Pt3__Ss~xqH(?t;5uJ>=NcPQt!(s
7cNEtbj9TZJJ>Ha=?ficB}eP$nNyi;oDZCkp+r-z`V&5SNA+j)m3d2A&@8A0X=H)2vQXkYFTVUdD%EC4BBMDIjrQ-
>7&($4W=8Lt=wI)GvRtiqzT+mSnS?Gq1Ao7_o_tfl?XIOoRk>o6S0WKjt9*0Z>Z=1QY-
O00;m803iUVPLchQ1ONbV3;+Nk0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9iWN$8Td97A$Z`(Ey{_bCK;66kKQ~|}ld2j(EO}7GR6V%Q&zz7URI>$^TQX{D*hT;F-
J5q`zFG<^B0uoE)@ww;TDTG*<!hkoXoPggT$XnF@#KBkP)J=&{mr}#pSddUPrB`p9#~QqJ_n8o4G+J9z!D_W`d}DF70#((<dXQQh
FTFC_jYjR-oin;UFh}o|zIC1W;^O_q>f_?<)9Un(*_U}57e3AY4vX{lRF>t&Vs~c7OfSpkR%wza1LFTvqdh+Q(P+MyEw1KgbC^OR
YSaZO6e$R$SG6^_7M<hI+*Eam9t$xZjYiUKbq)otVIy@>Vv_sENgp=_X>Z*G3YGgYym<%C+sO#%vGRdb@osjDJ`tWA>j;$h)EdYi
Kt9#ZOPymv(kYb6`EfiQ5tKvtQ<e>$S!-
;IL5_DGZYVaI;H}&qKugq&G=_Ia9(x6JEu@Fa5ae!nW)I3^#grpFe@p_$C0n~BOH(%Y`kL%qUI!u045bTvOo5_dxAZ|TO@&ta*2u
R#3yE^i2jN73?1}Ibp{B5-
=#ba77n8WQ?;{;~v_%Vn8Nxl|0yYkIf%$&Ycd)s+!`!zX=BH&qYy^nx&M2J_;ixSJy5l$oa)uD&%+;mx$#{HBwiWzIavcHX0IS+>
d)&x!-#DUn#3-
(}gu2uxUf!xY8E2(=K${HcwMfCG8oJW?4%5MI$c7{8Eo$dpqv>xAyOR`7q9;2=<GmPw^|)~sX0m20l72q4Z_CM1@3^L#Ztd>~?Aw
g~1-=jpS}fpZ8@gR6FaccHR1!r)4Uf#{9ouM4UZa#K!uMKfSwclkgF0kDqt1{qJ}%o*=duWNqqe-
UHYScH_#{!WSXe=j3dOMOxYFV2us4lU_)H!fAAxmmg!SXNPdU)Xv`9T$hqjy*O;x)?KzD;^2y;)qT-XNF;d((>?B%9P-
u?iKUaLI<@-!?;LgIcFjvouOR&(6r+wv(Du31&*6)Y)5*~G*7{oxh0<0&OwuGI8{B-yyfo&WOu>i3VI$-
%w35*?yth0~ZRQM^ExQzh|qn;v{7{<1`!<I>axr3GwFWBc=yhbHI$uPjsXB;#4?ehc~4IHX!VfH_3+Aq`STC-
V*F_uPmxn3WH5>!6m-
g>xUS&d)=Sp0Kn<(wAf0>Y>#ZzbZqeNS?`H9)g0@+}pfJp_h1&bn}5TCGEpJ1u%nCS(dEP8|pY4;{KrgCaC4CBqCHTe5-
(*1XEi4I<!xgfyzwBrWQ<qyhLdudG=ct<=b4SrKLc4v~GGxPvN&Ur=V#2cG|bu)M&jzZUnpIeB**WULF9(Nt^y#pcj3XTM*fYjcK
n+X&8Wym^Zvnfu?qoJ%<uU?Q;xXH)|mEiirccL)Uy+XrPuS1>crlmp<~u1+{m#;j0<v^>bEt&;I4DL+}1ysq&pf#LLWK==_{{?{O
{Z2He%mf3WX`WnuB3M$uFvExoq(g0L(K#gt@u*^hp&o4ulP|7=?v5@?56Z~OZyTd;U%w$u2Vj;OCLE-ucgsmAU)`UX%-
0|XQR000O8001EX6y)NQX9WNNNDKe~CjbBdPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KofWny1uWpra`E^v8$R?BwVHW1zOE2iio
WGvBk+Ge3f&Pg2S(K@k@Ew>9>;ejYfLQH`S0LE4&ozt)BhxJQ315hL-yU{`<fjf5|m<JeRe~J+ld@5ifY&rv*=UETN`JKvgJ~qJN
>f#i*8iN+L)XLzKkNGGQV8y+S8Dl{((fJ&bWKtqRBnilQk!y=mD!1IqT$v!K*0k{GnVn}FT&aXfc_C^Lm-)=vq9TstG}mGSel-
=!o@eD$styd$TK|8XE3zjDlJ_UC-ke-
qLLZjw$_U+c608U8<MGw&E~l^k!}tKgJ26TcuOqe&lEH_;=}B^Ng3?-`-gzN25o-3rN}Gx6&qu?jM`8T*W%Od-tsJoq0WV=ij}K9
hygofU{yiDIdUv_a5di*>X#Ztctj6-
&YNS`0Tv@%ET_1Lz4_8K{6si^1R;HO)%`nbFuO@kJ@iEHs^!96s?~%8Hbvz?#?F6Xz&BfXIV}^$&)v~ZFV;2?aO67j7VnTOb?B5(
dbOoJwjFF`Fj#v}~!B|Wnp`%P}o>2Tl`s;zQI)d&IJ$uefT1KLcm9Z&DAp_J%8&MmAx@Z&i{Lt;9Y27XvR%1Ib$@tXt$<i&kR^UD
Rje3l}a_Tz<Y_c(Ic7BB8Jj-}t1n3e=AfJFKcq;Hsft?93d@dl9N_6N`!6@VE)-5=JNBz70d~<oDhI?)A9*@M0x-
n1PA7Sxj+cRI7z8o>&vIyyDxLK$a=zwNey?An|z3;V4r2||~4c59$?e<}nIz#pN84@C%3L7$9BjqfLY8?cX6TliL30%g^HFwg^!j
Mt<_V)KlgkBB3N0Fy@Hgk!={DWtuIMF)SP65nIW5MwN@j%4_xrT<tab$8XDMnJ+mXULQpQJOc4U0(T*#Z8x@rVe2IXLLRT&mD5cH
p^#VazIrFi<h618Lw>uEh7Ob~q!9!OA5(1%rR%GNTU3Do%eC&Z7;tv$y6&-
#hh(uY1$qG_q#L%DKo(+ppSVe4I(_Wdpw&TI{u1|EGh<3q+_EQ^OS4eOoT1bok09c2NkIV;&G!T74XkJ*YcCkU#ZWp5oJ@XrDThb
8N17LXEaodQRB2+wZ}$O|TxaHn)qPT7+8+w-U#XRNJ;s@PIcPA)|zL+4jZcR2}So?(+2u9)@prEgyCa9OdH$hJxR5X`6u1m<yx-
@nj?w*NcroJ1$Y`Jt@_#!Xf%({VOapp+Zs;tzopV!n9m=llOsc*GUCsnCUYuiVS<rCYjvWK@sLj=A7mi^|fkp#YS+Q&O&0YYt*57
twi!1b*p>O6`epl)p=Qjhf%BOH;jzBKHEK&Mnx6W?cvbaBr@|5OxwHNrH&mO`67NGMUU&A+Z)EZ5{Ert|Ni|C^Y;4WMl2rPvW_yQ
t}V@a2ul}_HMUjK=z~KBJ`P7%yX{uod(IB*yXU7@?>>A&U9F3XPiKWgqR;9}M>W95!sjP8kbaZ)?5(?(?B2dWTC)kbukY4f44SlJ
;rqeIQ));E{wA~)W4z-4CX!Uu82#<??9+a;Kv=H>p~x&v6t@XqZ)H58bCoSngf3+$GFpJkeX`ZazeMb1t7cSijm}$YYs-
d{1n6FtkG|mDhc%6k6*@1_YAFovFSm-&O(I;ZrRl`gl#0C-O4^_v8Jft25S@2HkJ-
AjP1nqfT}@jy;-C>zp;_l4WJm2seh);*Q}UPY3UyrFh;Bu-rZ{ub9PhF?uz8tTKf9<7@BMs=cQm)$XuV>y_*zOW#%Rd3i`1~S$;V
^q^_;ik`<7#_dss!~Zw$KcpPj1j_~G;O0bMtP!P(g<Cb`e{;6G4H0|XQR000O8001EXFoG$g@&*6^wh#aSC;$KePjF>!L1$%dbWC
YtFH~=DY;!L{b!lvLX>KofWny1*Wnpq-XfAMhjaTn(+cpsY?x!F)ppjZdPCE39VY$eXGzpfbS>kLMT-Ts2+Eyb`3PmjmJOg`(J>i
~YcO)fIZaOT0V~afg?%(h3C`##Xd`?Qv<YG-!o~HwHQZ4TBbCwhDeEji}a1j@IB2+*`PL8fG$UT21g7cWien=_p^_DWv$ZWQ(R3-
UrMv|<^r6Np-Trrj8qU`nT+FE64{abQ#64&Z8mEh%q6?R8G7l~Nad*k1)PiM#Hr^i2ET%B31VYtX8uO*IFT&U}`S|uVNV{pg(KhA
~XPYR4!c0mR`0)HClQ^AEk{*fi3#%mT^xiAbr<T7I_90TMH1c%F7+&nefX1AwDH^=9*yPHcA5xQ2YC<pyMx*Nt2Vf?Iea3IrbecG
FypB|l@-rR!thTfH2?rZIIK<LNgyPx(MKJ^d71L8gM`OL|iPq(1(=JfXNatvPpAUPrzNy<IBw@6u8MpW{$O4V$}=;X_2`g$$-
GNRt(3!T34&C<vVU%&T<eKy()5aQMcH?A(OuTTF6Y$=kW;OhHG<D;{0QRoom-;5{-
+?|}fBr$paYFfqdDgs+yp{;(e*Ngd*%oZtU!ozqENU5Yx_DA?_5-
T|nQZ$_Mtp2d9<{l+9Ab8IALpYEWUW2(zo@SLyJq*tasE~UIdPHhtLz4zA?rRC4nHDng4RruBP3B?2WXW5;KUBHmy+*RJS+9E<Ct
S(AD!fC#fk$0nHj}D+Ow`(={XX>vyC9Zwl)TXg+?eQR>#sJ*D}Y?u+km7=mOwnA=C$W(QmTonij+_EcKvTUH5yf-QeI+28vcdLM8
qsjHL9`Nk^|)?Hf?svC(B&c`=FILjOzkTtqVxEa_}F9p%NopaxTCvu22Nm;iqRTLal(#p8}$j7Z^``G=YmM<B~xJjCW3OA&uy(%M
!oYgxo;WLzzx`FcH)zpb$?3zBa2lg?|fZ8;PiRvxp)gi(?Ot_)coI^C5#^iP-Bvcy&2wHv-fZG;yD3SEp#9{zZl)<xLJspYRlDNo
lL9;}yzU-
98ybmLnbYbIIAgOEN28^UOZZvOKP!taUSk&ek+pD9D9+f|X7mrFHd@Kgm@txX}r7=Y%Vkq$QcB`Qn~noQYcVdYD;d;Qu;*6c}>cG
^?0-?BF=O5G-
bjK}tQ)j#*P26Sdj;;R?7y+fG}1K$|+mT;u6)N)Ij7YY!Ed&j7BwzU@QcjEAQTzLqfLfan`&nLpP2wzRc$M$YQ=cC(BAwTOx0S!o
a_)7G?<%{fw6Q_y4-sYQknd3#{e56_dq+k+`|3<{HuHfQIRQn|n&byB{hL$%tsn=q|;v<DD-
h!gE?T%WbIx~D~BS#f{6H=;XG9eHi6za91)d`G@zW(?xcyz!C&#sP*7&X)Z1*WYAggR`aRZXGG@r<Q7S2GM@8puoLiv@z<zlw$N*
3^m=fBcqPNjwNWeBerX|<&DnqcX?x<TYJEk*f4%HEUPSI@_F<NQfELmnnIwoUU!ZBEL#1LRd@`)!gbC=^?rA!WA(6Kt25_uJhJjx
EC?3!nu!={Sl6p_#R>?MD`0M%EL3-D)^&i~M;Vv<fhK-4hMgGceJ4mPf#m(l(u$u-
nM(^ml9KSOP|vn77kMQV=z;;}=+djED&BSFGWO&h1|);1=%s)h9zY@1hG1L3299dl4)n4;TCU_}iG&1sbb|c>VPx}^Q;TWBs5@4T
txarjottAoU_7&|j5hQE?tv!L0a<efEwYU28>2}PAY+Rw;KuD(iK7#|WREOS&31_C@~lC&ui;p0F9U&zPnWZH^zPDjNw4w-
1$tD&Noo}QKyIN8J1w}ZJ2K37mXZu2hE{rPso*}18}mGVCT3LlZYE5FwxR8&quHLk)U>DiR&5w(0|~@4y>d{Swe5hx^sT3rz2qWS
U%(D_ryCRkdJ<7|qt1Jp2z^g-dU<{Sc%i57+(VjycIeziG-BPlp!;dKZAfez{46$rxTT#*ZsEJLdj|+s+V1JQ4XJG)`UrM~>&v^d
i!1QUdHph67A)hD6E7N=dE2(is3kqUwXZXfd^iHHk8!Qk+`$3@^-$_{80v6&uJ0}(X<Hn1-
e2de<Z<V<Rq}@_kvz7O%{TVw3gZgvY10DXIKwxueEyX$lr>%N6f!TkR0&7oY&vml__b-yV_Op|B#z@ZZdiZyiI8rCE|6(gyZ9Z;p
uh1Imo)fRWJlFimCd29@?}$g-
r+tpxe#7)QHBBSpsh2!9K8#703FMmpR|r8;7_dEQ)e4$Co$01Zn!=$n7>BMf|*ewBl8{DSBi}1m5P2m2zo%V@uyGt3T=qi`xj740
|XQR000O8001EXIi#Zfq5=Q_uLS@ABLDyZPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>Kofa%psBE^v8mRKaTFFc7`_D+ZlxaQy*+E
QCT!A=`$fds-HwSmQ*kB6%e_sVV*U9Z7cLw9O%j<Tr0--n?;Z%>nAV?R{^tu0b9;V?A)Kjptq(?XqmVdvQi*SsMbXs@Y@n>L&Pl^
>|-zR=-w1OW<9nhT5X*l`r9lR<^@A%2=FYRy)*wqxzlHB|ICW()X>=9^d>FaWeMRb-
X!;S>&P)h?4#ipQxKX*E<YHXVekvj{AKHCo4ThV3uXv4Y~n=Ef7{H%p3o<n5Uz%?anPg$i^3N^8=i>iwx+K*fc*NEU!}JA)?x$&s
jLK5*RCr7}Eq&?J0n0X1MWw4mC<d-m$6tlCA*R#_W}Jbt|dp0#G@GN24(tYa5i|f#98)S4JJ#o`gvCEFue?8e;b-
=prPOE)sl1g88iSG^$y-igaZ~Ir30&Idw*tWA4<&MeJDv7j(p2O)CuGTjCK)Zq(6mmFN$h%g1abpmxEi+%-}z?>OmE(0n)R-
}euXq{GZqd87&{mMqrC%6KEtHCA@P+slLrA9fp60uDiHFcu8y5#vC5I7z<;zem`~BkHNz3ZCg|nl>rRE_~!T&);t1o}hs306|XJV
jFhA@uQ?u-
VJ_l$p4|$5(a*tE%4@`3fe$1r?dEi4NWnag6a_l9ngx>7_7r80gG~Ug{7uFTDN?^5cr`(vH&yNKs0I*pLEuAXuU*7&o2?_S#r|#?
G+z6oI08Doe?vk1Mn{B8u%c$sOa5tL~1pPx}`?Kq6bNYv_XBorA_NS7S$)}kL%-
kr>Mv;HGQq2R|+(q(vYVqvd^5+_>1{lE&C=t&E#J%ZQQIs=XbzV&)*r43n4=ZTy5rBNBbt&NSoeHcA0+5jJ*B)^t2{pCx>VM0Z>Z
=1QY-O00;m803iV82KW9Y0000Z0000b0000_aAj^mXJu}5Ole{-
RBvx=b1y@6b98TQFJE72ZfSI1UoLQYODoFHRfvyID=jH4N{x?K$jmLsFDg+;%*)F!Ni50C&nxBv08mQ<1QY-
O00;m803iTPTu}fs0RR9M0ssId0000_aAj^mXJu}5Ole{-
RBvx=b1y@6b98TQFJEPNVQp}1WiD`eO;F8lgD?!f^Awg(ATb^QiCrq~G^x|n+cZI%7@CPDSz@N5Y45%S*oqHH?C-
~R5b<E$41Cc6dOZ@bg{~ucv6Y*<E~R9|IRXOY6xd#4$&M8wW?AoJ+P3|~lc%-
?eRb9|2xBY@*4BiLQ&rM>`omArpj^&_HB2|ovP^{8NKn+nMHn?w-
b%jJdr}F)51|I7B^U7U2!VZ_K@3l^ze#zXDAhomW0GJAh(!_YPsigkG>cunXpFd0gK1AJmx7`oy>@Bp247c4z7RNXzqBF+$q*(Z<
9q|DYLhwPqZ5-
4&G%ABfjm3H8ql6UNb*KqkZ9+~v!)R7yJA(Pkz@5=9yiivz@NK*_e4*hllG({^KI3>?@*zXPRoe#W#95ijDc3#=C%H}Z`QlaitHC
qO9KQH000080000X0DnaI%(DOh0Eqzr03HAU08embZb4^dZgfm(VlPy0Z)|ffUtei%X>?y-
E^v8uj=>JXAPk1@JO$ZF6XP3rFus5XZ^kra!bXI4fs*Lk3!6+1%BlVS(tak8mjEVl3K~FKKT%+*5Q!CA!YG6(Gy9%`uJK05{EmZ0
KD#tn+|A%Z<i6F3koA)n&@1PF*W8i1&uv`#kPwVT<sj%d<*OP-qDPa)S7hyB$}SVPVc7z)AGKGRY=r<Qw?H1`bsp#%&u;nC6~DIr
xK^~<R`B($<ezby|8TBxYn|Cmya7;40|XQR000O8001EX1eHin$_4-cf)M}!8~^|SPjF>!L1$%dbWCYtFH~=DY;!MTXk}w-
b1rasrC3{U+cp$_*RNpN7a3Cp6npdFVn&v3S<|G5(_upv*tA61Y-CapDLY=4|Gsk$sf%-Ivn>y?eRO!P-
?>nn^VwcIam%u`%x)|zOwHU{vO<-
TIb%wjuu5e&GH1&@D}`P)VkOfkS}bI)++x9m&e>wItCf@R%ZVEaBxWk7j20z4!b8YcubPe2j>WkwL{qvkG3%(P&8F8WZ=KW@&W=)
c2}CV-EHm2SNoBp6Xp96)B~wJSVk`56SrZ9h0CiycS~#|>r2wBg*}z)MFEVo=0L|_mSSR+DHQJd56y#|%&4HtH7hOjOm0mFsOsGj
hsVq^^4h_B@{c?Qt;rL><Sfml>Jo3)X=SAb1TF&Q8Z7NecIIE2l7$O@*EzP?2>lbT6Tyo(=RtjsSZO?Y35V?It7WjupqAbO-lu`7
WO*>O-
3F@_FXGTl5TT4x@JBT&Lq)=KWOqLch$Lt!#$hrm~Y^1f|esmPXOgiybSJu@KaaUg_jKc@}n}qXgRD9aTZ7a$~TAvKNQ!ZPRVls=F
qKIZ6PCkLyJC3$+5LJ~zY5by58hqAb$M2(PdU`UQ9nXlj+Ve4R?%moDtN-
@>A#uMck+2u=c^}O_zkh%7yFVW>_~YrJl#ZyLpkg|ZOrI^0B)1wm;uADyJdr+=2%L$a0@&OuiP7^hqi|}mk@R)M-
n?UdRL5Qt=buCkNm77Qtg-
3rGQoIiD3DD>0Eg<z1cVuaF4I*S63<NItjaOHMWZuE)rIgxv98{G`TmEL5F>zMTA?noE}<ep<0klT)Nu#3F`n|)L*V7D%pd_d)a+
d8wS>BvT-HrECT}xYIp&+rF`-OYr1mxdK5I0h;3WW)-NC~YziD%yfXdQS06kW^d(KqBdJd0b-
sl@`cA6oPcY;aWgvH2C*azjDk5UM<s^Z?Q5VV5dktz3MuW@5npzb>s7yM8Cj@_X+ub%{a&HTX4_%|#7ax-
BUGHYt=Z1j87`pwvDrkk>aCgUV@TWGp0m$HJ+N4@2tSzs-C;PnI=f~18Ng7oE}I><gAO-mzkO9BpDp=ZC&&d+|5naSnTsp}&5wam
d6APj^0oGVyH|IwAu4pG9;ixVP~@sF&g=7`BKjIa;xZH1zCHwHKZ9VSX?pmSjl!|C@}?Q5zDW91wgWjj-m9gJ-
<oB<5l;2P?YEgMzl*tyLTN0O!aHIUO-huvMQEQ?=V$Rc5{wm3EcI3NX$X=hn?3WxU`2NAlR4lMEM?9If#3Ma@QG<4>V>BrNrrj}z
nG)l)U3{zW`%EhB+@rZ5j|0NM6lxq2J^7uq&^Fp43cl-
GA{Nw2h5dM`SY*zrljLMv!lVN~f_v0r_m~lG>!mtRFhKe|l!knRE2&6DkD75`RsiigLR?cy2iSge!K<fpA<w(H1RT=DS-OhtJ?YE
r-n`OT~0Q}a7UDy_yGG}$8yLoaW_uwW52t_^Uu@L^9tV6Gb&WX%`S6l<0&m-_5+<~{}u}x8^TTsMP?8)e0T6-
u0C1GzzS8v{4x9U&?GJ-1PY<qPl&D-
2A3F%6@*egi7j_z5)8bTaENsxR10&=MHtHpv>7y$BPx4^})!2KmPjYlZ|(l{GNB|Y}AxsVo@Wm4j^+UE}}YP(jKH(IuKqFa@dmJ|
A#U%YCeJ@l!3o)+iA>P>SpH?U7&3c8+A!NkAyyYHAS;hF$P-
wSjyoHc+7e^%w)Q6>RXvJQCN!fH_LpF?VbB8J8#XipE~N3lT^lY5H=FfJB9;ELq;SPIEv0Rr(JQo^ku-
?O#Id&l~|?(Yu|(EO;hyrG9Mwu6!yAYx!>z`ZwW(xKxDj$g-
M^aH7$?<I24q)7+GWo_VIH4j&$3FSh0KPkO<aXHit96|SxG5UtK#9KI#e!m%DVsc=@C?s4|Rk@$nUI;;PJd_I(#2(wT@0^t7gC=z
$lpS1O!cA`jgA%TT-
85`(GP%Fs!Kj5nh<8~)Ku`d;vo^mFX0jyp!N$;_`<^yLc^`hVqF?OdgQ*Hjqd$v5x(@|cz#4&ub@xpy&$IK(-
~u>&H!$M9?@Oa6Z0s!w-dypWs5RKgalX9J99TD&u!I~~)K-R1-ZzYrWoH&u@MEh&{~@b-
M!>@9^z7&Pr|HG?V?Ph!7Ax_RgmVHs34<<|HiNl=7Z!NfyT-
d4rYU+K+IJUr@J6G3QDDWEdX=BHtoMe;wCuqQ3AdS1Lc4B43sFLgLCVg<>x}Tuf*roI7)a}0U!?4_4OeV{p1o03fAvlMff3H`e*j
QR0|XQR000O8001EXBHsia(GLIs#y9`~8UO$QPjF>!L1$%dbWCYtFH~=DY;!MTZ*pZWaCyBO+j88t^?knrp~q9QT`@`fw$trIv6a
MA-zJhX>8Khm#l>n7amg(~O5Ra5)351=^-
FpV4gdlmDamdVKiEt1;NaYEfHzIOV_CN8+OFYQ#>8%4H!aJns&4aE)Rmmg%sY9g3Q?QKqTV0OZ~CVcm*&MUvaZbUvc9?!)s=bNUt
e{tC}$hoxv0yM7iyn0zbwr5$G5p?^UIRY*^9g^>DQZlzehZJVb$`F?M>cDv*-
oA`YCS+WSzHpQRY%|3u0f**+%ekO@QqI@fw)3zr8=nUi@(K;;*mXem`f&)nU%g4ttJx3I3F~EiABDU!Ht-
{NeRkcJ}Vw>+I~+o0E4R&VbzGpXm)ez5j3qD35<U)fmzgiOogDee%_tIeRH2vb?shKnEM2u*HnQAB{{4BM`)CTQ?}cy1IdFlrm?t
XY761fjT718_whw{$9`7W!EyE7h4o-
(KQXPTGsG?bX>M<n*)ihWc6*u_(xuJh={d$bH&?qmTB;;FtjclMVwm>F4)p}A1mskde5u;%3B@H*_v<iu56bBDa6SvnPoq6310!7
R!SV{S5Y#X&6JTM3YLlLroQHJ(SBU8v$`(z_Hzc?HcA|e-q6l9l8b~L{e|fV5^@VzD%fwxYASh)_*45Pp%u-
6mg1j=gKJeR$DR7ENqwRM>vmvAwrDtRqG&+=kdYtqYF+XMC90j{{5*0vL>Y>rJ(q2x?Dyhg?l1~(FD?L+@&k5^;wO_JGNLH@HkX{
y=S|(Py)l?-4YH_9Fo%l01J$Xu=}av<)?lp2D-
=J_&T<9L+HKyl*RS75^{oJsS$uh5lDvpj`HrK~WzmQ|ie|15?(+sdwCEtXF_?DAcW9SngFM04Um|%;eIwSKm14t-
Ls4?Jt?O$=I&pNw-
Z%WHH(dcjY6`CQVqby}fX^HiqA5C1P+V8pC5N><LrN2ap_c6w3MB88mz$$EIa>4D*tx=$ZvfIm^&Ki5tU~S~=y9-
>yppirPML*Tqs$^R5N6%!LAHE{?C$n0+tur?gusUIQhmwjOJcN0dO_(f80Z|V1>WH+N7TWWUgnFyf&k_&f;h>e1-
R|yFA%fA$|Bej47wFu!uz}Xd$NA9<8{|A*ru#O^Z#UTYcPhT`iF@6Mz1?)dN$13dn`ec$_K664_s-
)OCT0Obg<|$aDLHdS!|ag+PQt|rQ%W70}Ny|0r!B!CRS|8c_}0rPo98%NRkAlB!!Q?kRVeadrU|MIXw7iM3E|xrGj)<I($EZz=d4
8>s)k>6F-
d20bDw(TwGchk03HoO9Sts(6WC7MYgr^RsXUuyp)fu=#5<OX{GJ2gD<i7!q?0f%l;uP>syulLU0Iv$VLwc2~!qAJO#Aj`!X*$Bv1
6?D8aR5)$PXD+I8n&T>#`-T!}V-OcsNMO)en7{gjs-KWUn}i8m4C<h&G=N3<8-
S>#_d_fZl`$&&4uSPEVy_VLrU?D5|(Li@%VM?eKMzO9gu_S(DxF$G3S3HCGgckF!EL2-47SrTy#DG0VyA&x?Dg63hO@c)N~iV-
>{i!I;f6V!~jpvr#U$3HLGSD#LlS#2oV*HX0NhDSQ8_jR4l|4JouHmvTTFdYPA6(-
@SrwbC~2_b^|gp)nysu4*eoef>ivqwXRSLS(ZutFrVda05)-q!6aQ`hh{$;CsuiKsMloCMtwt$-
3`nq~Mh%kJ5_=0w||REm?Hp@BI4dM8MjeWDzf>rnoERvM(kK8<>6_yMXlRTV<zM3jI{9Y`a#;!69N`T~rVgx#Y#BDAWE5LL%P4p2
~e>w8cnY{7H@gaUBaL8r@+zYe7)!9k#B#295w!(EPM6cmkpVTj(KEur120Hc}}vD@*rfL+Q%>hc~|HhuQ+6x0`yj}|ojt5JP98>$
A!Uovne`(?+agxVGmmO{4YVSCYQJ#;cxyNZp6m3v%5vXi6b^a84GxrZ3_CDguRb6_h&)QZJCy-
J}p?jRu5<(h%$q4_;HoIz;}EKAxM0?oc_rEMV$LK4dAK@}0qh?4xOeM(WPRj+<y!DGJ;maHfQqNTvB*7iM!b~`ZYTkOcd@H+`b^$
7Qx{1NuOCL|0a(@{bXb%-bLp^q9DV`1Y*BB)lm9N1c|&Z#H5SgqJ)Sr^m-D#p!7L%J=LYjvi1-
Q@?y1uSU{!>iR@M0l~oiLUtpJD?lPW6}LRYz13@uq>+83g-
d&dhH7&BOGy>rU@)^!o+HYtgTilJ8o6X=zEJA+Dwg5Vu*r;y5o@^TV_(Dfac&PMcJ*DBDXzZKmae*#;98>g9j{~g3;_5`!+AGZ}V
oYya?LVOHqpUz@U)Jr5Z>;-
RsN|V9hsn&=$+GZsqc<>7bFNnSx^nq){9YVn?J0h3RYctUhhqcE3PVFr_uV<TuKLg15ysZ!@vRFwuJ1#sexvu$HlBN+Oq#Iq54+)
lk5sG!|o4#b;5KIM)DBJ?Ft`i1tiJ02d=0>mkb1fR!RgT5vV9jP-mh+d#bnL2ju^QDg(_mmBVz1K}GnMMFy4?P(}9?SB2%PJisvf
T+l+)!!tj3<Tw9WFQh6+%!W?l5u1h!}-D+XO5}VnQtz<Y3CTQo*a-
U9`4yKEzVd|{hZXqU}EWvBrqiCATW^{Xb6;zq;gspyxbtSX8s3pW$u{#<n-b9PJMvccyhQgGFX5RalBsRR1b$++BYCqtX2-
?5TnAVYwWSEu=;T#<)#8?D3VMJU$9$<y{f@zUH=1+HpdyPa?G=npU<*4?_Pd*eRA5zuQLx^m3F4!Sgq8*tJNHXbxx=`1j2elX;D!
>9twf}MsOTTr~+KM6i$7$=HsXn&_CbZC+<r}9CLPl(O3P@O+fV%3vkBsufeO9hGY~OzQxI^-
ZB|$FG9Lf@L1p^junS<jcyLMkp!kUnvI@bOsa$jA!8y$j2f7(uon<7Rf_m7FXf}wg?0$397(W=oGNkMu7f50PEKa>)ru&ErI^cAd
%Yu?VRZ%32F*eO9AxqZu?4Ugt)#M!KKnMD^a!09vWSU^y@X&X3hWk;KsrMaSI}$#OjngyV6Il0@71c;I~Xt|z;P4PlQ`HS#-
E89Zg>MdNI<6fi~e3kXea%1W1j<?3488Hj?9n=Q9q54z-h^qNTLA|&Pap=J!i3-
JCe|B6$yA!^AH7u%Avui3`b8&^gbmcRG9t!?KR@1it`#a>8(Y%9T)|)=P~~XDGV@Zx6SOcUPZ169byCO_q%io4P!aBZ@UN6KW{$_
1w;L5NaII?Zx8Q%t~kTo9TQ82{SZYETBb4DXyf6-Qz?uxWu31xRT0JG1)ZN}R0tRpL-
q{n6&+=M+ldmS^yLdM4T$~b)C0>{eRPZ=TwsuY|N6uCuijEczFOhQEB;nfEooaBpa}LS`Vi1ic*R>HGByL1<gv1C389^;E6(wdfU
82{LZu3O7(oZL=3rKHGiSt(2Ej8dsIZ~SLmP_&AjfhH_pk$C<7?jv^|^W~a8{r}V~se?GAP`)z}1{V;9HjY?sA>0l(SHOr`|z85_
rg_M#@ax7+NxZr=c?VWYbDa;y70x8IPLz%*^{jh_xfIO?1~&t%qCbo!#U<^45Astv*7)W$z`V^vfhZXGh;3_(wd|V<#W&;hw~I!!
5vYQs{{)FrGLv-
6L)L9MaRZ09S#^_qmMbE`M{xHgv&pxoEUY2G$9AsEJK_kI2>mHF**!X#j!_U;sjm1(BTgnY%sQi0&Td7;gzwH6y~1Aie*jq&>C+`
UpFXJJHqMXV_Ia+=KLuhRSGdv$rPyxjM@3^#$}gTY1C}Fg{g@K08CQkr|v9#12$4Vg@$)(xZ+qx>eU8-
u;KB3x+b8Iv0;0iEDGye)$8Npkjk~`a;KF+T$oVmsWufkNR~}YM3yAxW8C{Dlp_&z6WmI$3B{{+uI#x?61W)m_%uSWZ(n_BNS)DX
}+h=U}4}r8qZV-qO=rNK_Qh?`j{gGxBNlUg3}ljotuH3*o?t{C&v!Pv>2u*Q?~vb779-
aie>}Kt<#=3<Q>hDZE}H=O686^Y<jK;`+2BL)qw>^Mu%21o|?z>wMH;MB^LDZKBKD+7Mm6zhj4~<usReNI`qI~)L9#1jsv*;AzgF
6#~+Gp=cI37slj(YVL?yz^s5;pIR`b-=bbGsr_L4;qdlINUKi|arn=#fg9zHU>Kf~K@}5c~Ggpf2p?42BG-
0*myoXSiQpO{_5r=Lb=HpP#VK4%p;+YN@8dTdA&5!C0yWJkxq3%?thtqT#s|tOP5Mw>7&VnG0<7B)5Q^hfQWloQ9w3wtL6!Z$w=4
ax&2RY==^0w(JbzV7wyZ^SBk`M|UzFOfwNkj^Ia8qlrs5jL}pEk=8{{2^>ed<`KWuu)vD@y2$DLH{^{c{g6vyxZpYl4T+qxUZdcZ
uw2g!6p97+rgjHo7%ue_+vn{`K$3%eQD9s{bJkPQ@Z(I~cLpv&ZoRyRnQ+U-Y;oxG1z7zmlpzA3jhDM}fYGokMedw-
0Om;0RecwRdPq7xHZCFFNQ?G!?Ls{fRl*{&sE{s1OH{SuK9XzD~mpRRYP2rj~M~<QOS8f|x!iHV`46<PEBgskG{rAMR;7<u0pTTU
!NJX9gWrUtJhd)O2?wuRmj_6GzcUSOEr#fFyUz%W`A{ATzoNNG@h}9TvGtkRvj5|BUuz!>t|>?U<M!1lp(mQTagldh2<wHP;lAY3
xHW;GZY=iUAjomPqcOXy{3!wbDeH^e`9pJ|*g0OXq3EIC1@{zeBOKPW0=Qk%JiU8AT-i)6#spf_-
B(ocHGO`pWaBpOctrUE;Rax=tIm6I#glKO)j~x7*7g!$<Wsq)8f%vxsAZ0MDDKtF9|5B<d2<IL$upfr(1uf7MVo{g!IkEa2xE`(p
~-h;Z)f)9_2|gt{4tY24oB+62#G<aO^+`WM^t+pIB{@yVI>e-
TOXA=`wvnFc+Z+SpuDvTv;sB_LqE`%=*!)Ck(3%%*1qs#>fGDnD5Xbb%cZukq4|K2W+-
#N5j$s9}bhnU7OE?E(|#Pjoz&+QPMMj|`NixSe1Sn?77WYF2i{farA0cJTY5q5nXcifjk*_g}1e{wW<P5T-
LYi^uK*CI3?~fonglDDdR)#Ij)6!`L$6kwm4pdRngf6<hVE<en#l*f7&*_L9NG%D+YR#F15BBzrfjrpxBXZdDD+-
uHNM#onCyoz!=!`v1kTZR+l7JG=)L)V`lO_R>s!Rv{W(NYkhsi?Y`ATN%@cXg<TB9D6d?(f$iiO9KQH000080000X0I^#zNY?@Y0
3-$g03QGV08embZb4^dZgfm(VlPy0Z)|ffcW-iQb8ul}WiD`ejZ{r*+%OQm`&SG)+2A_Yvar2`(3V07Z77s97_BwhRacgbBqzJ1`
R|>Py&s`XTOVv|H1p=o(~N`=Up6wJf(_aMLj>&uqz!^L79n|W;{pbmHnE0oBi)*eL3Uf?)-@=jb!>zXMWKW5p>6e;#(-
@LrXPGrAf59`CgWW!irL0d)~u!whNi{A|Av;+M%oXQ<6yu2c5~HUez>~)^zr&VA?cTvMFI5WxTf;~k730B(z}GaR1}3m4FRLK57=
_vl3xpmDOB+09i(xvc*hKCw%t#lRNZH!qFh!*t|)v=n0Zrm3QUSrQ5>w?gOfc%8PHP253C+^kL01jxM&nsSt<riGORJdGS^#DvP`
9F=+6vgRW-O92z-nf%Bq<;m(>&-
_7gLH!b~mW)$_MGFldu6IYUD<7*)o0@X_pMB;0j4B={=rh*u%_@Gso6_=B2KwXE(e<s=@<aFUh26E5jM&5)IAOl-Nq%IYkoG!f6p
lv?B-<QVNorxx(U$j@S8KU2(bCm!fJuc&dBVodtYTXA6e7)-*yP^B7a@5K7rJDj-X1Ov^8OHIF3hR=!@ad{g?tVu-
^Q|q^RS)D@8GV+TYU!fL|T2{5wbd_D&EzbM)1xIgH{)3;HAnoDfpE&2H?Xh3sVVFZq;DcEkCvEOqHdB`%**nhUXkUZObARm9iBqI
TC0f*-
<ljV0#9EFvm15o(H9S36$3x~RFzyh1I^o%H#}4;*g1C!&f~N1(jyB>e&gAtZsCcnp32Ml(3yyrAcoI9QRNH$sQdbF@7~)5?M82Zv
N9u%ODOO(XkHYtIi!D2p|1I&cnXPeIm-
#YlMrX7^HNhQ=C<%>Zr}LoM9;`_@tgPyz2cf^R!?zh9#!_4;e7JC<wSwhkNE0);EE#AaFXqWOMJJzQwOIYW$Eiq-
eko?-i-8i~ooIe|<H}5_Dt-Y_O9KQH000080000X0F?1uCFBbL0J16o02crN08embZb4^dZgfm(VlQKFZggdMbS`jt#aeB1+qe<_
u3v#N(}|eKikpwBl{WRIlT35*jO}zfqi86IglwKEQb&NcH9r0K?k)flASqc%d#z>?OL$o<cAtH)3o;0T^INW1T;xhTstNn)ZzoG0
--(3XrcxE<mf`<`@jPLhvbawZQL?p=lHUlntkNt=^PBNtuvnaH5mz{Tv0!&XY$Q{+f(<Jv$`RvIf<&IHkZpKcN>;2`kqcb<UX+rn
w8&YS4{%CcE$>nV%KVuv7PLxa)|4PxRb?(2$C<12hP|#;eT^!vHwwh4f&^JjGZ;b2)O#pJEYf=+$Lxzpp{E3`O2zK-
;sInYi;Bh%l*q(Q$=B@bCsvds;+B^=h-Fz(Y{r8i2nK@{EX$&3Re@?Eideed6d;V}d7)@yaxk!MQZ-+<d7KvZ=P$CzwWPSnG7-
}}D=HByUS%ptW7Qcm=F8ZQ`<ZVx;1NA0;flu@7+y4TY}1IXQjsNkpxWXjJLY}9HCwt8N<l|GdpKb5IluUF{o!BN(e=f}=jigo`Ni
c=(fP;smsca|zWj9lG5UD@GxUA^{J}KpvHEwYg^#a`BCAE?kHKK@*IK~={m;%FcuYu?@%DtAIzx-hqym6}+VeS^>U|B3!J-
w9ar6`ihcsVS>ov#uFbjsG|F9V**sdCELn*RV$WGq1*Mk4%bFB`3Ua%{gnS!C$e9L~V3MClg9-
z3X)R_GP!U55<W`HaS2xM|A75q$dkX0E+)&kQN1L!bZer)xvJMmKri~=^B585qHL0M!Xn6RLZxM0Krig5TkVXI*FftOhd%6YM8)|
r3HpWJnK!EO$Ysl8DLxmF19f6<EKm(u!Zq}d~3RgN*YSj6fvdWwN@qBPkp7URIReiWs7s-
lRjK4Qsof<7HV%!*a|Nd6i@)ZI`sdF2ZbNMje$I!cz{)MVLe)iR(*e`)oCQ0RjHJMHnEoVdZK-ESgy{2BTYa?XIE+ZQ^UyAxZpF|
+>((iHm*w?&(Qzmv8%SAl0S*H{%I^hc%Y$!)o$I!Vt8p6C@0ONU>Lba3W%aVLPZ<OZO|mRrWN3>N*h5>gT2D*y(`VlvHRL3|3pQZ
PsgMR2gvR0s0>0Zh#wc&chwkCSC|Bh=7!^2qcy1~STrVP6QX`Qs3_F+}me@TcJj{?!A;V=Ul68D4KU;zL;$;QW8`tkU1Z-
k3aXPyRrEFvPgTHh)%)z_CD?!{7pp_x=VASn0D1e8E;c%><bLj}n3zWb|(3wCzToJm<v`Q{*yg>UHV+B!R%yqww%8$Z6z51*cm^s
ew@ddvfuhJ3Mb{ogUz%bwg{Wzq>w~`_|D*cy4#FX(z$SZ{4UB^_|!YC(^0|CV4cNMp`$2m7_d<l-DJ{7sq*>)aVP~p~q(Z-
hTy*ny!I$DXG$3Qv>0?gO3i`4xtPkL&}_Q<ZYp>p}YmA&i61Jn`5G_d@bU~H$X=;Xgy&|NGzb`?>v*D*;Y5L=mp95a!x<n{HHu%v
h!n@01^kY@ebrlo*E0Zyyx0tXpSr+3-=F<?Vq#9O-
&`HHXK+Usg?ZE;!6ppg|0Cwycu@(K?zXLHhNcfNA!le_9W)mL?Dpb^+s+(?p+bRavRxjjE%EYiIQiLxaV1W1!t9Ev&@KHZF9vR`w
o=aPzRu)9wE7c(na!RCIA&BpaS%nP2QfK&btcW=Kw~U9RXGxV+{9>#7}Ugv%D^10XvO$!CoODqly4w)^Fg$XnVmviyIzqS&79PuF
cb&{Zc_*!FA~esRw4`Z|am-
*Pu<pZIWGG4>*QuqZpa64dZ$$f*F}1Fin_u2VoDP)B_CxI)e=G+v`&Kg850S)2!4NUe8g1>)zl~4v0+?o3DGGtZm-
j%VDoTp|iI}bLtjY3GWahs+Oic23D})R98u8v(Eln#=xPyF2WDOBF(E7145|;i{eD>5UQR0ZJNr-
8)mDi4r!4<&~_N$eh>gn6&6ye<mhXpXy;L<Y3XVYjaah!mIRgRY7hT-WuE!A>xlAE-RwzWIUa-
tYyI3nYRt^gxiLxoyKgCNVF)X-N59k-1Za`21u~H4jRbN*0CW#0`vC-wfrVhsaOln)=_SH`dOQS3P{GMI*gJOWuZ-
75Q~ZB+@|L~w#!fn=x)(SwXJn})Y$rq!W`hTE_<M}xi6^k9K7PTlQU{K7F6S(H5i+4hE5#bP6EB0b)_@{}FW9T$$_?LACW7d*OgG
UwjB7rssm=D7-whs*Prm)M+brKPQYkhW2Sgu{G>XTKh!tj0uE|EM+9bTw+$4>@Iib8cFV^5-R^-
_hp+VIws0IZ3kmd;(TB;N(;5AqAt&qC<HRbSsr8<hMveeXcFag)c!1TJTgb(>*wE~;t)rZK3MwoRJ?3kLZt?KqR<#lrdBlgTGh3l
@;Ds7>{{xGfmVcQN(GiuEAB9pl{-xd_^+#V{^=ig-oC&JpEfUe6CH2Dp<F{w(51=n%xQUG~qZ>>rpZ|!Z@xOE)30H*-
19pXiP_oQm=bfUL9hbq?qbX?!B*@iyDg`E(IGr`O6xY7B4;SyM=xEIMjV7{iJZrB3S4;erF-ERp_f3F(?x-
vWNion>jb3L@dv#v#$^{*b{Y>ohW&NA^Ec`hGB*=nTJASy*%lu0KYq-%7Ljl^n>+Gggf=4)?--
|+JP60>_QGY){+KAoDj1KY<d883P^&)avaujlXD<m{Qhi)?36H>-
1J_3fq3sv5Oyy4z@^F|r$ZtAw57<6u7J+s_i>q1=kLbzJP%B-$pD-WWnAsu}3b8}@cE7+?^Ywn!DtW21wQsGhl2qqG9GRJIti#WW
fapD?MS^C%W7S(=Pb(U|s|q$|XP@vO*i=!p~0jVl;0u}I0%9QyHDDWrbLL!4y9;5HsB;6fN3m+1x*Q+?~ZE)tQM>~Rg80$zd2`r$
T>Z#8D%WYzf+=93R}M|>-
`#)NQ8*&Wi~BML;f0JKIuP%7^&06WFsbA{h=MPH}B`N0Yg3l&4gha$?Bbk5CU=Bm(8!$Cd#wGD!PgmZdJ%$R4H^z4Snh^V<+FS|P
82z%2(rox6U9~gyau3S`?zWJv)L9(sNVJ&Ecs|7W5wZPy(*|Xjnauv*;(%qarfjx&1kF@&BoUg@8y2W|<mzUuV47+EtKMl~asg#-
cGMr8JK7gO^_DIAq8X+-
YAc?$MixSdCyV*bOy(e_9p+sy#t24N_@FxTH*X0effC2YkEe7B6Gt}@z8$iDMmIsjgL31$vrAYH3EfMObvp3$*emnH<vj&t!_WYn
)mKt8W`+yDGc9B7C(RB4*Z}%(Y(16iN_nQ+4y3LsrfkUCFjPyGMkv?f7VCO1>(}(7mABJF6waJ7IZu5qS6Y0O{JZv=Z9~c8oUy5A
6D?^pfiHwU4oEV#|x&auO74YC#EM|!9`C`GAly244?b19#CoOOppWAVkxxSFBk=eke4l|4>9KD-
6_e?%QwU~N`EuJGuHgSOvgH#YA@QEhv0@4PWj54T;7B@!nkZzrT{%t*^#M60-
mNPnp`<`jgOIH0{Vm*&Tnt8^Yrmqcs4<682ck5}Pfs6kJmBxn$9VcfeQY|%fu*zy$trs!JnCs?)d5#{^S)doQ-vQIUa>0}eoi}?7
qz@)r@1+#$WhVUB!@L*A5F5B;`|8HL!lOO!?aK$i3wC|0-
<DG+c$2NeCVSvpi8WXTs1x@hhlEM!XXteGXy0Xn`Vju=YC%t(!Vz&sU*A2o-
nQDEz0n<7LsJ1nX36exhWo=Cj;TYdtKft^;kYpc+{FAygeEjdolU%8Ge!!@Y%r@AdyQIJ1~<w!Z-
I?9gXt4!YP1M<hQ(W3(59Vq7XbNR(Nx9}25Yb=8t_E_e1~U-82~56*&DCVU!sl5dPU21(`Tr+x7EuRJEGegLUqj`ozvU6-
JdHriJD&D&(cWvZtlslJlJ0k**a+4c^}R&PFu`@8mK+vh&0y}jvl$$`GbE0P)h>@6aWAK2mk;8AppaiSjVFn002c>000*N002*LW
o|)dWo~p#X<{#EVRCL|b8{|mdDT2?bK6Fe-
}x)%n7S&^rWku~@9K&PbEmbHlx`g>CCkZHF)Ruqh7uwW;Nf9e(dxfnKjw`ACGY0Tp(-
&2%=Gm1^m}?{JRV=%NReL4vK2*D?dM`&SD*4s)?$+uMI&B{wyFvtKg&(m=2bZxjV>?iuDrYyd1D$MiL}hb$J3+qx~!Tu-
^@kcio3M9ZA1$LY;Mw4e0%gA18Z8jZ$z~nRizZQ{NGMCEdh|byluqgCAL~OZCbZ5%-
8xw2F>Ab`3aDP?j;~nm23L*@^U6{A|FphB4^h#8nl&#ysp!o*i~6q$O#OU)#)8}h3{1(6{ryoUCV7Pn;Xga$|Bu2GCOMXofJ1RMS
4Il#ICw4#obL_NSI#U=H>NlG#-yfqitR7#CpB$+OC%Cwa9n-
s>W%RRhuH^n$bwVYwpWUUg<x7YhW(wHx9_4vb0S%McOoglKN;~af|kT55wz^$L0N093xKYRUxP14J;r2QkZ>^Eh1}RB_jdPo3r;9
Cx5$GU!0x2Tc4l2IXi#5es}ug>BW>jzdiZO#~<|1?~gyeQ!Ot}e>^$+s2crv{5O7kdU0}od~tgA{sVvb>HO@6^OFxB)*pX*dwg-S
K83N)e?ET4U(Zi|K0W!xf|@X%vkO@20Lx=!&!39!Ixo2|wz0q7RAnnaxBLRRcHNrqz^UtPUZ%wwR(B7JAlEllb=&Y)=CjR>+@+1h
V8ie<4gmg>tQ%TG)uNW4a(U+?c~0*b?k{KOfBpX5*)Qw!kMB+tHMq|@Et@-8d#`q~X+Q!MPR&i#71_F0;3lKd`N{Ezv-hX(e^`Hi
dh+h=2eA;zxRxof4Xo&RD(oL?!o6($mziwSylBRg(He;U_T>GW6IwBZ1QYsQ0$JMR0efUXtwLh=EZ=VNU*yPjS>25v-
R|dSAKw!ue;Tck0nCRt$L|R4pGTt+@hY$0NnKZUa`Jg2_ejUdoaPFG^OIIL6=<BQ+~(I^O{5kQyNJ8Iy%DKE)b2&sfU4Q18)SQ2B
2Y#M=JJwf2+CoT)^)Cg7-ZdQGloX%y2T$T<e&E-`7$FI{Qat^Hn$=#>APB&nMRcd%j6csJTLQhy-pfgY^MZu4qC0A3Pyzf5Pui%Q
Nb<fA2nlI;chSMWHK{Qu>Zt<2ADI31AX}i5c9vS^fO)0yYkJA+}!S~ylf3U-
&Fg1P%uEU4uFfMLK5uu@T<*>LQrE6ud=Q5{Gjc&1qvaN+xmWHW~#r>MUgk{GRrsZk|qhNX0@Uw40|s8Z!Cz8*vvg4QiQSO+!UaU*
LzuJ#KLHIh_Vv_76Y4F+5vKBWpPjI15`j=+5mDXn6Im}-
P`~Jl;R53E{FHXC1`Iz^t+;MXl5D^3<lIKWJx2<^jz&Su#U%OXdb*qOMH7IUaw}?AUET>0*RT3#R7x{h8tUK^*~1p@!Gu1w*pK8z
V{mf^}D(>uQov0Lbejoe8^k5<H1N}k&??Z7!-LKKO)ceaGb9m4LEFw-J%Vh$r$*cE>I?yD<4b19=~#9LIEcOKn=crd&ALsyji-
(l};Xd&1ijzm~%zRX}pa`gL#0@p+050L*R++vF*wY@+438;c>#Rso@YPtz+k8xo26o+cyK#q4w1+H2pp;8W{&jjY$9C#7_ZuU3Yt
2`6~&_CKdmJztO<YO;v-=nhBD9A-
7w(0f9CxL4wgI86e$bWKN*h<J#r4+;>*7oPhk^w>KzM+5s%3%o^e>$B}!k{t)6T(cCx4yD!BJG^px(_{AD!Dz3U5rhLVcj_W0BW3
n|w$1hk}d#=p)-1QCEvVtEbLtTYvfY(UhL_z?rQuu~5y~W7_dxL2fv)OE-
RUTQCId;e1GjwhfW5gN5DUby0ZqcTs#Pnwxd<u39e*c}!0>Lb*>uUv3VOpcFHaAY(5)oca@dM9PJHA1aX)wE$;}R}$Jf^$#ufe-E
zO@ES*tvk81ru!A5jyq&?^c#PMY|~IMO45|Vp~)Y3M``jBsKp^yvsj9NJ4%R8|*|{-
U9)U@I6DzwoU8FH*93Hyg_^#q>xN^&{EHaU-
U`Yn}cVrm4Bu^D2N~=8}$WxMu0@iri3D=aCSbV(TMzgb{tY1720oZWtQY6#9La>fN|31cCLei*#-
PH6>5=TWa1;BzY)k^01^owgh$Z!@^VV?Q_B*n!XiPW8+65uNn~qxQFo551y$nfa%7UJSi{6<8U|JTBY8k19;ZUlVlgzNwXl-BK?C
JYT5crBc}BjXKQh9eZKy#q@xJ(&T&JKe>ZB#wu|Zu+?Q}K^oS)ylPV+{(raAN64dwy_!zi#Oc2MBqVIgN)A`|-
m6m5xdf!80134cKSqnGck+<+QE!h_ecM^UV{;Da%{N(@N%;O9V$4FLg!oCPqwa(9o_w-
$qHlH!Kl<nhB8JEZLOkhQ<7fg?a1!F2o&1QF!RK$8;LLWdi7<u~yDUQ|dsJMJE1&kVy}=!`T5&-
xQcSb`e)?gs2MOD7BBRLPrSxP1<CI(gc4Mvi@2HY1K8`4nsH4(y2k1YZa>5Y}<<9_ct2S4bdFOi}UB2;|RXv^bf#mo1}iMR*HFPa
#kG-3n(6K|<r@f}6U0X0bt9zwdD!CLI7Z3uRWIRoDmYubfG2-
S@i!kJ2Xs0M|Wd%tXjT3GmP)j^{igcXkyLi|HgJ8Ay$64|w!%>uS#)J>tbGAO9qCA~8gxkW4dmgRUAoLny5i&#(Uyl*eNfQQ}JU<
kr^rO>_v;lKQ3GitBlxYeD8%f(D0RYD5!@xj9DOFD&{gW~3wvC-
@c|tdVe5SHFQ_(cz~OavSD;1WMEx>tvWCdl)Nk7CaLO)6@F8+hH~f-
aNpo$45~92{@e<v<3A7ZNaZ>z)G;7)}R9#^f5bx3T?C}e0ez`ErBCA!N6QB0qW`zGi?-
s;pmjaLvXhx>L{WRP_0A#2Lq>C=ddY<Ibi?~69(f)mJ23x53?^-6RR#9*3Kc0!%1&sqSj-|5{FZO@9L!ykC2%y4=6>xRKB8X-
O&35fgpb#OnBDlu~-(ArTRH7IvH3e3)CS5L~KZl8PbT;4Y>G<hZ_#cFluWsz=xqDp%={FnK?FM-
)<r#1QOOq=~IaSPl*|w$?M^k2udMKV-
0xc3r#0C!XzMbSJon9D?EMKLvrS2XHBhUHyFqUw>BC(Fotdv9VY;5zR^l7%x5>sJ1`VBaJUU&sA!kg`H3kSk?aj@g>@Qyv64C_7v
d0h1`4AXC_86xCrowv$g;sqb=qw5d_m!<9gH|bN9rEjew;g|AbdNffSmN`1M0=c^#f*C2-
4&+5|57C`#pvFX4NBY%s0?#TH*1kcpA_Ae)M73{KrIj^dzl>lve#2_<#^5bo+fF2}W`_aGk~j$-
uOM7W=URYX&iKhgudDpECw$;7}!Ic?#iQM|OZ(nM8?JgeozH-T)5FjN-sjEUXwrwGK6ujewV4-$2qi@m=<z^wKvbQ-erjqS&TI5X
j?1MRR|Zl8w7N`%l2e;NEFdr&5%ZeRUD#_k`p4*K$1jt;)*;NuD^AP>o1L!J<#a3x)g&Z2`MXYN_F`-
MT6=og+w|k*Ao7O;^_#<;9bo%8f*YOTMh}20UIM7Y9bhoi3dz6PWV=-oWKC8JyInto6<qE-
W~mGMhQ3kwz2WF2t+eN*iArI_Eo}Q$qNdEHOT9)uxzUe&r<ywVpQ==_xqeCv-KoUi6+<I%Kx{UMiykKJqU8oV=b=PF7oA@%7i@&p
vE+p<EnXyLku=Y|*oe?(}tjl<i_Pf#%qk;Ur?TXKb3t$uX0pSUEQRF9T<F<Pc09-
6FV=PQb_%G*?|!J0gqO<ZUourSwkzJ7@BF=ae_r1gN{3!U^`TU~GxZq7Vf3OPFb2h*z`!{C8#ARGQs#>UXNAr9aCZ#EqH!j8TgbT
>T_DbMMqJuq<KPH3Bq=ec}fC+yoLG<V2B@rkDL>Nrnmpl^(fMKEp8{h(Vo}*AnOLVoykz#CzV~KOkLdK(0dLZ$|c+^QxBVtrg@Pf
&^*?_?aHdR~8ylu;1YIiu4N1-n_%rc+C!{I}Hyl0}FJK9r_T082T6@I9&`V<(}r-|6hC&)1XTi$$5V-
#cHu|7fGdRJl8tVxkDNin=VZ=w4O;+hm0wX6;;>nJ76wM9-=v_U>#e|yQ>XZc&j(X?_eg?-
E1}PLG0@(e*u9%!WDEM%Ol~svthLw3sZLPuCfPi{D#+1`xF?u;V#9&>3oA}up0AZFmYVPa)Y^Fsge>f{A?U7xYC>b46oYM2d{Fg*
wIh(vUSF<yk)GQk*Rmys2!03pTwpoKxB9h<atcl_262BxdKi2<TyBRLQr#HiKkGQGHz3iz?71kj=QC|NWkS=u7Cx7EJl_>N@uy__
rhjIG#Phg`YFvR2RK$3Of>Cg${AFE@UM>j*6{}Sz_12_6HfhHtm?$ER6p$JW#bY9l|feN>%=cl34}~hPi^Fwd^irRjV132xsxY)x
#@(&^6*q#@VN9>KWFhYowf=WOzr~J{T!P|8ETi%|2<ar3RDs^MKy@>pv`u><{;074t?Y4p%eqNs{c~6EbVtLgbgyxxPGLeOEi4F$
ga+#CQRVYG4!SDHm;OA*O)kHo6CZ-j$!eQm;G>uryi3y{heW{8IGs=su%u3U`tP{)LrTC77^`$Y$m|?OVxqBKz+6Cz>9?rD7l-
W%XAq;Lly-
S{ZtSoz+20=`Gy=h6Io>7zZE%U#Y2fe_VKp64hxiq6x~c=hFq&@c~W6&gfJk6ceekgMKh0Rxcj{BdO(YrZ^MVzV`FM(0H{|>Lo>D
exqYDOom0{>82~+tm9_*yiq&woA9JMn)19N^5&(4q#X(D~DL<2+_c<85B+y<x1Ij4SmUDuI2y1VdF=n8$H<NQTKmyBmm`P2!5wD^
C)5iPi1N}C7V8@w{aMceivu}J91f+|tcXIw%9!1J{$PITS{fWUB9yHC&Hy8ofCQkqvMF&!hkwQrKNgAU)cJxORaRq3!*3FUl-
&sSx{*PC$UNJAK5=iLhRzxNm9aR-2(XavEty!Bu@Iz^BH@|Iq-
~!kbID82z4_7`!i+~NN_#N*P@J}pVQVnsNhkh<?^u1bg_`HgYM^J-
7yRxMcJHs^Q3(4uakXu~1NPVO0Sb1&##0fj}0UAJw%1)_Nbm6h4^}1XpwOSNCf1spae<1!Ps6Eh4Jx&N;LfqG5Z!WuGAdYTux}fd
#bjFJp&R0J!>YHP1<HjE^F?;uGIffsx%2<3JN5=HhuAhmZBh|$K=Jmw0!$Wz|pb~Fz;q`NP;S6KaX!~lP1U~6h*peQ64y2Y<64`0
n%T3y*fiekwZVQBU$4!-QjG8sl7|dR6I&*OEOLiC%IMV5e-
?QMU_WoMI@&Xse78X`NIkaS<mUkIGA;8})!ae{qD%T6~$`UTLkiCg7ZT93VaV*|Sx&I*L?NQU-bCoE25?Fo8g|^0*QzFbBCFcEge
FlD?IZ$<?e8>J1Rd?9xR$V}bQ>}3Sl?z2oCS7lX8i3bqQGI$kg(!&%2N+I2aq52M!x_;9_m|7tnk2%;V-
OXc>0pU#(J)FIa|I8^bn^qN|LE|1Sf%vr;H;O1uo4$AfUV|RAX#Tv1A;^%8uusdPh9!6*5B$Sfg);0ixY2>KSR0U;}<hUY4PA_>;
AAa4*nje{(KGxm%YX91(^8gw7nOx^^1+2EM}QEH*1!ku%GwQ-
@y&~EsS}>gAJ|c)~O!XrYfsHBU)`PUy0O>9rU4jIEg1Y_Qn0UzmuzKK`4Xns~ddh&jU?=A<OIbCcs~lwO7CrkBq0DiQod3p6Cy3e
`pN^Ok}(PFBl)waS^v<g#LXTg|G+IiDoVO%#M*qmjN+X`#K@R^u_y`yx;4$T=n14mfwKDd($*#X~5p~`Bkm+<d0$0TX`QP2JtAdC
U_p;K|}v+92X#k5Gy+BM~h5((eVHc@Hr?WfY%|Bc%IVJ?nIotk;M2A5uZWGCubB=X3`U^fo#<mh&w*vPJARMXJli!>SOT_u~DzM#
bfe5$OGWqwGQfwG1VCA`uGm>r?kkkweHYoZ?|@e^Vw9zL+KIxTUQ1gCjJ5DR<m&Mh_c(TX^%7Ekhtn6Dz<~I4~g?&CoASxskUCx#
_^5mFOYiu=w%#K%26)y*3oBHFSBxBgAkuD-Xsj7vB-
&<ft|uW&2)taR`%3=)CP)Nk}$dCo?Hr&;0Ffp8gNc@DhCUqlW><ud1fKbDlU$&HVmnED*WvU{dl<#{WvnzS4-
p`1&NkuEAQNF(odgEdplf~06vnj9o2u<aP)FT-jTo_ZFPRUx0l#MtlY;>dhs0N5~}DB{b*7+ujer_inv1f_z8)Ao9N!~kd0Rk0NC
|!pJ&!xy#FDq=uX44a?ijvj?O>hDX0OJ2ISllr=^|UKO$1xy2L{?gW0hB#;}O9ox<%p-
Nz;3dFg^^^Dt!;Hhfwe=$6DnFU9LP8})fKPOoTAaDZO;^s<b*yd1XY2FI5oJX}A07S@D$^zHDrxy`X0&}UEVqleEQB7Y%}L9z{>w
#6qXO+DP!#)QMenZ`dmd#2zv6h(D+)a}iU0u63<=yR~@gl>C-
XSnuqgB`(2?8UI_Wyb0F@H$@2q9vZLKsch*9~<qv8(E5d)lmL#CNAK6OE;8IVN2TZp@wG+hO%<2t8}Y6zozYB_g)s5-
!6q2olAA6$vu4Dr8y-wyON6Go7u1B(}TVA&P)R*?t$=Dn>-#aOOHJRr?l~j7h-;a>K_y#Pd9sAz7ij>crv9b-
*nTe6We&WkM5+QrQ_W0rtLt9-
Qz|FbBXrrW*$TZAgndSXW$IIs*^{bGN_Vu%1i%i@O(ShgY^Ieo@MMLdGAfMBrfWnqYj*}dH@cV$VL6Y_>9%D4Ls76Rg|Yv=ex%~(
yQ3|8-JTtPcZ;4%5pw<fsPL-rc$X2BmbSRa0%6_S0^!aiA^Nz)jK{@;RR6B-
q!N8zio(*I=hFDPA&Ru$2HQuOCTs{e0cE!Ur+rbA^J23t@C3*Z(<PqFg4ZJHvHnVBc{D2>6aKA2IA~Ppwb4%pU<x?#KVDoWPk5DN
Jl<eQaw>T{^dpE>bTMq_2EIb?QZ>?6Gz<n;c*<}^q?jxs3Hi{^{*x<wj&RaU!me5HFy9Z+`%zR6`o<@qj?_CzBbp@br<)0sfz3D!
My<|&mAecs})I@IbA%Ae0uP`LJ_E#KynV0d2HDqO@kS8r9~s0Sb$H_;EC;<w2|Wg_vluwmuer{9zB4CTRX<PnO9wg<^J;XP1-
fRq!ghse0(i(kgq>!OYj|xfS3Gu$7aVNb!C6A4Ifin=s6<J9WC}Q7W(&@E(wbXME{xGrg%p{P$+xQr9E(YjC<y7xE0W*Q3l(Wjst
y^J2R*G9`KUKOfmA)@W-
J`Z1~zdX!>gQYTyQ%CvpREVLQmgagmO3bu{UsJpp}XfFT~2co;_^tnSdyS9J5BZO8I}7cbz=ed@+Qx<!VM&^7{`iL8+IHxW>Dcv}
1Zd5MfIA<l1PmsLj^GaNzOVY*ACS!N=S2sj*8w0HR?@F^8d<J?GU3A5m4N`oP`N4vpRj?jA@*dRPN5Z@FsE!XB=9>7ni6M-
JkS+g(lHW`R8(R1<O#K*!1ODG$2=+cvHJsvd~+rsWaFk1Tkv4=b15gF>ZoFDz$Y82NtY_7>rm$BssPO0yEm0bFHTC-
@a^6cZo17NJ80Y`S|PA{$inbY+#v%RdhYZ3*#DDOFe#&gv#(WFoJn160BNut6Ohg^{q2=EnMmKkR!1k86l%`$n_T{CcY8UMAJ!+$
UYA8S6~*ziS4X>;ooXX81QR?^$JFq``@hqD_tXc%mA*!)<ocybIAehjwM_Xn9C>cwym9Stn}i!{S0qG*Pl1C@XeuWOpxMbNbl_;D
QZLXpvy+IDitNM-
#44YldSmJt~cN4g<%WIs~2pG}?*oEl_IPBmAz31cv^JA8e`9x4`nbx%m^L3ielz1DAuk>tRhgLkFh0WD?|d_(?=uTG--yaUc8)&g
$94VQTNvFP?07KD*|O1B8*%_glgl?>v`9Gwd(`zAS}h7L>}FTV*@)6`M70Y}6<FM9Q*dlmXHy~kDd8YJ9GG{;hodBTcDl(NKx24y
$k1^Mq(?s$30KKK?b$>pUvkn+SeEsCY7#d8Bcm0Q8fz(&sBxMIn`ohwu~U@mF_MCqW93I+ZTP)h>@6aWAK2mk;8Apr8ITQT?v000
&x000;O002*LWo|)dWo~p#X<{#Ma&Km7Y-MvUaCy~PTW{mI6@J&RVAU>G0u-
%h3M|lUQ#3Pi7Fo<p21%w5O;eec=~x?CG(;+wP4nOPoI~nL#kn*nP(36vFXw*wNcq11wUo;&7ffkc@=L*%vSh~_QS4ueLhrJIuf>
9GN_m|vM9GxUIx8*}yAm7CvV!TAU<V&!&pR#z`{nfb3tPyvTEkve6}STztmUH0aUGFU8=eZblKDb0aV^R_Bu_GI@=D<b50^2yq|H
3l*){wsM9i$Pipd+pdLzmmS2(@mz+QpiT6#I|21!4Y5Fcf+%r18s-(<;^xQp1FE0I)X9-
)*XXS`StWl&#~TxYUi8(xAuT9hjGe$M5b=Pj#1-6<{BsKR=qBbLfSi(7ap#dRibh-
k#(I1a(W{0;>1x`M=>@B5y&gxxGjmX)qbkt8fzZ)B-
KmO^ThL3v(1rtXR~lkHDkzy7LZQNNeM(A0Mu5VNMYU))(<r?vccCh!<M2h+p-Z=cSR5BsOn<lD)os5kog_+UC1I-
7p}Iz8Dx`*t!NOdNfl9)CMCgD2B{2#ljIKPS_}!{d{))8X*fljFmqPg58VJ+CHV2a_-RpQmh(`3te+Rjz%nJCU5=Tq)ud%ny+fl>
WcZ_jmrucYd4f{3VJ1wZks%-
$j3Z|L`XtX#bG~%S_~ph*@eOI5#WRPvml0ViaYH@m$I7h>bNHr4Zaz+(>bFH2rjNy32I6$;G+(t8^Kmu`kH;7a*arZ{XXo^CRZ_V
PpsE5QNd82bwh$oSg;ajQ*_ZQ-!G9U<5-%b@p{U)~?LfLRPxF%DAstQ3?*h1p$*-
BOohYY3YwF5lg5cNUd>MD<{8A&{Mg<piZ>B5(SDq3CZ=z(U&u8P_Ws3N3chBK6su7OjseyHP5r(L@i%JZZ^)|W#o@*o>yWQ-
4e2$zgd65uL!3vc1c1=#*b2zP@ZNpT0fgX2_f%8CQ(V6&4}o11~reOSb&8K1>*tjARoXss2i$EQ=t@<6qx=3B`jj1EM;jIEP0lLd
*Yfm{kKL_V1Y%J>YyKJA+5=ljHCd?sS4M7j28HmBo;F~mwr`T6<9OPu6z3Thw{Pq`s9FAFGfw&g)LdEZ6Fv}%xDW4g8IfVkZppnS
=Uh9+pDRN8BkuN(Nc7THOtw$Qks^}1%pV|cm7Z}Q)m654#=^|s8>l|3kh?))aoYFt03@KT5ooL_yNs=uL|G8aGN5v6h;>!#*i4Zq
)>#0)HAgM4|TGnqh5K}7p17ybEsW=utOV-
TOGx1itRf%gP5LTJVxvvxPsodskHP>=sXyez%{%;2I5kbtp>TgiP$Q;Tw&pR7qK5Fld$ifI<Xm4Ey03G#NJOP$pqF7{Q$JsU-xQl
;0@`%NW!_$H$oKb9!Nb<5Z)t=2gl-u$0HHdt)|bh`ZAaN?d;xV-<sZX^M^K@#FM_w-p7-
d60fZ`A&b3#nX%k<@v1zerMAMkU}1|!L2nA5r7KgTDr~{Re*b;MzK?&ESrNF*!cMs06TYArIi2whjbQ=Rt8HN<dX_0Hs~1|r4h}U
m3%oSv&>t<TKZO&BX!`KMhn+c3uK>e0M-
T)3>5u?r$D9jxnzMt%I#kAf%^7h)l4M1ulO#|gUjpcxQ~!^Em{?}F78vC6vV{d`wAPxqElw75?8WoJsG$Kf=4CJoL}3d44#rcSt^
kE#XK!I5`w#Jj4fxNYlwQG%#r^Ro_z96gi~g?gbdbW?WF;4^($p>kQm4<yfd}`#v7)~VCI_F?Muy+_4-
Z?JSjbUl)3ex(;+dADgW_tpam`x~J;noLrj#32LmhxH2709i(V3%W7X|^c%K&E~vWsi<WwVVEO=Sh>UZf&G2_oV=sM0urQ1zi1wW
2#N?k&PYcK;xPX+1bn^cY!eN$3%1Z3Vo>V)3QW!_!XKqiMIE(;}3xk!5KaQF|uVLs#0p#(NZ-
#)r`M7UZ_AzH<6z$!{>mZ+NDgq>C5x1a;`9TQ^3XzB;9Ucw*-Y$NDUqyo^b=z;A9j+S-
EB6Dk*QYWNOMCO{?}E3Sr`%`~rB(S$0VO8HGUq&ndQGj!@01e5IsFzYmcPFT9|`BAZY#D^xY#RZOda}cBMDnRP}jn=p=P;tqO((c
gbO2>Hy)tTpsfN&b&(%}@etRi-LS7?4a29WCKIex8*4KEd+V_tq&f?H95^IZU)7p@pjn)3zqVSBXH@+Btxo2(s+ahGX#_bBrLdAC
TZZk6ii>PW%DK5UQCSgpF$V{q<T1q1%B$cBU)`S{??Sypr^4Grc3TKyjJ-j)<*9SR9Q1{Xx}vdZ%{*Xb&tWzXeZD|k-
3&>+T*Zkw_&zu9fCEDf-0y=r@HxCQ0eofhXcZtBU^P<Nr-*xi}42-
u9?v2_@_sY&Ow0<tE+JZ@qyq=Q|PXSB@s`z~@2Vh44Ymp<~SUmu3e1v)?})T(VSeXs^CJU9^{)$m3la|=qB)Ob)ecR5+HvleR!aD
d=gulXBxbWCsY*H|Z^t%IgT-LC^_Xw5VFA=t1>G*biBI>s9>NxexT(h5O$?yU@Yrbq@Co+&sASZQM`d3fG>=Axrm-
IpVxPC$A@L5pj5hjph;r7<RyDwsD&xXBSmQ-YFqS2qUHc9=bcrzso>Qa6H|fa?Lw&UN5eA#A0$-K-
~iGfAH;ObtJ;<NIPnakF5cFX`HihK@FFBn+(RLUHG?PGz@eG6%RRek~r$ET_M_Kuv)bPSxlkH)pmrf;&fuWKpd*svnL3$O?tuNVr
O~Z10eRhr{TRa`R@e5N$I83kN0y6C}p*qp2~MGVc|uQz$a&s{4)0GW>~=UhHNi`d=OvQkdu#w~)jyEn8c|7oWP>I@veuxMpE}_dE
#bN3kg><w(>f3vedFk474W=qMULD=X(Hg6=SfqJcLe_T*;)^i}t}K<zQ1>59Z0A0<?i+BI?aJAk}uule8HNl#RgEtS(cZ)<58x(h
mUA@M`Ts@~VX{b{h!;@M}@!JVj;N{pW@`m)fX?MK*FpjU=bdv(=@(n91yk7xDPcsZbbZIqbLj5!>Kfa98Hcm+oRmC~19yn%ypc`X
)k3nmAFmCA*{&qq)kN<qKSle3xc&t?(+UuOyc_oa`Ym|A1O1oHLqyH!WR|GWBu--oP%L#nwbf+4XGufN|tNs>&{S61YXWcDC1<U6
clwv3IRwtMBy?U?vH3&dOAj{*6i=%f1y9<`X>v7LJ~4&N}T(o%3Yscd~v^(6|HsHYR{BhhLTjqd%{{0eeI+vfUTWYnB55){x)DeA
-Of0|T}9Ug5!yzcxvNQXw@@x*;i(ppQ6w0|eRo;ql&aD>Vmfd~rJ-vLld0|XQR000O8001EXWd=_^Pyhe`WdHyGA^-
pYPjF>!L1$%dbWCYtFK}{ic4=f~a&s?VUukY>bYEXCaCu8B%Fk7Zk54NtDJ@Ekk5|adEyyn_QAo_o%P&bR$;{6y=Hf~NsnN?XNX<
*kgemX`@*F(_it@`cQ&Nk#xZ>jzb8>+CZ55)GQ00_jxd2d00|XQR000O8001EX*7=k42@(JRPeT9zAOHXWPjF>!L1$%dbWCYtFK}
{ic4=f~a&s?laAj^`X)bVi%^cfu+cx%HUx8&_s8&(jHr?r{qs};q(q@|`8O!Z%N28%(39?aBB$tF@yI#-
i*X)Pwm+UzQ00HnKD`{rBe6T1GI5_tkC`VEBwh-CztH-
N+TW}@MQ^ATde=pafoUqj;S5NRsDwNE#iha(u`C6nEOJ${Gb}^2kXfW86`IaTgW~X+gND?NuMP4e#vn*Gf77hk>th&usGPhrUtMW
`QSGNVgvrCV&+Yvjy=2CIMXvCiLG}U*fw}tqHmwM5zOjCJ2E_hi9yA;N%B9+Q*Df3IE3WMfcC`7!n)8hey>-
i7Ir^&nH(;r6k^~LPj&)@6YpN{{LyqKLHzj~d(q?5TD{pszC+3R`o`qlh&_QDOnJ9+!ds~5AAWOj1$_9R%O7wBz<8lCa@l9!pNYJ
83_M5bnCnU^DWGCQ8Xee>$g_sPpwv)3=?gF$jKJ3aXo5PE(5>zqwl{KbfUIW)t^&tA`xA5Kr-CG*qc)1T)voB_N1F0x9f`0nY^Hz
W4-(GmXn690UKf1cjsdQt6C1=9_C<H!s}!@*#%N;x11BdWYbDZDcZLTJVg<Kcwp1f4i$N+3PFysg!VZMaN9L6`!qVq1R8s@-
ZO#G2(9<17=`tQ7y;iArg$8j!BAwb-zv#H|wxDOrI!Xu;v#q*jl`V(F>P!qBi>j?COl18OWd&+~N2{>9$pnE)2x2grv#{*D;{nyg
J;0x~J!Ei)DfLO;g~f!AN~g8g<SkcT)CvhlEfE^bz$P<?z2;mD0cpUH}WWodkQwx%!j(|8!JBrLeBL@=rmGS)b*QXz_%h|}nGp*<
LoC}7hhm6?c@xKR_9pZ_LSinvv&vQ~hXDOXBl?CcDuot-
h2Gej3xvKU!e$TWRi$=^Z#0_g>9*lu|#MKvV(duT)~8vmBdEQTFu+u@i@JRVxC2tu+J3REmU&(|Pgav>$Zo*-
Tz)+lNrIlECMUnx*X=kyFRxC<i-<$y(1fDaQ40gnf?`fp&E_#Mz?ieCwWu?0Kk7ecQ)J0nPAGYBkrV#n~Fpq!o6Prn68-
l|LVf#6>O1~9#1=X`aAtV8HPi$ewR8?h=UFj<~GCWJKZ1purV2TMc6Nb^cDApt@;wuI9sk%)X57zLA+%qqpRl^_<5*jj>Qoi+h<m
`_Z&0DltEZqdjaG1R~qaN8+*2pg8QKzsP0j9Ur}Yr-9dEHB-
t7JTPmrAG~w_VSD{m83qsxWF?#n`X9n1XG4&grs$Y1^^ti>_uUa%`_)DlL8SBec9m07<Q0F9M~m}FD8A_W?8#z9owy2sr7zd2!2(
OQt27&T7tHKRc^sE$IYleGC^P4B>^E%kjPA`ByrNJM7kN(-!SM-Z1f#JPbGwjIfxHH8fWX~uJUXnFO1Q$N9?D3y-
US&Gg=D12G8*x!as%$z%K(U160dhrsURnHe?mVcF(_$$77Pw((RSzW}|u}N7qS_C#e9*MtDF>Tj7C}2>l6uodg^hCrB{Nq^u)+qU
nTZ`lj*Jpsy7V?;6hmb9e@S8{-Z9VNPSj39ZU_QC;RL#+5`smyQ@c`4OT5d2Nxc3-
G_nXaeawI82qV@|5Bts?vH_QnJVL4LZ$TR=aUebHm+2LwC&6{vq~xHkOc4RN(PPA+tt~H=}NL)O!p)-
366`)Dr+;Qn8V#a15y<1YYJTio{2T983!a`aQl=c@(%l3*s+R^RzQVFteQXpxd6-*(`-
VAB9D9&MT3?^JqC7j&XX%JyS4X?}EJ|UdV9{BH(fi1|CgVq`yU@_PjMnzY^lg&a~f~a}h$B?-
axr05tIjys7uZGei@Zly5eXFAc~bg;t&<FUaQ*tw!A@+R1`wP%9SjWrX&-
?3Yqox}L+|Y%tH>FHk)R<q7z4od;V0soY9j5B3nZVQl$L;(TYK@+-
)`bqqRkFbtKG21Nk%?%qw>Y~)Jv)R6<vYf`7R?8qF6Q{yzh2CIVfNbyot*AVqX6N{t#3#2OlivB*uzZZpi{I$LLt4FB2v!YKhLAh
!pQmY1`VmOTY4w;FFd}F{M7^2jsGJIUNcW+LJ`<UWk(w1W*{V*a~L|D0?HbSWqp+q)m&Q-
(qf;pYmegG;x`?s_Zk<hnc)^d;p9@xyXlr{;S1zr)9<${b~Ru~Z15z=T)$O>3ztPv1PQvxXW!8f<K){b_y^2a#gd7qDEyk<sZHk}
v{_r93P33S70GZB4)aRf~jadOi<>~<dkNJNgdZ~A(Jfah0>QWQ`J7-
w2=b?JPm+QBB;^*ASlnbI=I0e<1BTyv!h9Fx8vTg{#^1fUVSgal2L)sS+5voqZ2>?{cX5KxjUacgqw(3s3KFr*;YHJnC|VP-
S}Cl<9{za$Rw0xD0EEGNieE#f6<P)Uag+`)i_y3R|8g}UaNf-VDGN^Wtt8XmBxlV&e?k4sH;^aR4h=Om@3WQoal(eX}Q=B50dA|>
eMCVD17yd}Fc47!i*J?SHbiKr<+>4L|CphKBlN0m%^;ph(Z;Mq>5Yf^$;CCbMezM@i<3Qm+d&lt9z%pUB!DSLW!6sUl%$IybC#X4
c&L<IS18P-
L5ZXm=|WHC(~vhP|=x=@}L9)0Sv$)CKm0zmFZ|NZxWf`CPfx{JfMRv^bC%jc>77#YH+8e7kCRpOJtg;Kj#A@J1R4#a2l;Mge)w(9
9QHGQ=aX5H^<cNl{e<iec(bR-f+pB-kgZe$ozjEaCdp;h`BqOrF?oyE;+!e-P&1AFLI-bVM~W;Lq&UZ+qzLa6YYmkmt&nw}j(QW}
`=Yyt^%Fs1{wI4qc<1kS_?=`%gy@bNo-
3)#t96EJMG4AFPCXb%hW`Rgv~TgX48Fm1se;54bda<dv*hZ!_{seo(r7T8vR2V9f0^5PlZ5+7RmbWpXsq8*+E&TS3_F4U~w&rVVI
-o2fl+E%n}zSZqPFZN-
}E%0!DEUXRL#$d$OX@*f2m=(&yXk@H%#nWlC#DILwDA_U$X>?%G@Ori^hC=RqcM)%*JI%d&b_a;wM_!a_wXL-zuzv8O<+vpjduhN
U%>X>pnHquA?3kL*k)?cUK1VHJ*pn4?1;0`^)6TL!TsQ=jsXN-
%W8=i8^mwelwI)4cC)i{HAiDD_!J|%UsaMo@;#mdNmF5bso30(8TpM;o`hp5XV7EKaC^X7*q5HCVM(najBQ03i^9A3n`|yN6_QGN
)_}5|u6<-|f)aLOwSiOOorNB7P|MyDQUUdopdmtKP6j>Dq!Ps8rumaM-
o#;59@Im_K<}Ho8yl&GUnL)P=2^KwlM~bHPA`A`aPjmyGa0o)VpPKZ;^V231X*-
e>;{&L{+i+gkKkaLZn*KE;VR(YN2;G&}q*QsHJ~#<10*Zdc{e~s=I=wS6>R$G@FLf0V?l9{1qG4U|7N8-
a%vCGj8m3ez>PlkJQI=rv4frt}JBj=q?da^x5`kw#m%<vEtgHtXWR)EKyx?11(!CeuEm@T707<bDxT=7yVF|cxI^UwdWhvi_>RWw
^LMXxvdsqW&Dkam@v7QPYB1&NQ6OUQw3=I9iCG4N#Nf6+UEf?KIulQE5YkoWSIplEb2~N#|JE9&=H0dZ8^poYV(R#Dm1Z(WA*Kun
iFy0kd$r;ccJvTGYZ5PBCt&#x(^#XcEWi#FNPfAvoxm@YSitdI6CTf+zKjQ4!QtJZ&IxTl%-
y}<*sq1C7N_T50zvv`sLd(N8g@EcB6fZFu`AZIo?I4)ptR3f?vrt<?wXwzv0!EsH9tF_bem2~?MH+2R;lT1rpNNL&1?RW@r|15a^
6mK=T!~RUFzrNhFRo)b;x-
)BGf_ajw0H=C(s4|54n!tI#O53kW@QlP+?yI!%3TdhL%+$u@bwU{s}dtZesR&7(8xM*KE=sT;5XmN)fI~yUXfucNXI6aRcN+@i*g
w0GgjZJJYw^FE4&Qly5xn<Jg8vf?8~Dgcm9YM*jLDDuQWgs&8cjt=iqK5ZL?LR>xqo`(V9gd{DWcYdAq^-
<hHj1+ub10m_?1e=8zuEIbSE372QU|-
U`#gYvo9qW<Un_U(_sEE{>MLJR3%)W<`V8RuXiq0LAm25+>96QQVrlSJ_(Jn0tH;r?V>kFtYtj$kT#GSy(G$$D#a(Zs=+u!xg6hJ
9BU!7QLS0>Ha~0tUbm0?6VrlXd^ROU7F*9XcF)}d^WrvH8fsh6=JaSi0?q5U7Py8vEeCtLjC9iQngRvW3Yg=8B^#-;`w~0-
&fe=rk}UE++|njGazT;R-X^AYioz>HSnM|$<|fJ8JS<edampxHV|!wN7a%kkEPD9(mcDsV!V>60FgoYq^^a?4C)gP5~sN~i^Qsp-
p<+P`n@xJA<19|`6jqBs<RKS%ENXYmFRCwhPb*y60uh^H5-
^wEZFQ&N2EHmcqf@s;m%^ssG(oM7kJ)h>IKv*AYtJg6$V***htOaMoAH#JJ#nQz8cq%Y4S#j6tsM?q~0%mLvA)-
SX@lLTspYsg`DoHCPX-
}<7Pcc2Kzv(=R;c?Mc&od_`mFDfW~;8jLvelmgJ{sA9QljzdodmfY*Vo1Pi(;{*b`Vy4~YXP`r2XGQ!mL36zwXGMQJM=MWepXdPd
k=b6HZ7@zf9Zr!*)VyAx7P+nx<fY!#tO%){d69)W-JsLUQpD4yU%l-
6X`~+!>e}&nzi%8vheiww5mLn{+@s7l6hI_adrVVDU_XeOD>1RWuZZq?{H#3<}NNQVwwKqd24058wvRZNXqC+#M^`bqB)H;*(FQ`
JUWWml;4sjS(O(J$BMDdv8+j^+mTfm?q?&SCeDueVxhl_R#*07k~Sw)n*cUU6Q%|2tp3yGCkN3Bc`F-@RT^Gqzho-Fs0gl}5w`BN
4xUc7xXTXwvoV6Stq#H)|9wb0CH&p&Kvd)d&={JrG+0GNG1+l8NfDcwD>_0yhxKBWBfua<M^or%{+)rq|j4{;Q&3g|(O`?b@;tXg
)n-|#gkv}#@>`itd0U9ihxVna2|6DW5NSCD=L>+-m2*3b58W_)|9Iz}m{H`EDG_Yp%tG^PRE-
5+WrxaJQUNu4B*AhPib?G(vRn@roj-
P*qaCip02#D<6=c>Pup>L9Mxk*a?OLeye6=0zd0H7)Gk<UEDyrV3E<Uf8N%zCXY~G$dVOJm?>)F{EpV*<LybB(YuJ0j~|d9b0$xz
5J^um(mSdkNOYE9?b7IZ0ZpHE}(f)ac3o>yS;r=A8rlX3z>sjM-
4qkgl^Jfy=eVMKVEHPL4Xh13SN7C2EoQ|7<Lc<qQ;Cy_QZh>Y;eU0n-C9R^9a1W-
f?1ni6${wN4CRv<i<$nFV`4q;N}5nI)Sh>njQwH^WObSE!F$A8!vqSiNvHEYK}|m$aJx`{6^2fphhn~PLKMzhgbhoQ0o%w0)jWLg
fbBK<7xPRhe%BzhC>|3chv1YFE4iFY-pg{AMZ!2MfrX)6BP@bxHK>2;c7jwcauoqFU1mT;Ak?q@}S+qrAwpIt?^z^n_Wil{{*&R2
lvJ@gS?%qSCRl+hGvkY(LI*#(W9pt{#n>|_|SM1;^Y)zcu0^kh`3ct_W6`KRJ;eR_WPgu4uUD>9zF;z^OUTlK1Of;=EABC8jk*HB
*lp4`EavU9(?aQDgMYr1+~mhZ_Cb*y&%AJ@N00c*97fQ+a~NfW?6Kk7)y%6bnk=FJ<o0+UXY{4V+-
Z>oAAU>@?*XiL3Tw5D7hnNcOSL;f3(uRM_(Im&%FBiqz4C@WxQx$k=+1ky6<Q^j0b-ndDn;eefRKZpY^-
`yM}L@^ti&kUaQ095|sWBg)y(k6As%%v?o$Rq$8FNcd%uZmrAU47_EPS7OZqGW>3e)9UkdlQo0|T)ou0Q00&=0q#qR1ukCP-
|K6c~u|>BJ<+=)AvVQQaz2|rxwuG4M{fh$s<qsr0C^7L4rZ1Kc9_M-Wr=%kx!_t6>ZB@6yxeo1(pA-
i|Gg&O5+129hPEd)ZVfqj(b{f)puK*~~?~w=p17bP&A5cpJ1QY-O00;m803iT!6?oEp0ssJ21^@sZ0000_aAj^mXJu}5Ole{-
a%FIAd0%61ZggdMbS`jteN;`4n=lZ)=U0q;DM*AL5Ghrqs@q<=hgEyFoG=hKU{l*{gtq(NJN|$Gsmdi`=FQieH!#Lt(CYRTL4d)&
m00bah9B5sV?+lXS}PhXK&o>)R8lq23~1f{_kd=kkQxoDGuo0dw%gT4cfff)xWORjAiG{02SO?Bgp*p?gmF~BU9_4I_=?Ke0^Ham
{R~dF1l<WcsxwqrgGE)L;jK7fo29M}5ng_euQ}{Lf_3Jw1A3^RCv7@G)$ilPEI@U&LTIJJ(6`4Y*Kr!ToUjJOO-MJ}8+1JSvOGj8
(ILe#VC63@RTi2Luu9s#6(jeEEXL#|nWW3|7%OX#Rx0ZRk(eL_WO1&a*1yF6pD#orws}ruR;k%?Ab`&uC-#p)VqQVb-
n{)CvQKXt?0e39)zCDy776=^iIk*d0ZKFwwb_~+E-UX~gSskxQ!HPt%tU2zud9)#$Sh<I>prBdmtVc2(h|!r-Ufdr-
!tB}o@d%!5!q9Ih5V!)b#kEByE}+sC6DBq)v*@-2scTB930e$LFev*sQ^%c4;IMTlm8^nSD+h_Zq|-
7vT1^NXzRiePoet)Selv@q4vD<DL~pqPYcSuaW{dtIi=;{`Y7p>pbh5t@C%A4;#8oF+&euZ{OYw^iY~?!YqDN^+_&Iaq~CTp*?J5
`W2U(#_vR##sh?z;BWv<S`lX61FXwN{BpJJIfF{URhG4wU6Vh$Q$sYpz6$NBT4IUqR?`*T|^D%51j$-}a6>>wFe@+I)b+-D$`#-
H~M5O4LzC;t5{u8r4u6!0vBGra%`>dh$)xkV?<6!sGrqR|H_D`8E-a~@jUr<W}1QY-
O00;m803iVN3x3>#2LJ#86951f0000_aAj^mXJu}5Ole{-
a%FaDWp^%cd7W2XkJ~mDeb=vG`6PEW?j$LS!ibAq6baC6(G=4*d2kJdBhfZ9GO3c(c)Y><_nu2qvgC2vZT(`Ayu2Uho_k4h&Tr(s
k_RSOC3LN7;UyE=9i(MSW7f%5SemTNzHOveMze$RJJWgQjcMGRbDm`zYxb-xH=XaSEK8>Lt+5`OwDE#AxhzX_ADq!q9>zq~2<N2h
Hw;rz!XI0uxBcRO^fAlcy}9}R^$%~}l{dfs@aku_WU&9**yP^>I~aRcFjY(K)#k|jPO@4y>RwuL+rSW_WIJ<!^9*xIWIxY-
b&|r}k)eC#6ogsZ2+cN7PD(@Az=Je3%z4?mIeTrI2FgU`J4_NF%u3fa9&7J*k`ScHY$H_T3f94h@{UPsp%pGv##&kV;HI$KZV$H|
qi}XYZ)KcsTWdtMo3ppk;R<ld-#dy>G+8B@s%s+1A-cHLu>;v}jSI2N*^LY!hM<+Kdq2Y#p^vQ7m@&;gmXw$Kl-
Tm-)!Xl0P0;>!C#$>5gsEjKH9_ATnb-=YT@0=25T^F93AddOHo-ecR&t(E`bgan2LaHSt-
=%o8`QpF!Ly+2P97OJ>DkeA*2!kWZY6RABjgv+C0Oj8n`hDAb0QRk4<>C`>78M&YY8S7?IIPMp83Efa*Lc#dqZBqc%TReM0Kalp^
^1g)^qkP@&Tn$e?+~C(QQS`)P@-
iGPq!|QMBV12!bJ&?WJ>KORJe+|NZ&Rj{pu#ArUJ@gfwssRoHeOvD9FK*>*A#;FK5_Dhm5X%w&6U1ZId(wJo9o*k-
T1Cl}u6<~Wctu+$OGq%!-^IV!0+`;lrO0>m_WN30ImYNbUc_N3@17?U=o3}v+KC?N7Kaexd5@2SA{!q2lCiRPi1d_Xn93xX%aZf-
xon>nKj{m5%sp*oG`3ofckww^x{n4wS-4S}iYbX_2_Y_h>3%}(-
yM@h`|x$R?ySCoOPji`u8N$xQ;0nrOl4gm@(PXo(4$&mFq`)<QFoehi{*aTOQ%2=ocA`byhT+&k3uIxAPBI95O<|%sAd1c8ts>je
Rh{?QQ7yM7L`yJ>}D_1p!x~kv715)@Ht2z7k&|q^k*#Akr{Ka;1mW3%6&w@q9@N?+fom=4FhH*4-
8bfOsgq{G+wcJqm?3%i?K~26lwG1LfpYt@Tt=RP6K)Wu(L9$@C_?xk-Z^B3PB0)x~*b<g%DO*mA&BHSNhBeW7!-
r|2+DV9hCsUJY>NQg5$;BD_X31VWzrG|A{0;(NT|W^(3(dXQ(y1Bb0%g)f&R@1xQsQ3v?G?zr<FnbIAb!mfhNXO{q-
}lf<wFlrqfnm<Xz~Fb%tds-d-97UXYA!N$qkAVc(femb^^^ZNwF`!V9&ENsnvo+*6d%5|E5>Tk-kr?f72W*LGFs=7VG44%y*f(md
lgcQOd*2DDBZ5<-D=S1srmIRjbOcLbN#M*Xt-
k*(z^^{WBR<3HekWaQv7<K&g1j&>{=aT~ZSPqickUt@W@o&E+#IRoO;a=L?e6)R{?YIL)Ze0xiWuiIW)pbIJBf=U;wZUSD4qXYR7
k*$X%p(l|M4BPoVPvSh0vtsf`U<Af1kFgRh4E3U;}@`TJF5^MP+l*Z>`!vzGA0}X*w9=6T5(&r@Oh{zytL1i#I(-
C|6pD2ij(4gY^^NEhf;fu;AY@-6|c`&Sk`ICUrf;|a-<Y;-CZUJP$o7&L-
UT6@rOwjYkNt5V3qU}LvSY5BKo_z&|(|2o?vC|ZA3yL60>ddP+Si?}Tpr3?KQZf2oU`8zi2o&sV#6OKXbbC0H>SJ~FW%45he$p1~
&SKnjY=xr%_dVoS_hGJ6HPZb7F`UT56S3iJ`Z}e74_An?KWbw67US(i{LoO#bh99aCB}{frLef)*s{N)Kq?>_MIQT3M&&wcUF7eI
kMB(-
9b{|7fd5nFqxP2JO);;#ee3eLvp^~xJw=48lv=(PjgzsY4m*Y7rg}@;(a=Z58jg*aaC17yXD81tEY4fg=GUi&{*U}hz5J3>PdfUl
Pih=Jr6qSq+_3h1O3875c`PpM>N#}UlfIJlS;LRi$Wz}3LneK7e9nj7JHA~|9a3YAThD5v$76KHkL3d6@HA)~KVfd{RA{5Layt-H
AO*2Tat?sEID1bKmK)W0#5~axT8X2#i$He6=~{#!;yL{!8!@h&cUs)zIY6%qo`Ro^gQdSY^r$u;LQHdb&NzBr<~e`={ynh<hb`R1
03Wkipk<K7^D0Wx8Xq|`F@gsLFbF!H%~sFWtHsre^~5&%+&B;_-=43H5w(k#ig*Y;&^4RA6-
_5!(UaisBY;THP>m*wz?pvlX@7%;&rws%`f#xx%$@}4h8Q0VpEMWOWj(c(4*jX6)D}M#UR;i}={XhW`YinYm<K<miY`W)UOJyN64
z@^8<XD8mg(Xu(UaI1izqPbFI8tqP*=X}#M#>>ka&a<HYR{*0i(Z!MrnEyHJ!sNe(<XpZ(S{Lo~~!v|BLG%P)h>@6aWAK2mk;8Ap
k-93qr#b003Mr000XB002{EbaZKMXLBxadA(ZAZsSUJ-s>p}x{I*^S+-
^Qr+wWHWLw>>xwh3K%lFO=f@n%&N#Zp{a#*C@%Ebi|AlW6E1Q{e*1eh!WWRYD~S>$Q*0+~n1_nj(|a<{v)3DRg-WU=bhsZ-zit!g
%#7eyEaYL>+FaG~Z&riQ7BdkYiir%FeWT13fIN9<s89p_d>;iFMYlbLq2*=#iCS+Y`-$-
Kym%uFUKT%}2tD;>v4uJaJX8jY`%n`Nc52a~nc$UJ3Xo|{-
r*XnMTg=ubg9SbBfW#>tnCG#*c?R1UtTY;Gt3$?2<6B%vIc3XX8OsdQWJ<FrDN@AmIF<XK=JcY5!m!VZMzH!yRxPPl&t2a8bhRj?
hac(~3YPQsQ<MLf^JQ-Z!d($no$u3uBu8SyFk2)%h6}jX~qY7)XQdV0xNl--QQr@;P%bVW)^>}j8yX#NxN7p2{%=6Tq?(XU|Y$p(
_4%@S2wfnf=th(O}ulmw=k>)$yWM>t|Vf}U7zj@yu^~U$3KKksnkLxdkoBr^AjMk&Qs`2joJB*mT9}REb^V3#C;a~Inq)<9D_0G1
GRx_RIX=IePHk6&k0(GvQlI+1kfHn+_8bjENOt0F16gM5Ikx3zKk*`saju(Yq7?sQ`>HN&9m9ZAB^`Hwwnax6LP8D`9P)}jLlo6S
+kTTc_0u`8ChY@xX6Fe<}jWAc(!`PU>1U0d%q}uc+VOU$N;lTu7s~}MToe(SH%={WVmzzM%jV3m23)9UpGRds+#1ii2Y6X$#Y+cV
Wn0xMo1i8?wDX^Io6b*#;q}NVdfKa>uK%OneJ_sH?F}tKb2qkC(MVnIwkl6xlHjEeTW~0W>J>WAQ4zKU9f8(q$)rZUB?YK9%?T;q
?+up@>|EhxYr#*V_2gFp6C1GGwJu|lXLa*E24Pn)M=^NM>J^x0gCZqf7{@n%x&p5mrkNUkE->TGC3QK<y(dgJdL35s#P)NV8Q-
hT&pwVO+yHpVYiM!$L;P$Pk23gQWo-
`ZJ+bNx`W)Nm(mN#3z4}Jp}h30nS7x#n9ZzgyB@t6a?>3{F~XD}T}jCm)kBrxo6bF{7aG;>B_0xgAF1Z)DHCwY=Y78L90p<QnV*P
erN-ef+PA5rp>5o^pt*_tIqZn9^D`fuJ0N8`I%PXlLknl1Ml14QLB&B6+{$-hR)Q}x9JVX-
RTmf>PqK7ZJJS?LdWtYOxB+rQnkBCq!Lz}mNi{&yRV-NR?d=>HPt?f&X*pWpV6CVLq3m4X>G;vdAOK810BO{axO9!w0SBM4%sF+S
#rpaGVBmFCKZe_~2gBAr1DmIy9pYY!7d;R;A8;)fXHw?ARzyTR?%@H<*X+UxgO@(7ESDH8{262ebW+aoxjM-
o?4_>4)BMQTfo;DBnM;w!d#+qr=Ez41GuZI@nQm!Bge?yK1l8+}*zAb0=@&U;NJZR4i*O91!%_4gCd8gWYx4j>(<K<-
Vbf)8*@I#u27gW4K}v*or7^yIGxFy7RuLx{DS@@;=|H~2&9!TzE2zUo6mud8`F?2Klh^4q}`jl*a(995qkvi3oe`UnuvV!{4-
i=F8w?uHj#meI{|quiePz47)O;K72&)CZYS?7?76_cR#Za<cusy;t=oK<NGbxZ>o5XnAH!YMgcU8q#vn8%@Szy2FDb$FVg4R$x6w
k_a1_scDht*cgIkt!7a;d!WkJBt#yAYcZjRr1ESutvP&x2~GjZC))Qkj3NdLnT7REBFX})XBEt6+IWX;8IHb(vHbQ6ydm0vUs<aQ
J$u-_r3gR6q~F*tQ*!|O--&rs^aV;jh{7Jm#TVuF5v&|;j$VQd<*2iTMKA`NmKHf40%IkLql2rk;~csLZpOo_q3jCaa^p}-
x?yfs;!x==^91fYf*4(I_S^*dCwx?6NQKC}^UI!^{K+7E$e>_59=nvo0{+=D1i<eSyX%~h-t_WW5z{+Ru5U;EySvH#`>Wo#KN-
N}jK1wr$Q{n4SEf~scP<2RhIewrSC)m3bZ=V^3{uab8mCn-rC_jgXA10g!}-h?CfaWw%BqU#4nq_j2QK2Eh-
|I29x4)1X+_iQ*Ha>`H)8DDENxZ^8Q<*j(R4P{tl&zNStUP&jmvxB{$|p@8UCEH#E;I6Agqobny2b#XZd1BI=b#VVeq<ncyQP`IX
XN!Iq1AP=o}q)x`)m4-~aBf|NU&Y?0x<-
?~jr%QQ12@?Cf{Cos<28qm!c}Q2DQa`imEcAX>LyWaeP6d;IF;`1quIaCCS~X8!VTUZ69JbP>SUb8*<V&y#$0(Cv0Rdq;bn?#Zje
qkZA*um1Z#e)9#Q(3c5-^+lqcy_3$#;r{U}5I#5}pa1&LFObZ`mH8~4&fy9EpPY2|I-
R5a&i?TMnETC3vWJ6?qeKUvCDq09z{}y@{>iKE(eYk)k1YNDf4)FV(DQjZ$NT$xCkKb!L;UN)3z5#>{n-n2$j@Z|^Flf~>K?v2#-
F3(lVfbFAnRX#`#DOT&r|AR_d1=uR|hAr4vss=-HwR+-
(HdvG&cXD!1oXKj*kxZyC?eqdq;TshrfM+l3wWW^9TSTg6g1qd~*1zi$#i<e*5Ro3H{Wdk}_<7or;WYj0TtQChx{KJ}Q@Jz1iq_D
-<h!lFYTTJTmyknMB)Gx8@N&5#_2IB<4g#yK#><Nx|Sf@R;j`J#Fl$_d3%ckuL42I!n*n?e^JjdX5k8kjp@2*u30#?f6xAK*N!5I
AYI1%-kIPrspkn7V=NQKbC)HFi-qtg+LmMsryO!12I@cb&<(P=o(te`LtTXn!m2HY|Pa>XZUiqtJ&|uxw}&t?|k3+wVs+t<mwy5T
+>}i;ee5VPwddB)6{5YEhZC5`A!lcaae>f9H}X`xSnArOP<cZG~vdx^mXybG)iU<5<~+i^c-
|=3C%n5cJH^_>V1S%j`<VwNO%G4Sc^_rlJ&IOB1LDBU<04C>_c=*hVMt$n{rY4IyJAG2#}i!e`=W`)n*_pWsBxHW9QAav=!l^StS
Vr(j@82BwfpdFHA7Qw+X*BrN`^0JfCyObGlVWh8hJEbSEb|Hza)`^u7j~H$<)UY-ZBjicenCH|Kd4;-
hJ+@zTTEZ(3Q{VOb>2kXmKymI|25XD!x{9$F$qTY#jsGM+2V>Y9k(6*m>K4OSj5@9x}Gq~Mvzkdc^-
HHtdqQa)A6m)Jb8E3m^O_o@x#{-Q{7L*NQ5e$6-
0q#0tJ^Im~r+1akVob7IOQCmRF#u#Njq*w)KJl_V{ODGxDH^Vq892nBpzHXLvoSk$H(s9#it*9il9KA*95O!d25uKk!q3eO)vt2Y
0sAtK?AJBktZxS$)Vc=XI+;{&BiH8!!(0F9K?EW1KKUJko+Xq*B(^ATlEs=y=cEV@sE$%a+uu-zX215!ul3{>KtuL-XDB;qX8)t$
YA#StT>*lVW+9U#Gc99(}ck^Ud92}POtn)eXHxxX%x!GuI#w#}3s&8jH<yMFyi9sb6hyZT&m}?LlCBT>_8RP->5mkn%37ov-
+c~BjNL>!SL6gC@7{?_{uslqYU@Z@sYnQ))@Oo*O;^g|lR3?Fph)Qg2Sme?U>&h5Ap$n!T%r<FVxiT9g|1&Yqgh=ZdSX%;=5*KAT
aYiOcp_jw3A>>9HFoU#Lux$`UpPtScjgMWVnD*cQ?jQej!zHS%aIV%#QI`E!ClE%<VXg8Di_J8f)PXTVC^rX#DOJSb2S=VbTWOf2
r>n8o0N=^MI9nCa7B>|AmggV-xFcQUrEyi)9?zEfDiVQkKPZG>{pwe2YpbD4m;h(kYO!kEfp$YG=`Oi;&b=kh2bLo!izaprJgv&w
i4;hEXi4P3IC^zxGe{7dV|<|%P-?ryonjNAc+iV!#-gBF71)KTfuIUEwl4DdaDuhtrG9kzvonN_Lkxo@6-
6XgXCMwX*8n;!1(}xAhn&a7YRZ&)-
jLieOA4lG7!2irTV1;rMZlMfm28EJvNA`^0}7@+E4W37t8s}p>`G7BP_(Md;oxOLs6E3MK;5dnodcJ!vJu>48!<7hycD`y;uFKTp
p9_(oS`;D(kZs`QO6XL-mofQD+JG?s|ocS*5c7r9^7OCZ~GutD~!3>vQ-
)*XQ5?&jBJq%28R1f6|Bq#m0;j7E#ZeRnpSRtD`~yl+%B~e%!Ttcm|&&b3N0OB%3v)D0@+>Ye70nk%aF`*K_H5R)B^c*j7=Ec_MH
^AEJGh4rWPY?9=M+I3`QbIOlC=ie%CMxfwH+RO=3A{sA8(5h+x^4#EkY`T;du_v?4}85K&E5F+XEYErNFSbXUq{m`lUntWvisUf8
fyo&&SlO=jRGu`nwx0eJXYg5l6<rK|K4EufUc717Z+yT#S36q}GPwH1#onrq=7R@ynIlJ5oJLQUmPwACd!S(+%7w9rQ+^PH|uxRi
YZ3<GG_Op}>pE(<JI#Xv)1(dG|SU9dO<2Tg42y(^T$v1BVNy1^%OmtuvUP7%X~av+B`#38O7=Hv%6%ULW<6Czs2Yacp7AOX1sPu`
AZW|k~sImQu@;+;RTg%H|B|IKjJCk2Xmp-cq+x26VC7X32QiA6j;Te2n$SJ2{o<rxUTbmx&)Y_8-
~l>l_Jfsg~CFHTx4Ly+1oqX$CX<~nm{Sq_7-
6lnZno#LiR>)9$~PyJFXW^wZQcow>DOpv*1AtFu+)a$J$G!LoPL^PIF`5;;6so<*?ga9yw=?!N}x?ARpBL1h4@g@vO6;sF&=d-
gU>^d@n*hQ*{m<^L25x0!mWDz@!J$Gv%4JmtSIfVnLgTx0fgt?d!ym-|6W5M#2O(ye;11d#_Ly2U1t~&sGP-QL@8CLBau+$^TuRH
!@?T$kKRLGcF+l?jAVwR$I$G){98ma$*#H1|oAt^}%?dAg|*2`YpMsZDy!#Bv6+9j&*ZP>gF9cfX<5|W~Af2ZSCrxqrMKx91>!yS
vOKH!m~FOV<G?M}RxJTokFJeL#GR`?zn>G`mAtIWjxDX0rxGo~rqvJp~Bg!s8-
x5KfcBgf}HUVy#098hQElp1gJQWC5J5gOUZ0?t;);T(WK)2QFOy6NMA0I}Rg9;8M*prcQgvV%ff#8PUxBFW6A^hIb{IV0i^6Wmb@
w~L?P?_Csp>ds9=F|DN(oX|%!Yo($JE}i9(v`^MY$z4KBNjpzg5vPlwOtB-z1IHOZIw@2|aFXNhd@JrzZZpuQ!};@WgFnQrj-
~AiifjaVk$L3VI4t`NTQ@4mBZWi8GcW3Ar`60CwYV@R^lbG}V&aa8$&7bTf>54BXZk5p?o2ZgX9pTh!hvtd-Gio&`?w}5FD4XI>6
l^6fLKl}4UfY&Y>X@_MFcX3rIBoh=8c2wdNqY7@~6_UC~pW3FgGHUeBR}3xS);F$5OZS1{PiPnG}m<84_TTPUp1*R!L+WA(zXEc)
iq}NhIaA3$vAErY_`jcTyy^N|C9`g#!wO-FMvtTP|m9sUIx=uJtOS4J9<b=Is)Hrb?dY33LC_urSv9keiq>*|v{sWoIPpT*tZoup
_%}0?_jkuv*IcT7n(70B0ZJUG>8TX&xpRf{yvAO)3vsaIez!gy)N)iy<{DH#G41GNTNgb97<Blg<JdG&mRSASmGh^m875;3_el4-
@FU$W~_ZZ2h%J>a{z{dk9m<n8PrnELMY^{T}&Hr8=z-!uh<6#3e3uaf>w9*E3vbK*Pko)|5^sX0XVa=_jp;=4y-
EUM9dU+$o(pS+Sd0WoCA=4dl_8OQiFZA+H2HZ;;((>rG#e8AH2t&feK=AIem*4P#U9w8`8?0L?g;;p@j&G&ZlZl+_W0EAu(bhl8M
HPNd1Q@y0J?)&pWI;jro>X{I~<#?yugY+fbK=$(<_bHqP2NqWGVs3+O_49!1iI$J^q;5}_Qq{MAqQGttO>9;4lAPJi^wfx9UdC1z
f<dV&X6$P|gt|aR1nzxWnP2ufYRjNY=;(X5|EiD^FS&)h5Oi#DVV=D%LlEr~*rizTCTC7kkOnq61isM<J@v1T&dLXH<*G|Ye`ikM
&`Ip>eR+oX>1{JZCJh>x+oukhj*2{n=GliAhkMWSW9VX3<kr)nFcNND+1A6Nt39j8|X{GJ=-
&}&@zKCE#TR8;MW!c?s#Quz0wEFqo@Kz;LS(=R6v}<{thm_Z(d~{lIkQd}y{rIChgPZdT(N8~#N$~+oIh`04QC);>PKpqqzb3G09
xB~Ujo#P*Szi%5J1OfK8Mz!Nn3B|VmKQD?4qaqfePKhL&qBt%M_4{rJY^-~wDF_-
{#4dZ<g~+8Cb*A0>bOXz>qhVTdiY)cYBKJ<y{peL)9S*^e)ZI;o(`&~ZuN9nJsp)#b-
}A_VNJGtPP6LK)jKN!)l*Sj=t=6UJz=vtev<R^^3@hAmZ{5E%?PvNr0SGsNLb6aij=7?2o=@0xTd@@I(#to{1sEPq@Iga!J4Of=A
x2meO$BA;>zWpH1G_hTGGZ>DdKIs%h6~3%A(uGYmm$Yv(@5Ol?<eITCKyCO{;G#omMX_*Htgvvg)N?M?ERW{nTiDI~>&5lC5>K<I
~0U@bVk^HbG*1F}S+w-%bX%lgqxln)2gk*?&<w|0j_B{{-bT$#2LocqYxCHg4p8a>?tXi-uppAcpSx#}+M5tG>OuU0zc{NNiG98F
56vR=iDyoP{?oHZB^LbNK63yvp_t;TA8(o+2dUJiOBbQ)yVj0l{WPq$w3jwRLrYEb+--
RYR1J1@1~$N&BXMch`H{FE48O3NP*AuD?6OnhIh(+RjL?F`1O#%G-
2XEHar7&Vp_?O0up>+rJ!+t|r%mn}OWb<5j#*FUTZOc}vGH#(TqZ1~>nUl*`*UUEbU(JB<2w{V{Kkls77^kqekJdP6?I_#$O#Za4
l1P)h*<6ay3h000O8001EX1OM}8-
3I^wgcJY(4*&oF0000000000qyYc`002yHV_|G%b1!9XE_q>XY*0%90u%!j000080000X0G%Kt?6?X50L2~v01p5F00000000000
Hgs52mk;~Z)0I>WpgibbuM{fZER3W0Rj{Q6aWAK2mk;8ApnT0z$vi`000ml000jF0000000000005)`?-Bq2OmAahY-MvVb!#qpV
Qp+sO928D0~7!N00;m803iSmdKFcr0RRB>0{{Rc00000000000001_0nHr%08embZb4^dZgfm(VlP8)ZggR3Ze?<FFJE72ZfSI1U
oLQYP)h*<6ay3h000O8001EX0aAW}i30!t00{s9CIA2c0000000000qye)Z002*LWo|)dWo~p#X<{!!Z*Fv9X>Mh5b1!6aZ)s$6a
A9L*b1rasP)h*<6ay3h000O8001EX1722Owg><KHy8i_9{>OV0000000000qyc~<002*LWo|)dWo~p#X<{!%Z*py6bT3kAV`xHeV
tFobc~DCM0u%!j000080000X0O>6T`I8+005f&~03iSX00000000000HgtPEC2vcaAj^mXJu}5Ole{-
MsIR$VRSE4Wq5Q_Wo~3;axQRrP)h*<6ay3h000O8001EXyoEEFngjp<dkX*n9{>OV0000000000qya@r002*LWo|)dWo~p#X<{!^
YiVq3b1z?CX>MtBUtcb8c~DCM0u%!j000080000X0Okhw{v`ka03!eZ044wc00000000000HgsNPXGW<aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBV7X>MtBUtcb8c~DCM0u%!j000080000X0O5{sD@+go0G>7g04)Fj00000000000HgthPXGW<aAj^mXJu}5
Ole{-RBvx=b1y=5X>4?9ZZBhRZggdMbYE>@ZeeF-axQRrP)h*<6ay3h000O8001EX3ld0|Bmw{cHUt0wA^-
pY0000000000qyZdY002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFJx(EW-f4fP)h*<6ay3h000O8001EXctFwnBLn~d-U<K!A^-
pY0000000000qyd0p002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFJ)wDbS`jtP)h*<6ay3h000O8001EXq>UqGJO%&&)DZvxEdT
%j0000000000qygh*002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFK1<RUvgz|Y<XX8Wn^h#E^v8JO928D0~7!N00;m803iUgRgM
Jt1ONaV4*&o!00000000000001_0cvdk08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcXJvF>a%FIAd0%a1b8}&5WiD`eP)h*<6ay
3h000O8001EXvnj$_!vX*R-
Uk2xCjbBd0000000000qyeyU002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFKA_Ka9?z9Z)`4bc~DCM0u%!j000080000X010)c<
xm6w0453m04M+e00000000000Hgu9bpQZQaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZB+aVPs!(YiVq3E^v8JO928D0~7!N00;m803iV11-
qns1^@v45C8x&00000000000001_0Zw`V08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcaCvlSZ*E_7Wo%_<a$#*>Wq4&{E^v8JO9
28D0~7!N00;m803iU(a08?J0RR9r1ONah00000000000001_0U3b+08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrca%Ev;UuJ1+Wi
D`eP)h*<6ay3h000O8001EX)G8&teg^;mlN0~|Bme*a0000000000qybrj002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLGsLVQ
g$JaCuNm0Rj{Q6aWAK2mk;8AppqnJxIy~0006D001Tc0000000000005)`8H)e_PjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoaWo
>0`Vr6nJaCuNm0Rj{Q6aWAK2mk;8Apo1}FVQCh00007001Ze0000000000005)`Cy)RDPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>
Koab#7m9d30!RZZ2?nP)h*<6ay3h000O8001EXALWA*69WJM{00C3BLDyZ0000000000qydzZ002*LWo|)dWo~p#X<{!_Z*OdKFG
6)`Y;<XEFLP*RY-}!Yc~DCM0u%!j000080000X0A88DA!Y;s05}T(04)Fj00000000000HguvmH+@xaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9aUuR`>Uu|V`b75y?b1rasP)h*<6ay3h000O8001EX2ek92@&o_?^$h?3FaQ7m0000000000qyd?m002*L
Wo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLY;Lb7f(2V`yJ(Wpi_3XJvCPaCuNm0Rj{Q6aWAK2mk;8ApoiXcgu|g001Zo001Tc00000
00000005)`*`NRbPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KocXlZV1X>MmOaCuNm0Rj{Q6aWAK2mk;8ApjUF3|cP%008{~001Tc
0000000000005)`s-
*w`PjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KocX>Da+Zf|!kaCuNm0Rj{Q6aWAK2mk;8ApodOk^PYb003|d001HY000000000000
5)`9j5>QPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KocZ)9&SaCuNm0Rj{Q6aWAK2mk;8ApjKQ;*)0u002k~001Wd000000000000
5)`?yCR*PjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KofWny1uWpra`E^v8JO928D0~7!N00;m803iS{f+?f&1^@uI5C8xu0000000
0000001_0h+M@08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrccV%K<b7f(2V`wgLc~DCM0u%!j000080000X06C<h{h|T@0IvlA03
!eZ00000000000HguZxBvi8aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZCIoX>?^SaCuNm0Rj{Q6aWAK2mk;8ApqtE_x>dS001KZ001Qb0000000000005)`wYvZSPjF>!L1$%dbWCYt
FH~=DY;!L|b#ruYZ7*M6X>MtBUtcb8c~DCM0u%!j000080000X08Ly`05bsq02KlN03`qb00000000000HgsOyZ``CaAj^mXJu}5
Ole{-
RBvx=b1y@6b98TQFJEPNVQp}1WiD`eP)h*<6ay3h000O8001EXe?<7qvj6}9i2(or9smFU0000000000qydw?002*LWo|)dWo~p#
X<{!_Z*OdKFJE72ZfSI1UoLQYP)h*<6ay3h000O8001EX1eHin$_4-
cf)M}!8~^|S0000000000qyd7y002*LWo|)dWo~p#X<{!_Z*OdKFJowBV{3CRaCuNm0Rj{Q6aWAK2mk;8Apj!Z1Rl{30071~000^
Q0000000000005)`hQ$B?PjF>!L1$%dbWCYtFH~=DY;!MTZ*pZWaCuNm0Rj{Q6aWAK2mk;8Apo&kFi6(|001Ng0018V000000000
0005)`kJSJGPjF>!L1$%dbWCYtFH~=DY;!MnZ*psMaA9L*E^v8JO928D0~7!N00;m803iUB@mwY33jhGJDgXc%00000000000001
_0i)Oe08embZb4^dZgfm(VlQKFZggdMbS`jtP)h*<6ay3h000O8001EX!<<;hqZj}HMOy#>7XSbN0000000000qyfC-
002*LWo|)dWo~p#X<{#EVRCL|b8{|mc~DCM0u%!j000080000X0P?6?G584p02U<x02lxO00000000000Hgtw{Qv+@aAj^mXJu}5
Ole{-
aB^>EX>4V4E^v8JO928D0~7!N00;m803iTn22Vav0001G0000Y00000000000001_0m26X08embZb4^dZgfm(VlQxVZ+2;9WpZ;b
Utei%X>?y-
E^v8JO928D0~7!N00;m803iU@`IGbs5&!^CLjV9E00000000000001_0a6G708embZb4^dZgfm(VlQxVZ+2;9WpZ;bZ*XO9VQDUK
c~DCM0u%!j000080000X0CE+0(tQE|096J60384T00000000000Hgt#8UX-LaAj^mXJu}5Ole{-
a%FIAd0%61ZggdMbS`jtP)h*<6ay3h000O8001EX^$UL7g9iWr0TTcK761SM0000000000qybSK0RT^MWo|)dWo~p#X<{#OWp-
(0cP?;wP)h*<6ay3h000O8001EXLHi3r!xR7jTrL0r3jhEB0000000000qyY#e0RU5FbaZKMXLBxac~DCQ1^@s604xA30IdxG0Q5
Nl0000
"""

def __cubkit_bootstrap__():
    # CubKit import-debug: this function is generated by CubKit.
    # It prepares bundled files before the real MCUB module code below runs.
    import base64
    import hashlib
    import json
    import os
    import sys
    import types
    import zipfile
    from pathlib import Path
    from types import MappingProxyType

    # CubKit import-debug: decode and verify the embedded zip payload.
    data = base64.b85decode("".join(__cubkit_bundle_b85__.split()).encode("ascii"))
    digest = hashlib.sha256(data).hexdigest()
    if digest != __cubkit_bundle_sha256__:
        raise RuntimeError("CubKit embedded bundle checksum mismatch")

    # CubKit import-debug: cache extraction avoids rewriting files on every import.
    cache_root = Path(os.environ.get("CUBKIT_CACHE_DIR", Path.home() / ".cache" / "cubkit"))
    bundle_dir = cache_root / __cubkit_module_id__ / digest
    marker = bundle_dir / ".cubkit-extracted"
    if not marker.exists():
        bundle_dir.mkdir(parents=True, exist_ok=True)
        archive_path = bundle_dir / "bundle.zip"
        archive_path.write_bytes(data)
        with zipfile.ZipFile(archive_path) as archive:
            resolved_bundle_dir = bundle_dir.resolve()
            for member in archive.infolist():
                destination = (bundle_dir / member.filename).resolve()
                if destination != resolved_bundle_dir and resolved_bundle_dir not in destination.parents:
                    raise RuntimeError("unsafe path in CubKit embedded bundle")
            archive.extractall(bundle_dir)
        marker.write_text(digest, encoding="utf-8")

    # CubKit import-debug: expose extracted top-level files for normal absolute imports.
    bundle_path = str(bundle_dir)
    if bundle_path not in sys.path:
        sys.path.insert(0, bundle_path)

    # CubKit import-debug: build private package search paths for relative imports.
    relative_import_paths = [bundle_path]
    for package_dir in reversed(__cubkit_package_dirs__):
        package_path = bundle_dir / package_dir
        if package_path.is_dir():
            relative_import_paths.insert(0, str(package_path))

    module_globals = globals()
    module_globals["__path__"] = relative_import_paths
    module_globals["__package__"] = module_globals.get("__name__", __cubkit_module_id__)
    module_spec = module_globals.get("__spec__")
    if module_spec is not None:
        module_spec.submodule_search_locations = relative_import_paths

    def load_strings():
        import copy

        return copy.deepcopy(__cubkit_locales__)

    # Public build-runtime API used by generated source modules.
    cubkit_pkg = sys.modules.get("cubkit")
    if cubkit_pkg is None:
        cubkit_pkg = types.ModuleType("cubkit")
        sys.modules["cubkit"] = cubkit_pkg
    if not hasattr(cubkit_pkg, "__path__"):
        cubkit_pkg.__path__ = []
    cubkit_pkg.load_strings = load_strings

    # CubKit import-debug: expose vendored libraries through `from cubkit.lib import name`.
    lib_path = bundle_dir / __cubkit_lib_dir__
    if lib_path.is_dir():
        lib_path_str = str(lib_path)
        if lib_path_str not in sys.path:
            sys.path.insert(0, lib_path_str)

        lib_pkg = sys.modules.get("cubkit.lib")
        if lib_pkg is None:
            lib_pkg = types.ModuleType("cubkit.lib")
            sys.modules["cubkit.lib"] = lib_pkg
        lib_pkg.__path__ = [lib_path_str]
        lib_pkg.__package__ = "cubkit"
        setattr(cubkit_pkg, "lib", lib_pkg)

    class Assets:
        def __init__(self, root):
            self.root = root

        @property
        def available(self):
            return self.root is not None and self.root.is_dir()

        def _resolve(self, relative_path):
            if not self.available:
                raise FileNotFoundError("this CubKit module has no assets directory")
            root = self.root.resolve()
            candidate = (root / relative_path).resolve()
            if candidate != root and root not in candidate.parents:
                raise ValueError("asset path must stay inside the assets directory")
            return candidate

        def get(self, relative_path):
            path = self._resolve(relative_path)
            if not path.exists():
                raise FileNotFoundError(path)
            return path

        def exists(self, relative_path):
            try:
                return self._resolve(relative_path).exists()
            except (FileNotFoundError, ValueError):
                return False

        def read_bytes(self, relative_path):
            return self.get(relative_path).read_bytes()

        def read_text(self, relative_path, encoding="utf-8"):
            return self.get(relative_path).read_text(encoding=encoding)

        def read_json(self, relative_path, encoding="utf-8"):
            return json.loads(self.read_text(relative_path, encoding=encoding))

        def __bool__(self):
            return self.available

        def __truediv__(self, relative_path):
            return self.get(relative_path)

    assets_root = bundle_dir / __cubkit_assets_dir__ if __cubkit_assets_dir__ else None
    assets = Assets(assets_root)
    metadata = MappingProxyType(dict(__cubkit_metadata__))

    def resource(relative_path):
        return assets.get(relative_path)

    environment = MappingProxyType({
        "root": bundle_dir,
        "assets": assets,
        "locales": __cubkit_locales__,
        "metadata": metadata,
    })

    def get_environment():
        return environment

    public_runtime = {
        "assets": assets,
        "get_environment": get_environment,
        "load_strings": load_strings,
        "metadata": metadata,
        "resource": resource,
        "root": bundle_dir,
    }
    for public_name, public_value in public_runtime.items():
        setattr(cubkit_pkg, public_name, public_value)
    current_exports = list(getattr(cubkit_pkg, "__all__", ()))
    cubkit_pkg.__all__ = current_exports + [
        name for name in public_runtime if name not in current_exports
    ]

    runtime_package = module_globals["__package__"]
    runtime_name = f"{runtime_package}._cubkit"
    runtime_module = types.ModuleType(runtime_name)
    runtime_module.__package__ = runtime_package
    runtime_module.__file__ = str(bundle_dir / "_cubkit.py")
    runtime_module.__all__ = (
        "Assets", "assets", "environment", "get_environment", "load_strings",
        "locales", "metadata", "resource", "root",
    )
    runtime_module.Assets = Assets
    runtime_module.assets = assets
    runtime_module.environment = environment
    runtime_module.get_environment = get_environment
    runtime_module.load_strings = load_strings
    runtime_module.locales = __cubkit_locales__
    runtime_module.metadata = metadata
    runtime_module.resource = resource
    runtime_module.root = bundle_dir
    sys.modules[runtime_name] = runtime_module
    parent_module = sys.modules.get(runtime_package)
    if parent_module is not None:
        setattr(parent_module, "_cubkit", runtime_module)

__cubkit_bootstrap__()
del __cubkit_bootstrap__

# ---- CubKit entrypoint: OpenAgentMain.py ----
# Standard library
import asyncio
import copy
import html
import time
import uuid
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

# Third-party dependencies
import aiohttp

# SDK
import core.lib.loader.module_base as loader
import core.lib.loader.module_config as cfg
import core.lib.types as typ
from cubkit import load_strings
from utils.tg_emoji import tg_emoji_to_link

# Build config
from .Settings import (
    DEFAULT_AGENT_TIMEOUT,
    DEFAULT_REASONING_MODE,
    REASONING_MODES,
    DEFAULT_STREAM,
    DEFAULT_SYSTEM_PROMPT,
    DEFAULT_TOOL_RULES_ENABLED,
    DEFAULT_TOOL_TIMEOUT,
    DEFAULT_USE_TOOLS,
    DEFAULT_CONTAINER_ENABLED,
    DEFAULT_CONTAINER_API,
    DEFAULT_CONTAINER_NAME,
    DEFAULT_CONTAINER_USER,
    QUICK_SETTING_KEYS,
    MAX_DETAIL_CHARS,
    MAX_MODELS_LISTED,
    MAX_REPLY_CHARS,
    MODELS_ARG,
    PROFILE_ARG,
    REASONING_PROFILES,
    REASONING_EFFORTS,
    MODELS_PAGE_SIZE,
    PROGRESS_UPDATE_INTERVAL,
    STREAM_UPDATE_INTERVAL,
    CUSTOM_EMOJI,
    DEFAULT_CONTEXT_ENABLED,
    DEFAULT_CONTEXT_SIZE,
    DEFAULT_CONTEXT_WINDOW,
    MAX_CONTEXT_MESSAGES,
    CONTEXT_RESET_ARGS,
    CHAT_ID,
)

# Profile storage: per-provider settings (api_key, base_url, model, ...)
from .OpenAgentLib.profiles import (
    DEFAULT_PROFILE_NAME,
    PROFILE_FIELDS,
    ProfileStore,
    normalize_profile_field,
)

# Tools / Plugins
from .OpenAgentLib.Containers import CONTAINER_APIS, create_container
from .OpenAgentLib.Tools import (
    AgentPlugin,
    Tool,
    ToolContext,
    load_tools,
    run_system_prompt_hooks,
)

# Harness: the agent loop and the provider (UI-agnostic)
from .OpenAgentLib.harness import AgentError, RunCheckpoint, RunInput, run as harness_run
from .OpenAgentLib.providers import OpenAIProvider

# Chat context: DB history store + provider message building
from .OpenAgentLib.context import ContextStore, Conversation, build_messages
from .OpenAgentLib.reply_context import resolve_reply_message, sender_label

# Text rendering
from .OpenAgentLib.Format.RichBoby import document_tag, render_body
from .OpenAgentLib.Format.TextRender import RenderContext, render as render_text


class OpenAgent(loader.ModuleBase):
    name = "OpenAgent"
    version = "1.0.0"
    author = "@hairpin00"
    description: dict[str, str] = {
        "ru": "mini клиент LLM (OpenAI-совместимый API)",
        "en": "mini LLM client (OpenAI compatible API)",
    }

    strings = load_strings()

    # User config (global settings; per-provider values live in DB profiles)
    config = cfg.ModuleConfig(
        cfg.ConfigValue(
            "reasoning_mode",
            DEFAULT_REASONING_MODE,
            description=lambda self: self.strings("cfg_reasoning_mode"),
            validator=cfg.Choice(list(REASONING_MODES)),
        ),
        cfg.ConfigValue(
            "agent_timeout",
            DEFAULT_AGENT_TIMEOUT,
            description=lambda self: self.strings("cfg_agent_timeout"),
            validator=cfg.Integer(min=15, max=3600),
        ),
        cfg.ConfigValue(
            "system_prompt",
            DEFAULT_SYSTEM_PROMPT,
            description=lambda self: self.strings("cfg_system_prompt"),
            validator=cfg.String(),
        ),
        cfg.ConfigValue(
            "context_enabled",
            DEFAULT_CONTEXT_ENABLED,
            description=lambda self: self.strings("cfg_context_enabled"),
            validator=cfg.Boolean(),
        ),
        cfg.ConfigValue(
            "context_size",
            DEFAULT_CONTEXT_SIZE,
            description=lambda self: self.strings("cfg_context_size"),
            validator=cfg.Integer(min=0, max=MAX_CONTEXT_MESSAGES),
        ),
        cfg.ConfigValue(
            "context_window",
            DEFAULT_CONTEXT_WINDOW,
            description=lambda self: self.strings("cfg_context_window"),
            validator=cfg.Integer(min=0, max=100_000_000),
        ),
        cfg.ConfigValue(
            "use_tools",
            DEFAULT_USE_TOOLS,
            description=lambda self: self.strings("cfg_use_tools"),
            validator=cfg.Boolean(),
        ),
        cfg.ConfigValue(
            "container_enabled",
            DEFAULT_CONTAINER_ENABLED,
            description=lambda self: self.strings("cfg_container_enabled"),
            validator=cfg.Boolean(),
        ),
        cfg.ConfigValue(
            "container_api",
            DEFAULT_CONTAINER_API,
            description=lambda self: self.strings("cfg_container_api"),
            validator=cfg.Choice(list(CONTAINER_APIS)),
            show_if=lambda module: module.config["container_enabled"],
        ),
        cfg.ConfigValue(
            "container_name",
            DEFAULT_CONTAINER_NAME,
            description=lambda self: self.strings("cfg_container_name"),
            validator=cfg.RegExp(r"(?:[A-Za-z0-9_][A-Za-z0-9_.-]*)?"),
            show_if=lambda module: module.config["container_enabled"],
        ),
        cfg.ConfigValue(
            "container_user",
            DEFAULT_CONTAINER_USER,
            description=lambda self: self.strings("cfg_container_user"),
            validator=cfg.RegExp(r"(?:[A-Za-z_][A-Za-z0-9_.-]*)?"),
            show_if=lambda module: module.config["container_enabled"],
        ),
        cfg.ConfigValue(
            "tool_rules",
            DEFAULT_TOOL_RULES_ENABLED,
            description=lambda self: self.strings("cfg_tool_rules"),
            validator=cfg.Boolean(),
        ),
        cfg.ConfigValue(
            "stream",
            DEFAULT_STREAM,
            description=lambda self: self.strings("cfg_stream"),
            validator=cfg.Boolean(),
        ),
    )

    _http: aiohttp.ClientSession | None = None
    _active_requests: dict[str, dict[str, Any]] = {}
    _finished_requests: dict[str, dict[str, Any]] = {}
    _models_cache: tuple[str, ...] = ()
    _tools: list[Tool] = []
    _provider: OpenAIProvider | None = None
    _context_store: ContextStore | None = None
    _profiles: ProfileStore | None = None

    async def on_load(self) -> None:
        await super().on_load()

        self._inline_bot_id = (await self.subinline.bot.get_me()).id
        self._active_requests = {}
        self._finished_requests = {}
        self._models_cache = ()
        self._tools = load_tools(self.log)
        self._context_store = ContextStore(self.db, self.name.lower(), self.log)
        self.log.debug("OpenAgent tools loaded: %s", len(self._tools))

        # Named provider profiles (api_key, base_url, model, ...) live in the DB
        self._profiles = ProfileStore(self.db, self.name.lower(), self.log)
        await self._profiles.refresh()
        await self._migrate_profile_defaults()

        self.me = await self.client.get_me()
        if self.me.premium is False:
            for key, html_emoji in CUSTOM_EMOJI.items():
                CUSTOM_EMOJI[key] = tg_emoji_to_link(html_emoji)

        # One shared session for all requests, closed in on_unload
        self._quick_settings_lock = asyncio.Lock()
        trace = aiohttp.TraceConfig()

        async def body_sent(session, trace_ctx, params):
            # Chat payloads are serialized JSON bodies, written as a single chunk.
            notify = trace_ctx.trace_request_ctx
            if notify is not None:
                notify()

        trace.on_request_chunk_sent.append(body_sent)
        self._http = aiohttp.ClientSession(trace_configs=[trace])

    def emoji(self, name) -> str:
        if self.me.premium:
            return self.CUSTOM_EMOJI[name]
        else:
            return ''

    async def _migrate_profile_defaults(self) -> None:
        """Seed the ``default`` profile from the old per-provider ModuleConfig keys.

        The old keys (api_key, model, base_url, ...) are no longer part of
        ModuleConfig; after the first migration the stored module config is
        rewritten without them.
        """
        if self._profiles.names():
            return

        seed: dict[str, Any] = {}
        try:
            raw = await self.kernel.get_module_config(self.name, None)
        except Exception as exc:
            self.log.debug("OpenAgent old module config read failed: %s", exc)
            raw = None
        if isinstance(raw, dict):
            for field, default in PROFILE_FIELDS:
                seed[field] = raw.get(field, default)
        else:
            seed = dict(PROFILE_FIELDS)

        created, error = await self._profiles.create(DEFAULT_PROFILE_NAME, seed)
        if not created:
            self.log.error("OpenAgent default profile creation failed: %s", error)
            return
        self.log.debug("OpenAgent default profile seeded from ModuleConfig")

        # Drop the old per-provider keys (including the api_key secret) from
        # the stored module config.
        try:
            await self.kernel.save_module_config(self.name, self.config.to_dict())
        except Exception as exc:
            self.log.warning("OpenAgent module config cleanup failed: %s", exc)

    async def on_unload(self) -> None:
        for state in self._active_requests.values():
            state["task"].cancel()
        self._active_requests.clear()
        self._finished_requests.clear()
        self._tools = []
        self._provider = None
        self._context_store = None
        self._profiles = None

        if self._http is not None:
            await self._http.close()
            self._http = None
        await super().on_unload()

    @property
    def provider(self) -> OpenAIProvider:
        """The provider of the active profile; built once the http session exists."""
        if self._provider is None:
            self._provider = OpenAIProvider(
                self._http, self.active_profile_data(), self.strings, self.log
            )
        return self._provider

    def profile_value(self, field: str) -> Any:
        """One value of the active profile (with a safe pre-load fallback)."""
        default = dict(PROFILE_FIELDS).get(field)
        if self._profiles is None:
            return default
        return self._profiles.active_profile()[1].get(field, default)

    def active_profile_name(self) -> str:
        if self._profiles is None:
            return DEFAULT_PROFILE_NAME
        return self._profiles.active_profile()[0]

    def active_profile_data(self) -> dict[str, Any]:
        if self._profiles is None:
            return dict(PROFILE_FIELDS)
        return self._profiles.active_profile()[1]

    def profile_names(self) -> list[str]:
        if self._profiles is None:
            return [DEFAULT_PROFILE_NAME]
        return self._profiles.names() or [DEFAULT_PROFILE_NAME]

    @staticmethod
    def profile_choices(field: str) -> tuple[str, ...] | None:
        """Allowed values for a choice field, or None when free-form."""
        if field == "reasoning_profile":
            return REASONING_PROFILES
        if field == "reasoning_effort":
            return REASONING_EFFORTS
        return None

    def _request_state(self, request_id: Any) -> dict[str, Any] | None:
        """State of a running or finished request (picker works after done)."""
        if not request_id:
            return None
        return self._active_requests.get(request_id) or self._finished_requests.get(
            request_id
        )

    async def _rerender_request(self, state: dict[str, Any]) -> None:
        """Re-render the request message, keeping done/error as a result."""
        message = state.get("message")
        if message is None:
            return
        last = state.get("last_result")
        if last is not None:
            await self._edit_rich(
                message,
                self._build_result_text(
                    state, last["kind"], last["text"], message=message
                ),
                files=state.get("rich_files"),
            )
        else:
            await self._edit_rich(message, self._build_progress_text(state))

    def _is_admin(self, event: Any) -> bool:
        """Admin check that works for both callback and input events."""
        user_id = getattr(event, "sender_id", None) or getattr(event, "user_id", None)
        return user_id == self.kernel.ADMIN_ID

    async def _chat_with_tools(
        self,
        prompt: str,
        conversation: Conversation | None,
        state: dict[str, Any],
        message: Any,
        event: typ.Event,
        chat_id: int | str,
        profile: dict[str, Any],
        checkpoint: RunCheckpoint | None = None,
    ) -> str:
        """Thin UI adapter over the provider-agnostic harness loop.

        The harness drives the chat <-> tool steps; this method only
        translates its events into rich-message updates. ``profile`` is the
        active profile snapshot taken before the request started, so switching
        profiles later does not affect a run in progress.
        """

        async def on_event(name: str, payload: dict[str, Any]) -> None:
            if name == "provider_start":
                state["phase"] = "gathering" if payload["gathering"] else "sending"
                # The timer picks up transport events without delaying the POST.
                return
            if name == "finalizing":
                state["phase"] = "finalizing"
                return
            if name in ("tool_start", "tool_done"):
                state["phase"] = name
                state["phase_tool"] = payload["name"]
            elif name == "review":
                state["phase"] = state["review_status"]
            await self._edit_rich(message, self._build_progress_text(state))

        def on_request_sent() -> None:
            if state["phase"] == "sending":
                state["phase"] = "waiting"

        async def on_usage(usage: dict[str, Any]) -> None:
            # Latest provider step's token counts for the token_stats widget
            state["tokens"] = usage
            details = usage.get("completion_tokens_details")
            reasoning = (
                details.get("reasoning_tokens") if isinstance(details, dict) else None
            )
            if isinstance(reasoning, int) and reasoning >= 0:
                state["reasoning_tokens"] = state.get("reasoning_tokens", 0) + reasoning
            # Tokens billed by this step; the header pill adds them to the
            # chat total saved by the earlier requests
            total = int(usage.get("total_tokens") or 0) or (
                int(usage.get("prompt_tokens") or 0)
                + int(usage.get("completion_tokens") or 0)
            )
            state["request_tokens"] = int(state.get("request_tokens") or 0) + total

        async def on_stream(text: str) -> None:
            # Picked up by the refresh loop (_wait_for_reply); no edit here,
            # so a fast stream cannot flood Telegram with message edits
            state["stream_text"] = text
            if text:
                state["phase"] = "streaming"

        tools = self._tools if self.config["use_tools"] else []
        state["allow_attachments"] = bool(tools) and state["user_id"] == self.kernel.ADMIN_ID
        tool_context = ToolContext(
            logger=self.log,
            container=create_container(
                api=self.config["container_api"],
                name=self.config["container_name"],
                user=self.config["container_user"],
                enabled=bool(tools) and self.config["container_enabled"],
            ),
            http=self._http,
            event=event,
            chat_id=chat_id,
            client=self.client,
            inline_bot_id=self._inline_bot_id,
            provider=OpenAIProvider(
                self._http, profile, self.strings, self.log
            ),
            context_store=self._context_store if conversation is not None else None,
            conversation=conversation,
            current_prompt=checkpoint.prompt if checkpoint else None,
            tools=tools,
            state=state,
        )
        if checkpoint is None:
            await run_system_prompt_hooks(tools, tool_context)
            messages = build_messages(
                self.config["system_prompt"],
                self.config["tool_rules"],
                tools,
                conversation.history if conversation is not None else [],
                prompt,
                tool_context.system_prompt_modules,
                summary=conversation.summary if conversation is not None else "",
            )
        else:
            messages = checkpoint.messages
        return await harness_run(
            RunInput(
                messages=messages,
                tools=tools,
                tool_context=tool_context,
                state=state,
                provider=OpenAIProvider(
                    self._http, profile, self.strings, self.log, on_request_sent
                ),
                reasoning_mode=state["reasoning_mode"],
                agent_timeout=state["agent_timeout"],
                logger=self.log,
                strings=self.strings,
                on_event=on_event,
                on_usage=on_usage,
                tool_timeout=DEFAULT_TOOL_TIMEOUT,
                on_stream=on_stream if state["stream_enabled"] else None,
            )
        )

    @staticmethod
    def _clip(text: str) -> str:
        text = str(text)
        if len(text) <= MAX_REPLY_CHARS:
            return text
        return text[:MAX_REPLY_CHARS].rstrip() + "…"

    def _provider_label(self) -> str:
        raw = str(self.profile_value("base_url") or "").strip()
        parsed = urlparse(raw)
        label = parsed.netloc or parsed.path or raw or "provider"
        if len(label) > 40:
            label = label[:39] + "…"
        return label

    def _header(self, state: dict[str, Any], kind: str) -> str:
        return render_text(self, "status_header", RenderContext(state=state, kind=kind))

    def _guest_mention(self) -> str:
        username = (
            str(self.kernel.config.get("inline_bot_username") or "").strip().lstrip("@")
        )
        return f"@{username}" if username else "@bot"

    def _build_progress_text(self, state: dict[str, Any]) -> str:
        return render_text(
            self,
            "progress",
            RenderContext(kind="running", state=state),
        )

    def _build_result_text(
        self,
        state: dict[str, Any],
        kind: str,
        text: str = "",
        message: typ.Message = None,
    ) -> str:
        fmt = "cancelled" if kind == "cancelled" else "result"
        # Freeze the request duration once it has finished. Re-rendering the
        # result while paging through history must not keep advancing the timer.
        if "elapsed" not in state and state.get("start") is not None:
            state["elapsed"] = max(
                time.perf_counter() - float(state["start"]), 0.0
            )
        # Kept so a tool button can re-render the final message on click
        state["last_result"] = {"kind": kind, "text": text, "message": message}
        return render_text(
            self,
            fmt,
            RenderContext(
                kind=kind,
                text=text,
                copy_text=text,
                state=state,
                extra={"message": message, "attached_body": state.get("attached_body")},
            ),
        )

    def _build_error_text(self, text: str, detail: str | None = None) -> str:
        state = {"error_detail": detail} if detail else None
        return render_text(
            self,
            "error_standalone",
            RenderContext(kind="error", text=text, state=state),
        )

    def _build_usage_text(self) -> str:
        mention = self._guest_mention()
        command = html.escape(f"{mention} agent ", quote=True)
        return render_text(
            self,
            "usage",
            RenderContext(copy_text=command, label=self.strings("btn_copy_prompt")),
        )

    def _render_models(self, state: dict[str, Any]) -> str:
        """Render one page of the model list; ``state`` keeps the full list."""
        models = list(state.get("models") or [])
        pages = max((len(models) + MODELS_PAGE_SIZE - 1) // MODELS_PAGE_SIZE, 1)
        page = max(0, min(int(state.get("page") or 0), pages - 1))
        state["page"] = page
        start = page * MODELS_PAGE_SIZE
        return render_text(
            self,
            "models",
            RenderContext(
                state=state,
                extra={
                    "models": models[start : start + MODELS_PAGE_SIZE],
                    "page": page,
                    "pages": pages,
                },
            ),
        )

    async def _build_models_text(self) -> str:
        try:
            list_models = await self.provider.models()
        except AgentError as exc:
            return self._build_error_text(str(exc), detail=exc.detail)
        except Exception as exc:
            return self._build_error_text(
                self.strings("err_unexpected", error=str(exc))
            )

        self._models_cache = tuple(list_models)
        return self._render_models({"models": list(list_models), "page": 0})

    async def _prepare_attachments(self, state: dict[str, Any], text: str) -> None:
        if "<attached-file" not in text.lower():
            return
        attachments: dict[str, str] = {}
        body = render_body(text, MAX_REPLY_CHARS, attachments=attachments)
        files = []
        for src, media_id in attachments.items():
            tag = document_tag(media_id)
            if tag not in body:
                continue  # Trimmed out of the visible answer.
            path = Path(src)
            if state.get("allow_attachments") and self.config["use_tools"]:
                try:
                    path = path.expanduser()
                    if path.is_absolute() and path.is_file():
                        files.append(await self.subinline._upload_source_as_rich_file(
                            media_id, path, "document"
                        ))
                        continue
                except Exception as exc:
                    self.log.warning("OpenAgent attachment upload failed: %s", exc)
            error = self.strings("err_attachment", name=path.name)
            body = body.replace(tag, f"<p>{html.escape(error)}</p>")
        state["attached_body"] = body
        state["rich_files"] = files

    async def _edit_rich(
        self, message: Any, text: str, *, files: list[Any] | None = None
    ) -> bool:
        try:
            if files:
                await message.edit_rich(text, files=files, fallback=False)
            else:
                await message.edit_rich(text)
            return True
        except Exception as exc:
            self.log.warning("OpenAgent rich message edit failed: %s", exc)
            # Fallback: if edit failed because of invalid Rich HTML syntax, try fallback formatting
            try:
                # Replace content inside body or render clean escaped text
                plain_escaped = f"<blockquote><b>⚠️ HTML Error:</b> <code>{html.escape(str(exc))}</code></blockquote>\n<pre><code>{html.escape(text)}</code></pre>"
                await message.edit_rich(plain_escaped)
                return True
            except Exception as fallback_exc:
                self.log.debug(
                    "OpenAgent message update fallback failed: %s", fallback_exc
                )
                return False

    async def _wait_for_reply(
        self, task: asyncio.Task[str], message: Any, state: dict[str, Any]
    ) -> str:
        """Wait for the provider while refreshing the header and the live answer."""
        last_len = -1
        last_edit = 0.0
        while True:
            streaming = bool(state.get("stream_text"))
            interval = STREAM_UPDATE_INTERVAL if streaming else PROGRESS_UPDATE_INTERVAL
            timeout = interval if state["ui_alive"] else None
            done, _ = await asyncio.wait({task}, timeout=timeout)
            if done:
                return task.result()

            if streaming:
                # Nothing new in the answer: the header timer alone can wait
                # for the normal (slower) refresh
                length = len(state["stream_text"])
                now = time.perf_counter()
                if length == last_len and now - last_edit < PROGRESS_UPDATE_INTERVAL:
                    continue
                last_len, last_edit = length, now

            try:
                progress_text = self._build_progress_text(state)
                await message.edit_rich(progress_text)
                state["ui_errors"] = 0
            except Exception as exc:
                # If rich rendering or HTML in stream fails, fallback to escaped preview or report
                state["ui_errors"] = int(state.get("ui_errors") or 0) + 1
                self.log.debug("OpenAgent progress update failed: %s", exc)
                # If error is due to bad markup in live stream, don't let UI freeze
                if streaming:
                    try:
                        # Clean stream text in state if it's breaking HTML
                        fallback_text = self._build_progress_text(state)
                        await message.edit_rich(fallback_text)
                    except Exception:
                        pass
                if not streaming or state["ui_errors"] >= 3:
                    state["ui_alive"] = False

    def _build_notice_text(
        self, text: str, style: str = "primary", label: str | None = None
    ) -> str:
        return render_text(
            self,
            "notice",
            RenderContext(
                kind="notice",
                text=text,
                extra={"label": label or self.strings("status_done"), "style": style},
            ),
        )

    async def _handle_context_reset(self, event: typ.Message) -> str:
        chat_id = CHAT_ID
        if chat_id is None:
            return self._build_notice_text(
                self.strings("err_context_no_chat"),
                style="danger",
                label=self.strings("status_error"),
            )
        removed = await self._context_store.clear(chat_id)
        text = (
            self.strings("context_cleared", count=removed)
            if removed
            else self.strings("context_empty")
        )
        return self._build_notice_text(text)

    @loader.callback()
    async def on_cancel_request(self, call: typ.InlineMessage, data=None) -> None:
        if not call.sender_id == self.kernel.ADMIN_ID:
            return

        state = self._active_requests.get(data) if data else None
        if state is None or state["task"].done():
            await call.answer(self.strings("already_finished"))
            return
        state["cancelled"] = True
        state["task"].cancel()
        await call.answer(self.strings("cancelling"))

    @loader.callback()
    async def on_quick_setting(self, call: typ.InlineMessage, data=None) -> None:
        if not self._is_admin(call) or not isinstance(data, dict):
            return
        state = self._request_state(data.get("request_id"))
        key = data.get("key")
        if state is None or key not in QUICK_SETTING_KEYS:
            return
        async with self._quick_settings_lock:
            old = self.config[key]
            # A click on an older panel should only advance the value displayed.
            if old == data.get("value"):
                if key == "reasoning_mode":
                    new = REASONING_MODES[(REASONING_MODES.index(old) + 1) % len(REASONING_MODES)]
                else:
                    new = not old
                self.config[key] = new
                try:
                    saved = await self.kernel.save_module_config(self.name, self.config.to_dict())
                except Exception:
                    self.log.exception("Could not save QuickSettings")
                    saved = False
                if not saved:
                    self.config[key] = old
                    await call.answer(self.strings("quick_save_error"))
        await self._rerender_request(state)

    @loader.callback()
    async def on_model_picker_toggle(self, call: typ.InlineMessage, data=None) -> None:
        """Toggle the model picker plate under the status header."""
        if not self._is_admin(call):
            return

        state = self._request_state(data)
        if state is None:
            return
        state["model_picker_open"] = not bool(state.get("model_picker_open"))
        await self._rerender_request(state)

    @loader.callback()
    async def on_model_pick(self, call: typ.InlineMessage, data=None) -> None:
        """Apply one of the profile models and close the picker plate."""
        if not self._is_admin(call):
            return

        payload = data or {}
        request_id = payload.get("request_id")
        model = str(payload.get("model") or "").strip()
        state = self._request_state(request_id)
        if state is None or not model:
            return

        saved, _ = await self._profiles.set_field(
            self.active_profile_name(), "model", model
        )
        if saved:
            self._provider = None
            state["model"] = model
        state["model_picker_open"] = False
        await self._rerender_request(state)

    async def on_supplement(self, event: typ.InlineMessage, text, data=None) -> None:
        """Queue extra user text for a running request (Supplement input button)."""
        if getattr(event, "user_id", None) != self.kernel.ADMIN_ID:
            return

        text = str(text or "").strip()
        state = self._active_requests.get(data) if data else None
        if not text or state is None or state["task"].done():
            return
        # The harness drains this queue before the next provider step
        state.setdefault("supplements", []).append(text)

    @loader.callback()
    async def on_tool_args(self, call: typ.InlineMessage, data=None) -> None:
        """Toggle the details block (tool, description, args, output, time)."""
        if not call.sender_id == self.kernel.ADMIN_ID:
            return
        if not data:
            return

        state, entry = data
        entry["open"] = not entry.get("open")
        # Drop the cached buttons so they are rebuilt with the new style
        entry.pop("button", None)
        entry.pop("details_button", None)
        await call.answer()

        last = state.get("last_result")
        if last is None:
            # Still running: the next progress refresh renders the block
            return
        await self._edit_rich(
            call,
            self._build_result_text(state, last["kind"], last["text"], last["message"]),
            files=state.get("rich_files"),
        )

    @staticmethod
    def _repeat_prompt(state: dict[str, Any], from_history: bool) -> str:
        """Prompt shown by the current view, used by the Again button."""
        if from_history:
            history = state.get("history") or []
            total = len(history) // 2
            pos = int(state.get("history_pos", total - 1))
            if 0 <= pos < total:
                return str(history[2 * pos]["content"])
        return str(state.get("prompt") or "")

    @loader.callback()
    async def on_repeat_request(self, call: typ.InlineMessage, data=None) -> None:
        """Repeat the prompt of the exchange currently shown in the message."""
        if not call.sender_id == self.kernel.ADMIN_ID:
            return
        if not data:
            return

        state, from_history = data
        prompt = self._repeat_prompt(state, bool(from_history))
        if not prompt:
            await call.answer(self.strings("repeat_empty"))
            return

        await call.answer()
        # Re-run through the normal guest flow, editing the same message
        mode = state.get("reasoning_mode") if not from_history else None
        call.guest_args = f"--{mode} {prompt}" if mode in ("direct", "deep") else prompt
        call.reply_rich = call.edit_rich
        call.reply = call.edit
        try:
            if not from_history and state.get("checkpoint") is not None:
                await self._run_request(call, prompt, mode, retry=state)
            else:
                await self.guest_cmd_agent(call)
        except Exception as exc:
            await self.kernel.handle_error(
                exc, message="OpenAgent repeat request failed"
            )

    def _build_history_text(self, state: dict[str, Any]) -> str:
        """Render the exchange at ``state['history_pos']`` (the latest one is the normal result)."""
        history = state["history"]
        pos = state["history_pos"]
        total = len(history) // 2
        last = state.get("last_result")
        if pos == total - 1 and last is not None:
            return self._build_result_text(
                state, last["kind"], last["text"], last["message"]
            )
        return render_text(
            self,
            "history",
            RenderContext(
                kind="done",
                text=history[2 * pos + 1]["content"],
                state=state,
                extra={
                    "prompt": history[2 * pos]["content"],
                    "pos": pos,
                    "total": total,
                },
            ),
        )

    @loader.callback()
    async def on_history_scroll(self, call: typ.InlineMessage, data=None) -> None:
        """Back / Next through the saved exchanges, editing the message in place."""
        if not call.sender_id == self.kernel.ADMIN_ID:
            return
        if not data:
            return

        state, step = data
        total = len(state.get("history") or []) // 2
        pos = int(state.get("history_pos", total - 1)) + step
        if pos < 0:
            await call.answer(self.strings("history_first"))
            return
        if pos >= total:
            await call.answer(self.strings("history_last"))
            return

        state["history_pos"] = pos
        await call.answer()
        await self._edit_rich(
            call, self._build_history_text(state),
            files=state.get("rich_files") if pos == total - 1 else None,
        )

    @loader.callback()
    async def on_change_model(self, call: typ.InlineMessage, data=None) -> None:
        if not call.sender_id == self.kernel.ADMIN_ID:
            return

        if not data:
            return

        if isinstance(data, tuple) and len(data) == 2:
            state, model = data
            model = str(model)
        else:
            state, model = None, str(data)

        profile_name = self.active_profile_name()
        saved, error = await self._profiles.set_field(profile_name, "model", model)
        if not saved:
            await call.answer(
                self.strings("err_profile_value", error=error), alert=True
            )
            return

        self._provider = None
        await call.answer(self.strings("model_changed", model=model))
        if state is not None:
            await self._edit_rich(call, self._render_models(state))
        elif self._models_cache:
            await self._edit_rich(
                call,
                self._render_models({"models": list(self._models_cache), "page": 0}),
            )

    @loader.callback()
    async def on_models_scroll(self, call: typ.InlineMessage, data=None) -> None:
        """Back / Next through the paginated model list."""
        if not call.sender_id == self.kernel.ADMIN_ID:
            return
        if not data:
            return

        state, step = data
        models = state.get("models") or []
        pages = max((len(models) + MODELS_PAGE_SIZE - 1) // MODELS_PAGE_SIZE, 1)
        page = int(state.get("page") or 0) + step
        if page < 0:
            await call.answer(self.strings("models_first"))
            return
        if page >= pages:
            await call.answer(self.strings("models_last"))
            return

        state["page"] = page
        await call.answer()
        await self._edit_rich(call, self._render_models(state))

    def _build_profile_menu_text(self, menu: dict[str, Any]) -> str:
        """Render the profile menu; ``menu`` carries the live message reference."""
        menu["profile"] = self.active_profile_name()
        menu["profile_data"] = self.active_profile_data()
        return render_text(
            self,
            "profile_menu",
            RenderContext(extra={"menu": menu}),
        )

    async def _handle_profile_subcommand(self, event: typ.Event, target: str) -> None:
        """Open the profile menu, optionally switching to ``target`` first."""
        menu: dict[str, Any] = {
            "message": None,  # filled after the rich reply is sent
            "reveal": False,
            "profile": "",
            "profile_data": {},
        }
        if target:
            switched = await self._profiles.set_active(target)
            if not switched:
                await event.reply_rich(
                    self._build_notice_text(
                        self.strings("profile_missing", name=target),
                        style="danger",
                        label=self.strings("status_error"),
                    )
                )
                return
            self._provider = None

        message = await event.reply_rich(self._build_profile_menu_text(menu))
        menu["message"] = message
        # Re-render once so the buttons carry the live message reference
        await self._edit_rich(message, self._build_profile_menu_text(menu))

    @loader.callback()
    async def on_profile_switch(self, call: typ.InlineMessage, data=None) -> None:
        """Switch the active profile from the bottom row of the profile menu."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        name = str(payload.get("profile") or "")
        if not name:
            return

        if not await self._profiles.set_active(name):
            await call.answer(self.strings("profile_missing", name=name), alert=True)
            return

        self._provider = None
        await call.answer(self.strings("profile_switched", name=name))
        await self._edit_rich(call, self._build_profile_menu_text(menu))

    @loader.callback()
    async def on_profile_reveal(self, call: typ.InlineMessage, data=None) -> None:
        """Toggle the API key between masked and revealed in the profile menu."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        menu["reveal"] = not bool(menu.get("reveal"))
        await call.answer()
        await self._edit_rich(call, self._build_profile_menu_text(menu))

    async def on_profile_edit(self, call: typ.InlineMessage, text, data=None) -> None:
        """Set one profile field from the value typed into an input button."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        field = str(payload.get("field") or "")
        raw_text = str(text or "").strip()

        value, error = normalize_profile_field(field, raw_text)
        if not error:
            profile_name = str(menu.get("profile") or self.active_profile_name())
            saved, _ = await self._profiles.set_field(profile_name, field, value)
            if saved:
                self._provider = None

        message = menu.get("message")
        if message is not None:
            await self._edit_rich(message, self._build_profile_menu_text(menu))

    async def on_profile_create(self, call: typ.InlineMessage, text, data=None) -> None:
        """Create a profile from the name typed into the create input button."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        name = str(text or "").strip()

        created, _ = await self._profiles.create(name)
        if created:
            self._provider = None

        message = menu.get("message")
        if message is not None:
            await self._edit_rich(message, self._build_profile_menu_text(menu))

    async def on_profile_delete(self, call: typ.InlineMessage, text, data=None) -> None:
        """Delete the profile named by the typed text."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        name = str(text or "").strip()
        deleted, _ = await self._profiles.delete(name)
        if deleted:
            self._provider = None

        message = menu.get("message")
        if message is not None:
            await self._edit_rich(message, self._build_profile_menu_text(menu))

    @loader.callback()
    async def on_profile_cycle(self, call: typ.InlineMessage, data=None) -> None:
        """Cycle a choice field to the next allowed value."""
        if not self._is_admin(call):
            return

        payload = data or {}
        menu = payload.get("menu") or {}
        field = str(payload.get("field") or "")
        choices = self.profile_choices(field)
        if not choices:
            return

        current = str(self.profile_value(field) or "")
        index = choices.index(current) if current in choices else -1
        next_value = choices[(index + 1) % len(choices)]
        saved, _ = await self._profiles.set_field(
            self.active_profile_name(), field, next_value
        )
        if saved:
            self._provider = None

        message = menu.get("message")
        if message is not None:
            await self._edit_rich(message, self._build_profile_menu_text(menu))

    @loader.guest_command(
        "agent",
        doc_ru="[--deep | --direct] <запрос> | models | reset | profile [имя]",
        doc_en="[--deep | --direct] <prompt> | models | reset | profile [name]",
    )
    async def guest_cmd_agent(self, event: typ.Event) -> None:
        raw = (event.guest_args or "").strip()
        reasoning_mode = str(self.config["reasoning_mode"])
        flag, _, remainder = raw.partition(" ")
        if flag in ("--deep", "--direct"):
            reasoning_mode = flag[2:]
            raw = remainder.lstrip()
        msg = await resolve_reply_message(event, self._inline_bot_id)

        file_text_parts: list[str] = []
        if msg is not None:
            # Handle document (file)
            if getattr(msg, "document", None):
                doc = msg.document
                # Only process text-based files (by mime type or extension)
                mime = getattr(doc, "mime_type", "") or ""
                name = msg.file.name or "file"
                is_text = (
                    mime.startswith("text/")
                    or mime
                    in (
                        "application/json",
                        "application/xml",
                        "application/javascript",
                        "application/x-python-code",
                    )
                    or name.lower().endswith(
                        (
                            ".txt",
                            ".md",
                            ".py",
                            ".js",
                            ".json",
                            ".xml",
                            ".html",
                            ".css",
                            ".csv",
                            ".log",
                            ".ini",
                            ".cfg",
                            ".yaml",
                            ".yml",
                            ".toml",
                            ".sh",
                            ".sql",
                        )
                    )
                )
                if is_text:
                    try:
                        file_bytes = await msg.download_media(bytes)
                        content = file_bytes.decode("utf-8", errors="replace")
                        file_text_parts.append(
                            f"\n\n--- Attached file: {name} ({len(content)} chars) ---\n{content}\n--- End of {name} ---"
                        )
                    except Exception as exc:
                        self.log.debug(
                            "OpenAgent failed to read attached document: %s", exc
                        )
                        file_text_parts.append(
                            f"\n\n[Attached file: {name} - could not read: {exc}]"
                        )
                else:
                    file_text_parts.append(
                        f"\n\n[Attached file: {name} (type: {mime or 'unknown'}) - binary file, not processed]"
                    )

            # Handle photo (image)
            elif getattr(msg, "photo", None):
                file_text_parts.append(
                    "\n\n[Attached image - vision support depends on the model/provider]"
                )

        if not file_text_parts:
            if not raw:
                await event.reply_rich(self._build_usage_text())
                return

            if raw == PROFILE_ARG or raw.startswith(PROFILE_ARG + " "):
                await self._handle_profile_subcommand(event, raw.partition(" ")[2].strip())
                return

            if raw == MODELS_ARG:
                await event.reply_rich(await self._build_models_text())
                return

            if raw.lower() in CONTEXT_RESET_ARGS:
                await event.reply_rich(await self._handle_context_reset(event))
                return

        raw = f"[command sender: event.message.id({event.message.id}), event.message.chat_id({event.message.chat_id}) event.message.sender_id({event.message.sender_id})]: {await sender_label(event.message)}\n{raw}"
        reply_text = msg.html_text if msg is not None else None
        if msg is not None and (reply_text or file_text_parts):
            raw += f"\n[reply context: event.id({msg.id}), event.chat_id({msg.chat_id}) event.sender_id({msg.sender_id})]:\n[reply sender]: {await sender_label(msg)}"
            if reply_text:
                raw += f"\n{reply_text}"
            raw += "".join(file_text_parts)

        await self._run_request(event, raw, reasoning_mode)

    async def _run_request(
        self,
        event: typ.Event | typ.InlineMessage,
        raw: str,
        reasoning_mode: str,
        *,
        retry: dict[str, Any] | None = None,
    ) -> None:
        start = time.perf_counter()
        request_id = uuid.uuid4().hex
        agent_timeout = int(self.config["agent_timeout"])
        ttl = agent_timeout + 60
        profile_name, profile = self._profiles.active_profile()
        profile_snapshot = dict(profile)
        chat_id = CHAT_ID
        context_enabled = chat_id is not None and bool(self.config["context_enabled"])
        state: dict[str, Any] = {
            "request_id": request_id,
            "message": None,
            "models": [
                m.strip()
                for m in str(profile_snapshot.get("models") or "").split(",")
                if m.strip()
            ],
            "model_picker_open": False,
            "phase": "prepare",
            "stream_enabled": bool(self.config["stream"]),
            "reasoning_mode": reasoning_mode,
            "agent_timeout": agent_timeout,
            "start": start,
            "model": str(profile_snapshot.get("model")),
            "provider": self._provider_label(),
            "cancelled": False,
            "ui_alive": True,
            "prompt": raw,
            "tool": "",
            "tool_calls": 0,
            "context_window": int(self.config.get("context_window") or 0),
            "user_id": retry["user_id"] if retry else event.message.sender_id,
        }
        checkpoint = None
        tool_event = event
        if retry is not None:
            checkpoint = copy.deepcopy(retry["checkpoint"])
            tool_event = retry["tool_event"]
            for key in ("tool_calls", "todos", "supplements"):
                if key in retry:
                    state[key] = copy.deepcopy(retry[key])
        state["tool_event"] = tool_event
        task = None
        try:
            cancel_button = self.Button.rich.inline(
                self.strings("btn_cancel"),
                self.on_cancel_request,
                data=request_id,
                style="danger",
                ttl=ttl,
                html_tag=True,
            )
            # TextRender's cancel_button module joins both into one row
            state["cancel_btn"] = cancel_button
            state["supplement_btn"] = self.Button.rich.input(
                self.strings("btn_supplement"),
                self.on_supplement,
                data=request_id,
                style="primary",
                ttl=ttl,
                html_tag=True,
            )

            message = await event.reply_rich(self._build_progress_text(state))
            state["message"] = message

            context_size = int(self.config["context_size"])
            conversation = None
            if context_enabled:
                if checkpoint is not None:
                    conversation = checkpoint.conversation
                else:
                    conversation = await self._context_store.snapshot(
                        chat_id, limit_turns=context_size
                    )
            history = conversation.history if conversation is not None else []
            state["context_count"] = len(history) // 2
            # Tokens of the earlier requests in this chat (the pill adds the live one)
            state["chat_tokens_base"] = (
                await self._context_store.load_usage(chat_id) if context_enabled else 0
            )
            if context_enabled:
                # Snapshot for the pager: errors can still scroll back
                state["history"] = history
                state["history_pos"] = max(len(history) // 2 - 1, 0)
            task = asyncio.create_task(
                self._chat_with_tools(
                    raw, conversation, state, message, tool_event, chat_id,
                    profile_snapshot, checkpoint=checkpoint,
                )
            )
            state["task"] = task
            self._active_requests[request_id] = state

        except BaseException:
            if task is not None:
                task.cancel()
            self._active_requests.pop(request_id, None)
            raise

        if message is None:
            task.cancel()
            self._active_requests.pop(request_id, None)
            return

        try:
            text = await self._wait_for_reply(task, message, state)
        except asyncio.CancelledError:
            if not state["cancelled"]:
                raise
            await self._edit_rich(message, self._build_result_text(state, "cancelled"))
        except AgentError as exc:
            state["error_detail"] = exc.detail
            await self._edit_rich(
                message,
                self._build_result_text(state, "error", str(exc), message=message),
            )
        except Exception as exc:
            await self._edit_rich(
                message,
                self._build_result_text(
                    state,
                    "error",
                    self.strings("err_unexpected", error=str(exc)),
                ),
            )
        else:
            if context_enabled:
                state["context_count"] = await self._context_store.append(
                    chat_id,
                    state["prompt"],
                    text,
                    state.get("exchange_tools") or None,
                    limit_turns=context_size,
                )
                # Snapshot for the history pager: stable even if later requests
                # append to the stored context
                state["history"] = await self._context_store.load(
                    chat_id, limit_turns=context_size
                )
                state["history_pos"] = len(state["history"]) // 2 - 1
            await self._prepare_attachments(state, text)
            await self._edit_rich(
                message, self._build_result_text(state, "done", text, message=message),
                files=state.get("rich_files"),
            )
        finally:
            self._active_requests.pop(request_id, None)
            state.pop("active_messages", None)
            if "checkpoint" not in state:
                state.pop("tool_event", None)
            self._finished_requests[request_id] = state
            while len(self._finished_requests) > 10:
                self._finished_requests.pop(next(iter(self._finished_requests)))
            if not task.done():
                task.cancel()
            # Spent tokens count even when the request failed or was cancelled
            spent = int(state.get("request_tokens") or 0)
            if context_enabled and spent:
                await self._context_store.add_usage(chat_id, spent)
