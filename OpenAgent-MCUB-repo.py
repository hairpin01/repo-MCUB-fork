# name: OpenAgent
# version: 2.0.0
# requires: aiohttp, PyYAML
# scop: inline
# CubKit build info:
# CubKit source sha256: bd11dc64fba928805a49ade6751cb6a7f8be35140aff8092e5ccf2578c23534e
# CubKit payload sha256: a055492452b6c5fe8669ee661a6b476374eb3ad66045f615fe8e938f97f2037d
# CubKit signature: 85eb921baae4c8e893ee1dcfa90bcd9db0f35e53354116b8370c1dae5322e584
# CubKit signature algorithm: sha256(cubkit-sign-v1 + module id + source sha256 + payload sha256)
# CubKit source map:
# - generated line 2467 -> OpenAgentMain.py:1
# - bundled files are extracted from the CubKit payload at import time:
#   - Locales/en.yaml -> en.yaml:1 (lines: 178, sha256: 2a614226c3047c888b718e395c9b702716871279a97662c88fc2784825b2f3ab)
#   - Locales/ru.yaml -> ru.yaml:1 (lines: 178, sha256: bf9d1ce47296c63a638dba21c41036e896aafb8476b9609263dddba6f87534c2)
#   - Locales/uk.yaml -> uk.yaml:1 (lines: 178, sha256: 21de91904ba62c1edd6a62b820e88129c7993666fd11c04df6947cdb0bf20b1e)
#   - OpenAgentLib/Containers/__init__.py -> __init__.py:1 (lines: 42, sha256: e1f7225cc814c9a7266e554915101be0f1dfbe746dadade75cdcb130c89bf0ff)
#   - OpenAgentLib/Containers/droidspaces.py -> droidspaces.py:1 (lines: 76, sha256: 95a86d4b4dd13772bcefc15de078dc07998f82bad036f208db45d357045836dc)
#   - OpenAgentLib/Format/Components/Builtin/__init__.py -> __init__.py:1 (lines: 1, sha256: 9552e38542a51edb7401d54a5ee0bfebf04d901a308b85021bc4e64f8c22ddb9)
#   - OpenAgentLib/Format/Components/Builtin/artifact.py -> artifact.py:1 (lines: 66, sha256: 3721d571aef961d3b48b58ae401eac7b8f3628ba1c2d7fe1c86e737e24b888bc)
#   - OpenAgentLib/Format/Components/Builtin/attachment.py -> attachment.py:1 (lines: 32, sha256: 2f7b89f7b321033d682a6664051a2f94b8118e1d2d7c013e5b0a7c19ca9b1665)
#   - OpenAgentLib/Format/Components/Builtin/form.py -> form.py:1 (lines: 69, sha256: fd3b04d79d8e02b0b6d3a7b103a674f4f75510bc2dc887ea9bca317eede2f65e)
#   - OpenAgentLib/Format/Components/Builtin/inline.py -> inline.py:1 (lines: 55, sha256: ac1484b2c7080f5e81b026dc7974b289080355f01dae0ce133d98dffcdbe1bf8)
#   - OpenAgentLib/Format/Components/Builtin/interactive.py -> interactive.py:1 (lines: 157, sha256: 5f357ff1f9c144eb009a1bf7ec4391229739565313b733d1e04493e3fc831202)
#   - OpenAgentLib/Format/Components/Builtin/mermaid.py -> mermaid.py:1 (lines: 144, sha256: 6148c832a84d028fde298ad5665317d94304562617b3f1bf97be0708cc4e6cbe)
#   - OpenAgentLib/Format/Components/Builtin/svg.py -> svg.py:1 (lines: 18, sha256: c16b2be44eb56fc88a1ccc201aa0576f93dd8188dd6672ba675cbba97e5296af)
#   - OpenAgentLib/Format/Components/__init__.py -> __init__.py:1 (lines: 49, sha256: fe107e61f2a2f4790692b5673f5ffa0a4a7f67f8ba41a99a16ea876fde434d81)
#   - OpenAgentLib/Format/Components/capture.py -> capture.py:1 (lines: 64, sha256: 5546768b0b994eea6ec8e8a79c40c3ff53dd5482ddf74432d894fbd3fc1e1e63)
#   - OpenAgentLib/Format/Components/core.py -> core.py:1 (lines: 62, sha256: a5605872eced885508430a1553e5d7253c546a7c52c05d640977a35bb2cd3c51)
#   - OpenAgentLib/Format/RichBoby.py -> RichBoby.py:1 (lines: 301, sha256: 8af1af316f2488bb70ed91a1277384b254fa19e4d56fca13a835c8d254a9119f)
#   - OpenAgentLib/Format/Svg.py -> Svg.py:1 (lines: 19, sha256: 6651bbb99ef506fdf9bde301aec0d3d81a3b41747b520a5293a0b63638f26f07)
#   - OpenAgentLib/Format/TextRender.py -> TextRender.py:1 (lines: 1157, sha256: b8d5bce0ad7c0e4cd821375e6b1debe05b632e7d0979d8e03b949c2028318b5c)
#   - OpenAgentLib/Skills/__init__.py -> __init__.py:1 (lines: 97, sha256: a5bca7138c48dc480e621c60bc56f3f85ad342a1fc23fb53f763755a9131a969)
#   - OpenAgentLib/Skills/chat_admin.py -> chat_admin.py:1 (lines: 108, sha256: 55664f6b6bb23392eb5a39f66379e56fc479a21299218abb620250bf4f8a5840)
#   - OpenAgentLib/Skills/openagent_editor.py -> openagent_editor.py:1 (lines: 62, sha256: 57a7706550e51ab3ec25632afe9ce016172575b67fe45e413e2ede11ccf802a6)
#   - OpenAgentLib/Tools/Builtin/__init__.py -> __init__.py:1 (lines: 1, sha256: 5384bfdb2df380b6557cc7a71d16891415bccaa87699406e236f752c6415389f)
#   - OpenAgentLib/Tools/Builtin/apply_patch.py -> apply_patch.py:1 (lines: 325, sha256: 75d40dd25c149926f44af79a62ea490b3f8c85862555d905b1e088ab74bf003a)
#   - OpenAgentLib/Tools/Builtin/chat_manager.py -> chat_manager.py:1 (lines: 43, sha256: 740d1e53ed7e86a00ddb87e0d39c2a49e25c0c2cf3950c144b18ded7eba8a1d8)
#   - OpenAgentLib/Tools/Builtin/component_help.py -> component_help.py:1 (lines: 29, sha256: 15c26d27fad781812395f981ebd022e40c4e2a03aab6e39b1c0a599e4fa5b701)
#   - OpenAgentLib/Tools/Builtin/context_manager.py -> context_manager.py:1 (lines: 333, sha256: 828c9684b73a820e8a30dfaa0cd61fc691fac93285e26b5014296f7cb5c0cb70)
#   - OpenAgentLib/Tools/Builtin/diff.py -> diff.py:1 (lines: 37, sha256: 901b8bd3c4b17ee4ac0b9733151784809e85e0fcb873e33f8d8d46ec2e7720d5)
#   - OpenAgentLib/Tools/Builtin/edit.py -> edit.py:1 (lines: 75, sha256: 910eb5e3724c2f4067b16470a329bf65af01950b2d192cbaefe210ba0681af9e)
#   - OpenAgentLib/Tools/Builtin/edit_lines.py -> edit_lines.py:1 (lines: 111, sha256: e9fa6d0c72849ba137edf698e9930b1ea3007257a96a7b7a865a4bcd9dd8ebf1)
#   - OpenAgentLib/Tools/Builtin/get_reply_media.py -> get_reply_media.py:1 (lines: 131, sha256: 878e0f378f5eebba75b60484ee8e332a21b8beac1f6ded1d0aee747482b9f909)
#   - OpenAgentLib/Tools/Builtin/get_reply_message.py -> get_reply_message.py:1 (lines: 113, sha256: e5b5824827934752c27d854300cbc9ed53db86d944aee0d39f7d8bb050c5ee85)
#   - OpenAgentLib/Tools/Builtin/help_tool.py -> help_tool.py:1 (lines: 77, sha256: f77fbb84208280d147f3bf70bda7d4d147cbe767a2d49b549985c1d9b59e33f5)
#   - OpenAgentLib/Tools/Builtin/history_archive.py -> history_archive.py:1 (lines: 94, sha256: e64e03e45e5c6093d669855a803c67108aac4ea8eede6116bb7ffc56076cd1d3)
#   - OpenAgentLib/Tools/Builtin/load_skill.py -> load_skill.py:1 (lines: 71, sha256: 147ea9989a8ba30db017dc06c397c15c639e5fb0769121fdbf441b15b66e2ceb)
#   - OpenAgentLib/Tools/Builtin/python_telegram_exec.py -> python_telegram_exec.py:1 (lines: 144, sha256: 8a57ea4af0c6289d998f5f46d65983810e44cf1a8dc61755d716f621f5ad67a3)
#   - OpenAgentLib/Tools/Builtin/read_file.py -> read_file.py:1 (lines: 37, sha256: 9b6f5a507329c8d397ec6e556a1302370b5c1fd4a15d443bf175f8a65cbc7bb2)
#   - OpenAgentLib/Tools/Builtin/recall.py -> recall.py:1 (lines: 96, sha256: b262bf37cb04cc209fe4c88958f8b388663a749c1c827221d9470919e0f41f0e)
#   - OpenAgentLib/Tools/Builtin/remember.py -> remember.py:1 (lines: 68, sha256: 44ed45e9361f96af6abbfaabddcf35a74a500a3d87c03e51b4fee6ce619adb43)
#   - OpenAgentLib/Tools/Builtin/run_python.py -> run_python.py:1 (lines: 72, sha256: be909bcd0909447e67d93d3f9c82c538920960dbb4d2c602cef05cc945427b8f)
#   - OpenAgentLib/Tools/Builtin/shell.py -> shell.py:1 (lines: 67, sha256: d9e9af93545e8cbcaa0391ba606ac892b68f57e4624faa4ba309f8274b1054b4)
#   - OpenAgentLib/Tools/Builtin/terminal.py -> terminal.py:1 (lines: 46, sha256: 0acd0f1de5cc8abfe13af3b7d61321ea875a544914c7886acd77464e397280db)
#   - OpenAgentLib/Tools/Builtin/terminal_kill.py -> terminal_kill.py:1 (lines: 14, sha256: ceb5a98dddcafab618075852ba2408d10430510291f5e6255f72e8d3b251565b)
#   - OpenAgentLib/Tools/Builtin/terminal_list.py -> terminal_list.py:1 (lines: 13, sha256: 7e7f37a550dc2dbb323853b42f94c44a44c18d54b7cd758a7956896a2ccda800)
#   - OpenAgentLib/Tools/Builtin/tg_get_messages.py -> tg_get_messages.py:1 (lines: 86, sha256: 51a50c60c107b890e1646c7457cc7ac56dc6361ce76d65be654d5d9c5b31ea48)
#   - OpenAgentLib/Tools/Builtin/tg_search_messages.py -> tg_search_messages.py:1 (lines: 106, sha256: 27289605abb5d66ec36260de8eeff7eba068482aab81216c896fa0b6e201d667)
#   - OpenAgentLib/Tools/Builtin/thinking.py -> thinking.py:1 (lines: 78, sha256: f208b9cb11d9688f2d6eeaaf211b95b8e7bc27326c9321df3a6fb88b05e2ec3e)
#   - OpenAgentLib/Tools/Builtin/time_now.py -> time_now.py:1 (lines: 23, sha256: ce0868daf1ec19066eca1177783a39c81b7d63149919ccd44a1428371d0a5876)
#   - OpenAgentLib/Tools/Builtin/todo.py -> todo.py:1 (lines: 92, sha256: 51d0207af233279b475789b02b16bcf58dd2018232a2806afbcd2477db653cce)
#   - OpenAgentLib/Tools/Builtin/web_fetch.py -> web_fetch.py:1 (lines: 102, sha256: 5d7cc612af02b1478536500c7753cbd981918347f84d43b3193cc77f3803e24c)
#   - OpenAgentLib/Tools/Builtin/web_search.py -> web_search.py:1 (lines: 143, sha256: 0a81c4ea17de0a2ad6f960c4df0bbf5ac79c626fae93d245753cb1ae3aa51da3)
#   - OpenAgentLib/Tools/Builtin/write.py -> write.py:1 (lines: 44, sha256: 75144271621ec9248d7ac405298108eab275a8096718a97a559ce487eeab00d4)
#   - OpenAgentLib/Tools/Custom/__init__.py -> __init__.py:1 (lines: 1, sha256: 5384bfdb2df380b6557cc7a71d16891415bccaa87699406e236f752c6415389f)
#   - OpenAgentLib/Tools/Custom/_example.py -> _example.py:1 (lines: 24, sha256: 9cb9290290d317a0028e05cb6f2c654f751817751fc9a4d52a25fc2711f69ed6)
#   - OpenAgentLib/Tools/__init__.py -> __init__.py:1 (lines: 23, sha256: dc1c72a5826c58b4dc905ba3cbd3e46dee8d96895e251b190e3106a74ab85c57)
#   - OpenAgentLib/Tools/checks.py -> checks.py:1 (lines: 142, sha256: deb8f3dd5c89af97614fe671792c58f785a0ab6f34535a7e85dc8009112fd3cc)
#   - OpenAgentLib/Tools/core.py -> core.py:1 (lines: 427, sha256: b097a80c948b082a4854e3653c6b04df7f47ce2846efdc273907679efb5530ac)
#   - OpenAgentLib/Tools/memory_store.py -> memory_store.py:1 (lines: 328, sha256: 4285911938042f1fb89666161fbf8f80d137856ade410b167fd9a6a4c78f3ea1)
#   - OpenAgentLib/Tools/workspace.py -> workspace.py:1 (lines: 103, sha256: f2810d86ac923a938f422b29ee8f4a778543c7ec39e810ce708b96addeda14b2)
#   - OpenAgentLib/archive.py -> archive.py:1 (lines: 248, sha256: ed2489045d06e32cf08e327cc083fdb76380b5fedcf33283ec488d42726c899b)
#   - OpenAgentLib/context.py -> context.py:1 (lines: 434, sha256: bd34d66789b135975957119214f7cd753032bc78551a48fc7268a2eee295f3c5)
#   - OpenAgentLib/emoji.py -> emoji.py:1 (lines: 267, sha256: 9ac4645e62b0e61a3f7e1c6fedc5c3115c075853a93d0ed2e003ab030452fa05)
#   - OpenAgentLib/harness.py -> harness.py:1 (lines: 645, sha256: bdff3ae4990af25e76183e2869e3c1db5841899afdddf8f53fbba5f288144fff)
#   - OpenAgentLib/profiles.py -> profiles.py:1 (lines: 284, sha256: 37cad9e18c330b82283003935cefb0bab7ef5900aa133982e3138edcb74c1187)
#   - OpenAgentLib/providers/__init__.py -> __init__.py:1 (lines: 5, sha256: ab0ca84f83bd391a270d95f8ea007ed9a2265594cad8d2e02b2d9626c9234ff1)
#   - OpenAgentLib/providers/openai.py -> openai.py:1 (lines: 497, sha256: 8513e95f111dec6766040f5382f429a948c37037f387d38c311d0bc03488199e)
#   - OpenAgentLib/providers/responses.py -> responses.py:1 (lines: 119, sha256: 467166deebe4c6da6e222b9284387911f122238cc10f40002075d9b33cfd30c5)
#   - OpenAgentLib/reply_context.py -> reply_context.py:1 (lines: 45, sha256: 3e3fd2b5bdbc6cffe461372da73e6c1c9c48443c10d07acd456d8e2d140b90b1)
#   - OpenAgentLib/review.py -> review.py:1 (lines: 127, sha256: 731a707bad6d4371aad552ba3835bfb04c53f7d31e9a5af7bc3ebd2302f999eb)
#   - OpenAgentLib/session_transfer.py -> session_transfer.py:1 (lines: 66, sha256: c6de47c47f728a79a8164918119bd028e3ced7e144dfdb40fcc7e814c885031a)
#   - OpenAgentLib/vision.py -> vision.py:1 (lines: 50, sha256: 80cfe778b11088b6523e59aa7200761eb99819e45a9aab728a9a62f38ae3961c)
#   - Settings.py -> Settings.py:1 (lines: 334, sha256: d3241bfbddac86a003cd28bfe692d2e14f99a2131e60ffb22bba7b3fa5bf3411)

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
__cubkit_locales__ = {'en': {'usage': 'Usage: {mention} agent [--deep | --direct] <prompt> | {mention} agent models | {mention} agent history | {mention} agent context | {mention} agent reset | {mention} agent profile [profile] | {mention} agent set-prompt [--add] <text/file> | {mention} agent export [session] | {mention} agent import [session]', 'set_prompt_current': '<blockquote>{prompt}</blockquote>', 'set_prompt_saved': 'System prompt replaced.', 'set_prompt_added': 'Text appended to the system prompt.', 'set_prompt_failed': 'Could not read the file or save the system prompt.', 'emoji_title': 'Agent emoji', 'emoji_empty': 'No custom emoji packs are connected.', 'emoji_prompt': 'Add a link like https://t.me/addemoji/PackName or the pack short name.', 'emoji_add': 'Add pack', 'emoji_refresh': 'Refresh', 'emoji_remove': 'Remove', 'emoji_clear': 'Clear all', 'emoji_added': 'Emoji pack added.', 'emoji_refreshed': 'Emoji pack refreshed.', 'emoji_removed': 'Emoji pack removed.', 'emoji_cleared': 'All emoji packs removed.', 'emoji_invalid': 'Invalid emoji pack link or name.', 'emoji_missing': 'Emoji pack not found.', 'emoji_limit': 'Limit reached: up to 8 packs can be connected.', 'emoji_empty_pack': 'The pack has no available custom emoji.', 'emoji_fetch_failed': 'Could not load the emoji pack: {error}', 'emoji_save_failed': 'Could not save the emoji packs.', 'session_export_title': 'Export session', 'session_import_title': 'Import session', 'session_export_prompt': 'Export “{name}” to JSON? The file will be posted in this chat. Attachments are not included.', 'session_import_prompt': 'Append the imported history to “{name}”? Existing messages will be kept.', 'session_need_file': 'Reply to an OpenAgent JSON export up to 8 MB with import, or attach the file to the command.', 'session_missing': 'Session not found.', 'session_expired': 'This menu has expired. Run the command again.', 'session_cancelled': 'Operation cancelled.', 'session_failed': 'Could not transfer the session. Check the file format and size.', 'session_exported': 'Session “{name}” exported.', 'session_imported': 'History appended to “{name}”.', 'thinking_prepare': 'Preparing the request…', 'thinking_sending': 'Sending the request to the provider…', 'thinking_waiting': 'Request sent. Waiting for the provider…', 'thinking_streaming': 'Receiving the answer…', 'writing_svg': 'Writing SVG image', 'thinking_reasoning': 'Receiving reasoning…', 'thoughts_title': 'Thoughts', 'thinking_tool_start': 'Running tool {tool}…', 'thinking_tool_done': 'Processing the result of {tool}…', 'thinking_finalizing': 'Finalizing the answer…', 'quick_reasoning_mode': 'Mode', 'quick_stream': 'Stream', 'quick_context_enabled': 'Context', 'quick_use_tools': 'Tools', 'quick_save_error': 'Could not save this setting.', 'thinking': 'Thinking...', 'todo_title': 'Plan', 'thinking_title': 'Thinking', 'models_title': 'Available models:', 'prompt': 'Prompt', 'tool_calls_title': 'Tool calls', 'tool_info_title': 'Help', 'tool_in': 'In', 'tool_out': 'Out', 'tool_time': 'Time', 'tool_ok': 'OK', 'tool_failed': 'Failed', 'models_empty': 'The provider returned no models.', 'status_done': 'Done', 'status_error': 'Error', 'status_cancelled': 'Cancelled', 'cancelled_body': 'Generation stopped.', 'cancelling': 'Stopping...', 'already_finished': 'This request has already finished.', 'btn_cancel': 'Cancel', 'btn_supplement': 'Add', 'btn_copy_prompt': 'Copy command', 'btn_copy': 'Copy', 'btn_back': 'Back', 'btn_again': 'Again', 'interactive_submit': 'Submit', 'form_required': 'Fill in all text fields (1–256 characters).', 'form_public': 'Input is visible in the chat. No secrets. Up to 256 characters.', 'interactive_expired': 'This button is no longer available.', 'interactive_empty': 'Select at least one item.', 'interactive_reply': 'Answer to “{question}”: {answer}', 'interactive_failed': "Couldn't update the reply. Try again.", 'btn_next': 'Next', 'repeat_empty': 'There is no request to repeat.', 'history_title': 'History', 'context_title': 'Context', 'context_total': 'Estimate', 'context_summary': 'Summary', 'context_user': 'Prompts', 'context_assistant': 'Answers', 'context_tools': 'Tool outputs', 'context_system': 'System prompt', 'context_schemas': 'Tool schemas', 'context_pairs': 'Active pairs', 'context_archive': 'Archived pairs', 'context_compress': 'Compress older', 'context_remove_tools': 'Remove tool outputs', 'context_compressed': 'Context compressed; recent pairs were kept intact.', 'context_tools_removed': 'Saved tool outputs were removed from active context.', 'history_first': 'This is the oldest saved message.', 'history_last': 'This is the latest message.', 'models_first': 'This is the first page of models.', 'models_last': 'This is the last page of models.', 'model_changed': 'Model changed: {model}', 'err_context_no_chat': 'Cannot determine chat id for context.', 'err_no_key': 'API key is not set in the active profile. Open the profile menu with the profile command.', 'err_http': 'Provider error {status}: {detail}', 'err_timeout': 'Request timed out.', 'err_network': 'Network error: {error}', 'err_attachment': '⚠️ Could not attach the file “{name}”.', 'err_bad_reply': 'Provider returned an unexpected response.', 'err_tool_limit': 'Tool call limit exceeded.', 'err_unexpected': 'Unexpected error: {error}', 'error_detail_title': 'Provider error details', 'err_config_save': 'Could not save the config: {error}', 'cfg_api_key': 'API key of the LLM provider', 'cfg_models': 'Comma-separated models for quick switching', 'cfg_model': 'Model name', 'cfg_base_url': 'Provider base URL (OpenAI compatible)', 'cfg_temperature': 'Sampling temperature (0 to 2)', 'cfg_timeout': 'Request timeout in seconds', 'cfg_system_prompt': 'System prompt', 'cfg_context_enabled': 'Keep chat history in context', 'cfg_context_size': 'Message pairs kept in context (0 = unlimited)', 'cfg_use_tools': 'Allow the agent to use tools', 'cfg_container_enabled': 'Use the container for shell, run_python, read_file, write, edit and diff. All except shell require python3. Telegram tools stay on the host.', 'cfg_container_api': 'Container runtime', 'cfg_container_name': 'Exact name of the running container for shell commands', 'cfg_container_user': 'User inside the container; empty keeps the default user', 'cfg_tool_rules': 'Add tool usage rules to the system prompt', 'cfg_context_window': 'Model context window limit in tokens; older history is trimmed before requests when needed (0 = fallback limit of 16000)', 'cfg_stream': 'Stream the answer while it is being generated', 'cfg_compact_mode': 'Hide most extra blocks in progress and result messages', 'context_cleared': 'Context cleared: {count} messages removed.', 'context_empty': 'Context is already empty.', 'review_checking': 'Checking the answer…', 'review_gathering': 'Gathering missing evidence…', 'review_accepted': 'Answer checked against available evidence', 'review_revised': 'Answer revised after verification', 'review_inconclusive': 'Some points could not be verified', 'review_unavailable': 'Answer verification was unavailable', 'reasoning_tokens': 'reasoning', 'err_agent_timeout': 'The agent ran out of time. Some actions may have completed.', 'err_reply_truncated': 'The provider reached its output limit before completing the response.', 'err_filtered_reply': 'The provider filtered the response.', 'cfg_reasoning_mode': 'Final-answer review: direct, auto (tool use and longer answers), or deep (always)', 'cfg_reasoning_profile': 'Provider protocol: auto by API host, off, openai, deepseek, or openrouter', 'cfg_reasoning_effort': 'Provider reasoning effort. Use a level supported by the model.', 'cfg_reasoning_summary': 'OpenAI protocol: off uses Chat Completions; auto, concise or detailed use the Responses API. Support depends on the model.', 'cfg_max_completion_tokens': 'Output token limit per call, including reasoning where applicable (0 = provider default)', 'cfg_agent_timeout': 'Time limit in seconds for one agent run, including tools and review', 'profile_name_label': 'Profile', 'profile_table_setting': 'Setting', 'profile_table_value': 'Value', 'profile_field_api_key': 'API key', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Models', 'profile_field_model': 'Model', 'profile_field_temperature': 'Temperature', 'profile_field_timeout': 'Timeout', 'profile_field_reasoning_profile': 'Protocol', 'profile_field_reasoning_effort': 'Effort', 'profile_field_reasoning_summary': 'Reasoning summary (OpenAI)', 'profile_field_max_completion_tokens': 'Max tokens', 'btn_profile_delete': '🗑 Delete', 'btn_chat_new': 'Create chat', 'btn_chat_delete': 'Delete', 'btn_chat_confirm': 'Delete permanently', 'chat_deleted': 'Chat deleted.', 'btn_profile_new': '➕ New', 'profile_switched': 'Profile switched: {name}', 'profile_missing': 'Profile not found: {name}', 'profile_created': 'Profile created: {name}', 'profile_exists': 'Profile already exists: {name}', 'profile_field_set': '{field} updated', 'err_profile_name': "Invalid profile name (1-32 chars: letters, digits, spaces, '.', '_', '-')", 'err_profile_value': 'Invalid value: {error}', 'err_profile_save': 'Could not save the profile: {error}'}, 'ru': {'usage': 'Использование: {mention} agent [--deep | --direct] <запрос> | {mention} agent models | {mention} agent history | {mention} agent context | {mention} agent reset | {mention} agent profile [профиль] | {mention} agent set-prompt [--add] <текст/файл> | {mention} agent export [сессия] | {mention} agent import [сессия]', 'set_prompt_current': '<blockquote>{prompt}</blockquote>', 'set_prompt_saved': 'Системный промпт заменён.', 'set_prompt_added': 'Текст добавлен в конец системного промпта.', 'set_prompt_failed': 'Не удалось прочитать файл или сохранить системный промпт.', 'emoji_title': 'Эмодзи агента', 'emoji_empty': 'Наборы custom emoji не подключены.', 'emoji_prompt': 'Добавьте ссылку вида https://t.me/addemoji/PackName или короткое имя набора.', 'emoji_add': 'Добавить набор', 'emoji_refresh': 'Обновить', 'emoji_remove': 'Удалить', 'emoji_clear': 'Очистить все', 'emoji_added': 'Набор emoji добавлен.', 'emoji_refreshed': 'Набор emoji обновлён.', 'emoji_removed': 'Набор emoji удалён.', 'emoji_cleared': 'Все наборы emoji удалены.', 'emoji_invalid': 'Неверная ссылка или имя набора emoji.', 'emoji_missing': 'Набор emoji не найден.', 'emoji_limit': 'Достигнут лимит: можно подключить до 8 наборов.', 'emoji_empty_pack': 'В наборе нет доступных custom emoji.', 'emoji_fetch_failed': 'Не удалось загрузить набор emoji: {error}', 'emoji_save_failed': 'Не удалось сохранить наборы emoji.', 'session_export_title': 'Экспорт сессии', 'session_import_title': 'Импорт сессии', 'session_export_prompt': 'Выгрузить историю сессии «{name}» в JSON? Файл появится в этом чате. Вложения не включаются.', 'session_import_prompt': 'Добавить историю из файла в сессию «{name}»? Существующие сообщения сохранятся.', 'session_need_file': 'Ответьте командой import на JSON-файл экспорта OpenAgent размером до 8 МБ или приложите его к команде.', 'session_missing': 'Сессия не найдена.', 'session_expired': 'Меню устарело. Запустите команду снова.', 'session_cancelled': 'Операция отменена.', 'session_failed': 'Не удалось перенести сессию. Проверьте формат и размер файла.', 'session_exported': 'Сессия «{name}» экспортирована.', 'session_imported': 'История добавлена в сессию «{name}».', 'thinking_prepare': 'Готовлю запрос…', 'thinking_sending': 'Отправляю запрос провайдеру…', 'thinking_waiting': 'Запрос отправлен. Жду ответа провайдера…', 'thinking_streaming': 'Получаю текст ответа…', 'writing_svg': 'Рисую SVG-изображение', 'thinking_reasoning': 'Получаю рассуждения…', 'thoughts_title': 'Мысли', 'thinking_tool_start': 'Выполняю инструмент {tool}…', 'thinking_tool_done': 'Обрабатываю результат инструмента {tool}…', 'thinking_finalizing': 'Оформляю ответ…', 'quick_reasoning_mode': 'Режим', 'quick_stream': 'Стрим', 'quick_context_enabled': 'Контекст', 'quick_use_tools': 'Инструменты', 'quick_save_error': 'Не удалось сохранить настройку.', 'thinking': 'Думаю...', 'todo_title': 'План', 'thinking_title': 'Думаю', 'models_title': 'Доступные модели:', 'prompt': 'Промпт', 'tool_calls_title': 'Вызовы инструментов', 'tool_info_title': 'Справка', 'tool_in': 'Вход', 'tool_out': 'Выход', 'tool_time': 'Время', 'tool_ok': 'OK', 'tool_failed': 'Ошибка', 'models_empty': 'Провайдер не вернул ни одной модели.', 'status_done': 'Готово', 'status_error': 'Ошибка', 'status_cancelled': 'Остановлено', 'cancelled_body': 'Генерация остановлена.', 'cancelling': 'Останавливаю...', 'already_finished': 'Этот запрос уже завершён.', 'btn_cancel': 'Отмена', 'btn_supplement': 'Дополнить', 'btn_copy_prompt': 'Скопировать команду', 'btn_copy': 'Скопировать', 'btn_back': 'Назад', 'btn_again': 'Повторить', 'interactive_submit': 'Отправить', 'form_required': 'Заполни все текстовые поля (1–256 символов).', 'form_public': 'Ввод виден в чате. Не вводи секреты. До 256 символов.', 'interactive_expired': 'Эта кнопка больше недоступна.', 'interactive_empty': 'Выберите хотя бы один пункт.', 'interactive_reply': 'Ответ на вопрос «{question}»: {answer}', 'interactive_failed': 'Не удалось обновить ответ. Попробуйте ещё раз.', 'btn_next': 'Вперёд', 'repeat_empty': 'Нет запроса для повтора.', 'history_title': 'История', 'context_title': 'Контекст', 'context_total': 'Оценка', 'context_summary': 'Резюме', 'context_user': 'Запросы', 'context_assistant': 'Ответы', 'context_tools': 'Выводы инструментов', 'context_system': 'Системный промпт', 'context_schemas': 'Схемы инструментов', 'context_pairs': 'Активные пары', 'context_archive': 'Архивные пары', 'context_compress': 'Сжать старое', 'context_remove_tools': 'Убрать tool outputs', 'context_compressed': 'Контекст сжат; свежие пары оставлены целиком.', 'context_tools_removed': 'Сохранённые tool outputs удалены из активного контекста.', 'history_first': 'Это самое старое сохранённое сообщение.', 'history_last': 'Это последнее сообщение.', 'models_first': 'Это первая страница моделей.', 'models_last': 'Это последняя страница моделей.', 'model_changed': 'Модель изменена: {model}', 'err_context_no_chat': 'Не удалось определить chat_id для контекста.', 'err_no_key': 'API ключ не задан в активном профиле. Откройте меню профилей командой profile.', 'err_http': 'Ошибка провайдера {status}: {detail}', 'err_timeout': 'Время ожидания запроса истекло.', 'err_network': 'Ошибка сети: {error}', 'err_attachment': '⚠️ Не удалось прикрепить файл «{name}».', 'err_bad_reply': 'Провайдер вернул неожиданный ответ.', 'err_tool_limit': 'Превышен лимит вызовов инструментов.', 'err_unexpected': 'Неожиданная ошибка: {error}', 'error_detail_title': 'Детали ошибки провайдера', 'err_config_save': 'Не удалось сохранить конфиг: {error}', 'cfg_api_key': 'API ключ провайдера LLM', 'cfg_models': 'Список моделей для быстрого переключения через запятую', 'cfg_model': 'Название модели', 'cfg_base_url': 'Базовый URL провайдера (OpenAI-совместимый)', 'cfg_temperature': 'Температура генерации (от 0 до 2)', 'cfg_timeout': 'Таймаут запроса в секундах', 'cfg_system_prompt': 'Системный промпт', 'cfg_context_enabled': 'Хранить историю чата в контексте', 'cfg_context_size': 'Сколько пар сообщений хранить в контексте (0 = без лимита)', 'cfg_use_tools': 'Разрешить агенту использовать инструменты', 'cfg_container_enabled': 'Запускать shell, run_python и файловые операции read_file, write, edit и diff в контейнере. Кроме shell, им нужен python3. Telegram-инструменты остаются на хосте.', 'cfg_container_api': 'Система управления контейнерами', 'cfg_container_name': 'Точное имя запущенного контейнера для shell', 'cfg_container_user': 'Пользователь внутри контейнера; пустое значение оставляет пользователя по умолчанию', 'cfg_tool_rules': 'Добавлять правила использования инструментов в системный промпт', 'cfg_context_window': 'Лимит окна контекста модели в токенах; перед запросом старая история сокращается при необходимости (0 = резервный лимит 16000)', 'cfg_stream': 'Показывать ответ по мере генерации (стриминг)', 'cfg_compact_mode': 'Скрывать большинство дополнительных блоков в сообщениях о ходе работы и результате', 'context_cleared': 'Контекст очищен: удалено {count} сообщений.', 'context_empty': 'Контекст уже пуст.', 'review_checking': 'Проверяю ответ…', 'review_gathering': 'Уточняю недостающие факты…', 'review_accepted': 'Ответ сверен с доступными данными', 'review_revised': 'Ответ уточнён после проверки', 'review_inconclusive': 'Часть сведений проверить не удалось', 'review_unavailable': 'Проверка ответа недоступна', 'reasoning_tokens': 'рассуждение', 'err_agent_timeout': 'Время работы агента истекло. Часть действий могла выполниться.', 'err_reply_truncated': 'Провайдер исчерпал лимит токенов до завершения ответа.', 'err_filtered_reply': 'Провайдер отфильтровал ответ.', 'cfg_reasoning_mode': 'Проверка ответа: direct, auto (инструменты и длинные ответы) или deep (всегда)', 'cfg_reasoning_profile': 'Протокол провайдера: auto по адресу API, off, openai, deepseek или openrouter', 'cfg_reasoning_effort': 'Глубина рассуждения у провайдера. Выберите уровень, который поддерживает модель.', 'cfg_reasoning_summary': 'Для протокола OpenAI: off — Chat Completions; auto, concise (кратко) или detailed (подробно) — Responses API. Поддержка зависит от модели.', 'cfg_max_completion_tokens': 'Лимит токенов на ответ API, включая рассуждения, если применимо (0 = по умолчанию)', 'cfg_agent_timeout': 'Лимит времени работы агента в секундах, включая инструменты и проверку', 'profile_name_label': 'Профиль', 'profile_table_setting': 'Настройка', 'profile_table_value': 'Значение', 'profile_field_api_key': 'API ключ', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Модели', 'profile_field_model': 'Модель', 'profile_field_temperature': 'Температура', 'profile_field_timeout': 'Таймаут', 'profile_field_reasoning_profile': 'Протокол', 'profile_field_reasoning_effort': 'Усилие', 'profile_field_reasoning_summary': 'Резюме мыслей (OpenAI)', 'profile_field_max_completion_tokens': 'Макс. токенов', 'btn_profile_delete': '🗑 Удалить', 'btn_chat_new': 'Создать чат', 'btn_chat_delete': 'Удалить', 'btn_chat_confirm': 'Удалить навсегда', 'chat_deleted': 'Чат удалён.', 'btn_profile_new': '➕ Новый', 'profile_switched': 'Профиль переключён: {name}', 'profile_missing': 'Профиль не найден: {name}', 'profile_created': 'Профиль создан: {name}', 'profile_exists': 'Профиль уже существует: {name}', 'profile_field_set': '{field} обновлён', 'err_profile_name': 'Недопустимое имя профиля (1–32 символа: буквы, цифры, пробелы, «.», «_», «-»)', 'err_profile_value': 'Недопустимое значение: {error}', 'err_profile_save': 'Не удалось сохранить профиль: {error}'}, 'uk': {'usage': 'Використання: {mention} agent [--deep | --direct] <запит> | {mention} agent models | {mention} agent history | {mention} agent context | {mention} agent reset | {mention} agent profile [профіль] | {mention} agent set-prompt [--add] <текст/файл> | {mention} agent export [сесія] | {mention} agent import [сесія]', 'set_prompt_current': '<blockquote>{prompt}</blockquote>', 'set_prompt_saved': 'Системний промпт замінено.', 'set_prompt_added': 'Текст додано в кінець системного промпту.', 'set_prompt_failed': 'Не вдалося прочитати файл або зберегти системний промпт.', 'emoji_title': 'Емодзі агента', 'emoji_empty': 'Набори custom emoji не підключені.', 'emoji_prompt': 'Додайте посилання на кшталт https://t.me/addemoji/PackName або коротке ім’я набору.', 'emoji_add': 'Додати набір', 'emoji_refresh': 'Оновити', 'emoji_remove': 'Видалити', 'emoji_clear': 'Очистити все', 'emoji_added': 'Набір emoji додано.', 'emoji_refreshed': 'Набір emoji оновлено.', 'emoji_removed': 'Набір emoji видалено.', 'emoji_cleared': 'Усі набори emoji видалено.', 'emoji_invalid': 'Неправильне посилання або ім’я набору emoji.', 'emoji_missing': 'Набір emoji не знайдено.', 'emoji_limit': 'Досягнуто ліміт: можна підключити до 8 наборів.', 'emoji_empty_pack': 'У наборі немає доступних custom emoji.', 'emoji_fetch_failed': 'Не вдалося завантажити набір emoji: {error}', 'emoji_save_failed': 'Не вдалося зберегти набори emoji.', 'session_export_title': 'Експорт сесії', 'session_import_title': 'Імпорт сесії', 'session_export_prompt': 'Експортувати історію сесії «{name}» у JSON? Файл з’явиться в цьому чаті. Вкладення не додаються.', 'session_import_prompt': 'Додати історію з файла до сесії «{name}»? Наявні повідомлення збережуться.', 'session_need_file': 'Відповідайте командою import на JSON-файл експорту OpenAgent до 8 МБ або прикріпіть його до команди.', 'session_missing': 'Сесію не знайдено.', 'session_expired': 'Меню застаріло. Запустіть команду ще раз.', 'session_cancelled': 'Операцію скасовано.', 'session_failed': 'Не вдалося перенести сесію. Перевірте формат і розмір файла.', 'session_exported': 'Сесію «{name}» експортовано.', 'session_imported': 'Історію додано до сесії «{name}».', 'thinking_prepare': 'Готую запит…', 'thinking_sending': 'Надсилаю запит провайдеру…', 'thinking_waiting': 'Запит надіслано. Чекаю на відповідь провайдера…', 'thinking_streaming': 'Отримую текст відповіді…', 'writing_svg': 'Малюю SVG-зображення', 'thinking_reasoning': 'Отримую міркування…', 'thoughts_title': 'Думки', 'thinking_tool_start': 'Виконую інструмент {tool}…', 'thinking_tool_done': 'Обробляю результат інструмента {tool}…', 'thinking_finalizing': 'Оформлюю відповідь…', 'quick_reasoning_mode': 'Режим', 'quick_stream': 'Стрим', 'quick_context_enabled': 'Контекст', 'quick_use_tools': 'Інструменти', 'quick_save_error': 'Не вдалося зберегти налаштування.', 'thinking': 'Думаю...', 'todo_title': 'План', 'thinking_title': 'Думаю', 'models_title': 'Доступні моделі:', 'prompt': 'Промпт', 'tool_calls_title': 'Виклики інструментів', 'tool_info_title': 'Довідка', 'tool_in': 'Вхід', 'tool_out': 'Вихід', 'tool_time': 'Час', 'tool_ok': 'OK', 'tool_failed': 'Помилка', 'models_empty': 'Провайдер не повернув жодної моделі.', 'status_done': 'Готово', 'status_error': 'Помилка', 'status_cancelled': 'Зупинено', 'cancelled_body': 'Генерацію зупинено.', 'cancelling': 'Зупиняю...', 'already_finished': 'Цей запит уже завершено.', 'btn_cancel': 'Скасувати', 'btn_supplement': 'Доповнити', 'btn_copy_prompt': 'Скопіювати команду', 'btn_copy': 'Скопіювати', 'btn_back': 'Назад', 'btn_again': 'Повторити', 'interactive_submit': 'Надіслати', 'form_required': 'Заповни всі текстові поля (1–256 символів).', 'form_public': 'Введений текст видно в чаті. Не вводь секрети. До 256 символів.', 'interactive_expired': 'Ця кнопка більше недоступна.', 'interactive_empty': 'Виберіть хоча б один пункт.', 'interactive_reply': 'Відповідь на запитання «{question}»: {answer}', 'interactive_failed': 'Не вдалося оновити відповідь. Спробуйте ще раз.', 'btn_next': 'Далі', 'repeat_empty': 'Немає запиту для повтору.', 'history_title': 'Історія', 'context_title': 'Контекст', 'context_total': 'Оцінка', 'context_summary': 'Підсумок', 'context_user': 'Запити', 'context_assistant': 'Відповіді', 'context_tools': 'Виводи інструментів', 'context_system': 'Системний промпт', 'context_schemas': 'Схеми інструментів', 'context_pairs': 'Активні пари', 'context_archive': 'Архівні пари', 'context_compress': 'Стиснути старе', 'context_remove_tools': 'Прибрати tool outputs', 'context_compressed': 'Контекст стиснуто; свіжі пари залишено повністю.', 'context_tools_removed': 'Збережені tool outputs прибрано з активного контексту.', 'history_first': 'Це найстаріше збережене повідомлення.', 'history_last': 'Це останнє повідомлення.', 'models_first': 'Це перша сторінка моделей.', 'models_last': 'Це остання сторінка моделей.', 'model_changed': 'Модель змінено: {model}', 'err_context_no_chat': 'Не вдалося визначити chat_id для контексту.', 'err_no_key': 'API ключ не задано в активному профілі. Відкрийте меню профілів командою profile.', 'err_http': 'Помилка провайдера {status}: {detail}', 'err_timeout': 'Час очікування запиту вичерпано.', 'err_network': 'Помилка мережі: {error}', 'err_attachment': '⚠️ Не вдалося прикріпити файл «{name}».', 'err_bad_reply': 'Провайдер повернув неочікувану відповідь.', 'err_tool_limit': 'Перевищено ліміт викликів інструментів.', 'err_unexpected': 'Неочікувана помилка: {error}', 'error_detail_title': 'Деталі помилки провайдера', 'err_config_save': 'Не вдалося зберегти конфіг: {error}', 'cfg_api_key': 'API ключ провайдера LLM', 'cfg_models': 'Список моделей для швидкого перемикання через кому', 'cfg_model': 'Назва моделі', 'cfg_base_url': 'Базовий URL провайдера (сумісний з OpenAI)', 'cfg_temperature': 'Температура генерації (від 0 до 2)', 'cfg_timeout': 'Таймаут запиту в секундах', 'cfg_system_prompt': 'Системний промпт', 'cfg_context_enabled': 'Зберігати історію чату в контексті', 'cfg_context_size': 'Скільки пар повідомлень зберігати в контексті (0 = без ліміту)', 'cfg_use_tools': 'Дозволити агенту використовувати інструменти', 'cfg_container_enabled': 'Використовувати контейнер для shell, run_python, read_file, write, edit і diff. Для всіх, крім shell, потрібен python3. Інструменти Telegram залишаються на хості.', 'cfg_container_api': 'Система керування контейнерами', 'cfg_container_name': 'Точна назва запущеного контейнера для shell', 'cfg_container_user': 'Користувач усередині контейнера; порожнє значення залишає користувача за замовчуванням', 'cfg_tool_rules': 'Додавати правила використання інструментів у системний промпт', 'cfg_context_window': 'Ліміт контекстного вікна моделі в токенах; перед запитом стара історія скорочується за потреби (0 = резервний ліміт 16000)', 'cfg_stream': 'Показувати відповідь під час генерації (стрімінг)', 'cfg_compact_mode': 'Приховувати більшість додаткових блоків у повідомленнях про перебіг роботи та результат', 'context_cleared': 'Контекст очищено: видалено {count} повідомлень.', 'context_empty': 'Контекст уже порожній.', 'review_checking': 'Перевіряю відповідь…', 'review_gathering': 'Уточнюю відсутні факти…', 'review_accepted': 'Відповідь звірено з доступними даними', 'review_revised': 'Відповідь уточнено після перевірки', 'review_inconclusive': 'Деякі відомості перевірити не вдалося', 'review_unavailable': 'Перевірка відповіді недоступна', 'reasoning_tokens': 'міркування', 'err_agent_timeout': 'Час роботи агента вичерпано. Деякі дії могли виконатися.', 'err_reply_truncated': 'Провайдер вичерпав ліміт токенів до завершення відповіді.', 'err_filtered_reply': 'Провайдер відфільтрував відповідь.', 'cfg_reasoning_mode': 'Перевірка відповіді: direct, auto (інструменти й довгі відповіді) або deep (завжди)', 'cfg_reasoning_profile': 'Протокол провайдера: auto за адресою API, off, openai, deepseek або openrouter', 'cfg_reasoning_effort': 'Глибина міркування у провайдера. Оберіть рівень, який підтримує модель.', 'cfg_reasoning_summary': 'Для протоколу OpenAI: off — Chat Completions; auto, concise (стисло) або detailed (докладно) — Responses API. Підтримка залежить від моделі.', 'cfg_max_completion_tokens': 'Ліміт токенів на відповідь API, включно з міркуваннями, якщо застосовно (0 = типове значення)', 'cfg_agent_timeout': 'Ліміт часу роботи агента в секундах, включно з інструментами й перевіркою', 'profile_name_label': 'Профіль', 'profile_table_setting': 'Налаштування', 'profile_table_value': 'Значення', 'profile_field_api_key': 'API ключ', 'profile_field_base_url': 'API URL', 'profile_field_models': 'Моделі', 'profile_field_model': 'Модель', 'profile_field_temperature': 'Температура', 'profile_field_timeout': 'Таймаут', 'profile_field_reasoning_profile': 'Протокол', 'profile_field_reasoning_effort': 'Зусилля', 'profile_field_reasoning_summary': 'Підсумок міркувань (OpenAI)', 'profile_field_max_completion_tokens': 'Макс. токенів', 'btn_profile_delete': '🗑 Видалити', 'btn_chat_new': 'Створити чат', 'btn_chat_delete': 'Видалити', 'btn_chat_confirm': 'Видалити назавжди', 'chat_deleted': 'Чат видалено.', 'btn_profile_new': '➕ Новий', 'profile_switched': 'Профіль перемкнено: {name}', 'profile_missing': 'Профіль не знайдено: {name}', 'profile_created': 'Профіль створено: {name}', 'profile_exists': 'Профіль уже існує: {name}', 'profile_field_set': '{field} оновлено', 'err_profile_name': "Неприпустиме ім'я профілю (1–32 символи: літери, цифри, пробіли, «.», «_», «-»)", 'err_profile_value': 'Неприпустиме значення: {error}', 'err_profile_save': 'Не вдалося зберегти профіль: {error}'}}
__cubkit_metadata__ = {'id': 'openagent', 'name': 'OpenAgent', 'version': '2.0.0', 'author': 'unknown', 'description': '', 'requires': ('aiohttp', 'PyYAML'), 'banner_url': None, 'scop': 'inline'}
__cubkit_bundle_sha256__ = 'a055492452b6c5fe8669ee661a6b476374eb3ad66045f615fe8e938f97f2037d'
__cubkit_bundle_b85__ = """
P)h>@6aWAK2mk;8Apo-{wBc?H0000Y000jF002yHV_|G%b1!9XE_q>XY<*eVZXCxEeb-ks_#z1)SF(*5f$Z3zY1x*o8$`-}FpNd-
OfR>?nd$NL3@Mr+pg#zLAP5lT_LOhP_vi<bPspjNzRm6`0Ku85uIfwm=~Gp`lh^0wkve!S&zshCqjlY_!e=+CACHb|V|w*Fg%>-
RYWzuk+7GVn$Il?#R&QNx8o#GuWBurc>pd-%>qhft+|x1`Z}!PC{Mt4~{TN<;+M@%@Bbg>GLDw~=O~X7OgMBkMZ+bUC*&FX6-
q)vX=PCzxFv?O!Syt09Knb4wbk(@(;^)bY=Cd1Vz5Vn-A)MKHeQ9b~onHIVv?|PbFnyydQ!i$^SO)8!k-v1`n-
1S<bZXof<;xD{c597Ali`V*np$;^2GBK|u_xW2XdZj}F|GTpU5<8a2qwqkERw}01HEfBJ$I^_u*<D9t6o<ZUg^Qm7I#1nFGp;ocj
~XMl~#@IF7WTdsLeR`{?UU6<DxYWXuYKV;3c|xu3Mfc&5^oRenY#_L7cjULFkh-
qI588Kxu=PSMrt{T6bw!PA^ehHAWBQEqW^5G)4F9#>Z)Wibad9k+zkRcrhP&M~#Jx**sY3xM^li-PW|-rEV-
~K9RRVTbv8W%{<jwV7NP<Pk?~2c2k!-
Zft95o1W5>KvVJJrk+su>oA*2cWSk7ml+vLQX<gCecNb{k(9m!D)kEJD^Zhd*Ji9X`;gnXfZV)9(3TknH{3>J0`orG1oFa}d{p>A
FNFgV)*lNcgx0JkJdo6$wENXUZwcz5yLWH@dP7@r`|j=E$cx{ezIgt*I*Ui~%3`nK&EDY{*2;F6uZ52{dR(aEal{S~Ey=;6HQBCe
raDl?Y=ZfaF;(!wr3oEJLdFcr8GWuEzd;M2p<46?;`3=r7bXykjM5oXFKNzvfcl2}0u)|gFrf)rS|rv8nP*?1zi|^La!A0`ysFGb
fzT?~wz@0Vl|g$dk{MzPzgsyrXXH6}Yhug=`9i&#x^e)pyS81?0q|UzMzDj$44Q&~O434e55&encYbYzr-
I%>oooz{pH{ebL#sjI7~I=m%nk%4B7`;002AAHcAHJU37cBRhSD5XKvQ=CCjuR&2ZmtvlHX{{X@Z0Kc`|-{_x4|fvPXB(^ZZt-
#tj4BE^Tdwx#^X*qnN%5>gWtu{z2sAi~nQoN03e%?JHw1<KS@fRnWc~xT~eVB()#pOPzlIHBbfw7u}&V@4D^ok~EC%rt{6{(*ZvV
f})?%xdwC71065mspDBesBY;0?R*ieUAs=4?JC1C4leXlGb*><Yq+)@*!&ln?^o$#d;LF8wz|k`TT&JVgJ*ceM)4!<AHPI#NWPY)
BPJFkvm`1^-thE2`GKCPL!ww_-F*y;bBFwcwxNKWoJf9MEJ*HZmz?~v(Ov1X<a-eu+>z8WCn70)NW-IpJBjaJ@(T?BzgGz0#a_}L
u_!d#Zk;FbjcNKM=V%(f+(iApm|~}+ZMio*q6Wpd7vF`iL=0c?OPYPmmCg#l0|VnUbcP%l7DK0d)Z^qMYQDrH$)eXE(=$m+);fvr
2X~TqxpFlP{k7>LrGYF!6vQP#D;#kW$4$}=rHa=CMH@03rqy`%iCKe=iaIb`jgd#wbVTT<zHdw`sWLLPpz8YT9IsCB71=qrhXxU>
B&qm<(>xL|iF1OA=fNEd6c4%@El}#Gm1Hre{Bm%I=yypA2yx;o3UG+DfQ8~(WNl4Tdv))FcW?jr;jccX=u4fM!QWp5^L|=2wqlI*
6QZzJm)2XtqYcr8BQ}y^Zz}AtU#Qm{0_XiL=2P8@U8`vvu}_v0rp9&WKugM-woL=HPECU>3_(>PeZ&R<Im#lV-
%_UvgVc|iMq;4gJ*AQd!2(&8aLn!8avt=$yA<1NJ(|F0=ysvbC<ukHO1sm+t5hN|vp~n_u{;Y%Wn_&-
L=i36hfF0OQuzjG19`=UL|v)DjhgWH7;8ejHMzx40N23olDFIh#v2lc_$=2TZ5%bhE&IinBV~$IAPYdEXqA#`yT~irkyW=k*@w^E
-fKHh>oISD;?H7YL$$G7#vIFAy{&<xglO+Q`$%4uYd}3&MJkH44k?HvqU|gvc2~v=m4%;R>ng6(X%^~=c9&8|91P@nw4*bx6}8YQ
)xxtu#X4xHHT<Roh4I>;z{eV+jq&8*kKjnF^b(con9vp`joz_nfD>3`-N4-YdS@Ayd2T3xC+ZFsdpm!x{t}#k^IeCy-Kg|^!|hbt
3_}Xoog;%$$dv+bZE!-
7C<*Z>lz^02WiOF2j4lix`j=0zCD(H3__8FjR`71PSy^y0AJa2VT{)fR48D}+T%E?DB3_P=1UL>@>P7<9Emnldf<(fSD3(fmjR_)
2YJxzVw;8Y8aKQw^Zz_bqT=qdrr{V~T@BZ@7|NQ&+Dkmn}MaEWIOdYIrooMmpPH;wLGl9l>E^#Su>s{wfFy){hi{+GKD3%~+uTUz
P=$+gPUAyHj_pHecOL0|Bljc5^R-dr3w&$Fg?XP-
8p%|iCpD%T9w@?9WlJ?W5&r*&esv*;27HRd7r?NrQ)WfwOA&#>{<$(}z5#?>kFd>`VF7lN|dN~bExiFHc*RP(cdt699VP-
+Tf{1rttU#e$l}%i|oa(l3I4RCzb?+gE+GwyBVQym7BRspV_M$0FoimYb!iLIj%KRN&kn*XEMK!vuQZOoPsMsSn2)P7;4BVJ5LNW
K>0BVdKQ-
>v#dH8YDxGOoWTxMgXXlCB@c{~JPGZeFY?Gp&3jkgQwTGJe=Vd|FsH7cL(kgo>0u0K>%Sm9x6E5&MU*XxDi+bCcf(`IuOQYj@pe1
!0i9OQh^t;`8|rUt5nM>fuL2$;<h7!09AW`^mEHi9Ip5peh-1uVrViclRw1-55xk(zcq6XHDFGQj&D*qgiO6U7M%w#W3s-
nCh4D%Qv{0E>?OFg3=9Ye$Y<6K^hy_g>D<F>z(P+FfPZ4=50EU=Si_cVRmJiNx&;G>kCVmgsV2u;x^gBXVxQ+#M5-
Kxz#}TFHeV^$FK~@bSZk4+Frq3dEwsL{CJRmXq9-AwQo>4Z-yVF9j#G8e`r04f(RgJ_9A=pcP+zds+n6f6mzlfhm-
}@tUc~FVekdN-m=0rgDJBZN8hzH=*fVhO{!;+FYM-
6I79bURra72x_WOn4W~!?b14Eo@>YlQT;l;t8gEs3^5l<oYF#9bU@_xR@}&=nQ+|%=j02}XrGMf;Y-
^fP<o9huP!nC+E!e|B^%qp164D5$puecOP7e2t_rIZ3RWf<)7AyUsY^4-
1C~RmE7W*}7Fout27x8)k|+dYVy1$4&k|b=2&6>4bac_YP&`x0I}lG*3#Qm;&hJ3$W=v6&1M_mkNw4%6Dx_Hr%~#VvsSmkhfO$9;
p}XSRr3~L-
JNVV)@IUK2wr*Pz^mi^@_?G5K=WR1M+w#lVq0$rh;9ejJ!>1rtby88>=L=E(#qFMMuJpCPzdcS!xyq0U(da6NFv<h0t`&uHVp?>!
UgIAkskVpQu{Y*|M<L+=Uqv#@Lzp#uHqNu4(59pf#VpMqCFUhKi)wngRmRZdB#!qx9?C^mi0paZm?e3{s}l;NCt<T35gsk+kZ7^O
2~a8L!C+H}Xs^PScv?2_B(s4YU4r@;c*;4o`pvRRgJclD5ajT8z)w#nS5u6Xi}u-
lA(1S=rF&!`6(410+Ju}CF~T11oC&;Tf)9BJM=q+_!)ckia%738!kz>za9O|u2S?N#D-
*IQ5+0=1k!H6HcXE77z;D|Mm%5n<THn(%H}ZYRZl<`cP^5FDfh2BQBV~{r?EK#5*t*>~Py5dD*N)=M!;UWP<_hmQOpL|%>!wrjm|
xznm~s9p0VT*{QhR@A<?lh{GyNunez{1AR`3tV5eonP$DjY8zT~fPRfZFUiit9c6U=Fpg0N^yraM+#9}I13BJd-
30uCFxAj!rYo9U#6&&7OlGWxr}|4BV3h(@s#1#BGfsj^6lv8<eb>xsJQx1L?)iWgdToFv<-
hJN1ig=R_)Lc_L!><>;3Y;O4DHe7hs5<JQS_$dDZ8%tx(Q}2Cn^wEcW?S~QIGP?Q$9ouunt3&0HJsCXjF7D#rlKvgty+7|gp3K;N
_?}h3$<gnv02AJm-TwekO9KQH000080000X0FC4mo4gPJ08%ml01p5F08DRVVQgh{FLHG*d0}mAm0R0x9LEuT*H<+3Bmop9+lUcR
jswFFffFY-
>?ALSu^8_5k`wLjtY>CL(TV_()Wrs6(UP6maAeW4a(OTeELU7}d0PVdf|*~?4<w(Ex^++Y%#e~_ENi>Fy1KgR)T!#xAPE-qoI0I-
ov&m^*)-eF?_@jh=O`OyhuI_>&#9|j-Alu$cTK_EUaCGgcdn&%U;S0V|Aet_rXQ-
;V9_u;%CBeBeC2f*Dlh6rE!|0K1{T94jpF5+k!I9O^_8?{B-
V+p`@J7W?XaWO2cpRhH~<{z!<wle;2ccv_USx9s|9DsSF>@pm#^fj=V9qE+s*dtj-
s#hqZpQf#l|psC7a|Mbz6kpnt7*B!OjidxzQZNG0X(}zc$~AnwLHrM5%uLDvw@!?Y#4&w=M}T>lWVHBapd5Y9C~W`Fggi_~h`{qk
L7-r5wQMVSX<=ob_bDky*y~=FlqJhLu~eWR&gWB9)C)wg<l*!U1k6I)U8{etwcoz5TMGzePKM%b-2J&BiKU1NlRc3?7o-
k%jqfkO>R(RrtvmUE#H56Wnl`--K!8iacfI#1q5*x*Po^Y@}h@A;10+2Bxs_4#)#JPskXsp_!;b(PdU~2xp(>*YkDN9Dq-
D70pn1dPT9Z4aV5d?}E-KWZiDY$3-Du8UyBcP)CK=4odEWf!DyAa4s-
`T1?Y^GI#!bI@{If@g7jh`FDfnr9T8+ZBCDtCljsG9gOk!gM0(^5lzY7tO7{!_7`&%bIrt9w;_5Kaq>eLIiygh$;FIrbeU}TST4*
PZgzAK({j2yybIZDgpTegWUgK`Fy<^d*=$L(V^&SAvisu8uC}#njKg{JNqwGwAN6%i1Q+iwEM0ThyBu^v<IkYU7_I<T!<`iO4A*P
!uX<f9-
wN!8NfP!JYR`LURNDnzTr+jTZfJastq)Fpn6F{{?&F?#9dnA@{wFk9*>~l(;2P8~UG2cOvtCp*`rwgdD0dpEH5Rl$1;AQIXs7(97
dKW`Tc^#%=U@Ti)DyUYHH_1e=dw6RLpqM5_?i)m7<jVO8u+MQHX#;VL)2?9uDj5&$4L=puc`vYvq`arF}_&yHR8~TD`b}fGwy@ql
+Mm!h1Q<rcRe}k=?_<X020@p?jt(?_WgJM@N1R*)8Hm<y&(a;g3dQm`DZ99J5X@-
Lj<K+mEA`hfp?6_FdO1+BkLkV_%8{Vt(>$5>*}=zZFel9V^oZsgTQ!k5IDdi@ZV2qa1~%=4YvOjxd&Y#Zi9oOt9z^YMn%n@)~yDT
0EVbl3e#1AV*=6x@&`nrU6Z2GEy$MVYzoRhb8jDp-
|6e#8<f{+?;XsmoOo<3J;?6a;K!si5i?JC^D!sPJztHnqr3wMj|$FE1p`U6)}cZ{v<HM(;4y1t$svX-
>Ht^%716UbgV!ZvKz4$?7++o4&7jxR9SO0AU=2L-Fu%oWVQM0FQPJr+nV-baI@ZVY3{ZBH;RvUhM0$f9>i}I?;R5Fl951Uxv!O|a
F`WP^-SI?r9hMHmPQsGDc6@xJlFLqXbC8%WhP_L0!4O5d4`~P`enDpB#CBJ?H2T@~e>+PO-
D`<&pj#i21#r<uX_+BJBjYcKExxR!AWTKpSMI{8E10s5%KlE?K|>Tuc*e>G*|4N+8tb4dTWnHUvBtQf3X<&!rS(fO>D5Rs)57lvQ
UDFq`+xq;IRq5K0@P2i3;BlK6t+yFUj3%%wV0#VVCA;K645ytEG(u;f#DAzm#ttFJF?R#>cFXj*g`fHO9VlLb%&G+5yhErud1uK=
9+I864Q!$TKE^8WsB(VI@*&}9cMcrXP;c3{k<w4uAy#&cGv@s^09Rk6E@-
|*5I`2qe0lbRG6)SH5%J}jHs0zm??an6iKLsJ0wL~L-
&Gt3HfiZVkoZJ%p4?|&Yy6etehxcx7%TAr)>Z8GCNB|U`M{~#2ck6+6gQ?JBuSxD=Kb$6R{&ZbT7&b*=46saS7`T`TPeVm1_;e+{
xVOQ$?=aEJ_sI8=RmSbX-~JQB-yVFR8t57?PD?ukEP*$Oh~l7Bw=1Mczbh<hN*GJlFd<4ZE^Gx*hOUGaZTFJHL~^6>$DA{{+<A;?
2Y$wuIU&!-6Fi#FWve@t27rD;-
h>c1?zun+EA1u_01`<J68>$MAHKK|f(}7BqDOg+0iza~kteYniv<WaQ<x>RL<+ve*WgnZ=Mf;UFd#3px-qtz`_!(3CYlQu0{!@tQ
zs%)fEY`$S5X`P8If1N)qAhdh)F`u&dXatDF<n1GV0*l2y!Uv^mABTD;6MY7}Q@wh;-
@YoeRWnKz|Zz&lM(W~(1U?E@^+$4`S`I44}02gu4OhX9qWH2wajGNJ9VmpevfK7l1LT)Hine$1t>0}cQ9#g6V-l;P$J-
hzJ%fEP)ng(#X5iN#kXJ<uxe=y$(o8<pAx@~H7X?{4A`CE2mnk9q<_PtKzavjFO`l@cPS^vlmS^JT5=^nY*5m$~|+<^nf<}%B#vB
&{EX(sXzKDNk#ncHEE!z%FOEd&(O8IJ@E5X9_Jqr?>ibfmNFF=i!f26YoZ1uFB=Kqu7Vdb$q<S<p+CG*)D;sFSJR)bBYs83}2h*$
lK^%XWn|=bz^Hgzrg6^dRBzr4f^aU;)R2Bj_M?`#IxMpy7G8$ur1BjANovr3vZOaW2n;sFy5f$16F`&WO@LqV*QVDxs4ZO$Oa=5H
Fh~yOZC=h%Uw<N5&;qhH23Z2S7*x=z6JlRqhO%VDA&5fQvsdp;*0^lT>$~-%)f{G#7O@NSG7cq}=f$8})-
QrbVBl7ZP3`ny4LORqh-%ZZ3x0i258xZk{-
~3HTNRU*{wIWEzU53Yxk`=9W=ms>jU3Xa)YLAXoMWX;PJ5%Wp8`X~T>7e<R^eg_1=s8JU)nBHzGtLAX0xx<9w6^~kAqAt{IfTs2G
WDlWX?@7BJiQ@iKu?KyrMt|he@3J)@*%slpN=ojClj{Vs!)2XO6qC0^rnX0W7Qg)jV?wHlWElPSx={Pb?w^hplZ((#7Tw<K<7D7(
a0C@2WOKLP1gWiHEwPgZzKDZP$g)lyu;C$>=#j&Nxy$A)Q$3x>0kuV`c<c>JM5w<LD)m<TO0irKygq1hmeM^}(j<7FE%y>3x=lgz
fpxl=dN^}S-d(5I4fDfdp;Lk*0D0frj`9*ZXE_aEh)mDz`Ds#7MV78V{A$^G5kegcCD)dxwLxm5-Os$0Q2EO*F@ge5X=~5J5Dr-
Z9IvB(4EyC;|O@rp5(5h$OeD~kUhC22IW5O(e_>uR9;T8TUc0OnodA5csmss-HJE=f%kuAkU$j)s?c#|{%7KHo(@7wl+6>%ee*PE
gn90SxMb^sZ+ubZjO<GwBweV~iAq;J3|Zty+2r4kkS+!`wuPHG*(Mol|hpjz-}RDm2I=%Y^@rJC)9M$ivyW2DX_-
+ue|yodor>MV3En7UU&2OFGQ*f)?0^hp6$WB1jFTbQ?HV8?hb_A%G6#<ZIjwA#MJdbJWyoe!X>9>g^J9?fPJysQ57-
rMzOJ421kx6aX7M$|#$SA+vxcb4S>8R!F}O9$Me`kv^3>HeXrD2X4_in0l=^9)rt7q}z(vJqCq@%N+(*3)Y><ZNVU^%_CSFu%zHn
4Ne<%yUQzEUIZt{LA;1QkR{%{;+uTbZ~a;%S^(Lbx|7OlldOs_Yk|0<#e{I%3fNxgF16T{R%4patj-|*-
)(LwNJjoyQb>n6C=~UZDO}>Qhm*rGuQWB%;BJJ)3IwZ+cw59ClOG}b~-aE9`qXh<#aLXQ9IUjU~LgLb(_U718ZUG%g-
q6^1&av6{fhh6}H<YlkAFHVLtjsE_Q5oM$0I|NooQr*5Z{}^+(;&3vtjrSAR;&!_4CbmpD`^(GAR&?EsKb_O>B{kk=yRBvjQM`O~
B<5i<hE0ls`Qc{1;WJ7Q{fn;O<;B^$&cgOs;0CB$a=`VCnb@oOQveXaD1%03iKnLi-l-
!|OLqqF%2S6LNbqs_R`QgjJ8ep_NdaE_8!Jm~1ee@@ybIF$TK9RYqos&Q&#{$tXaK+21Q#ZuU7MN6p8KZ?{jr5b%$!@fL3rp;DqH
nG6`=EWifZ2MqG?{S7$Q#N(Mh#$F#SPa1(hE(K{!yfUiF+14eP97;LPr(c#oLht`%aIEz@Y1UnE?f{$DH^+*q&T9=dVv;}Ztz9Ql
h?Qw`6czyE-?1wtg&pjA2d_jTYiMca`z}&9&(9DQTS!W>1MI>$}=;p*(Y_2D=xhf;-
sk(`;3*e*{2KxlbRm8TOT@~2$V}b`Cx_inez%S*zRgG8uZd@H3`5e@N9pgQbkG^P+||3oQn13P%lBzpqr+P?Y@lFbo6D#LXa-
%Se85{zq)OnDx9toL7_af-r&k0Uw7pM&8F_BrkQGdfva48!BhBbRQeDAJwQ3Um2glb;vY#x;F?wO9(AcqfmSdW+-
}d26ZXKM&CVc^4#9t<`+vvO;M+F&dNS-
|L77cj$%9^S8MrHEz>>kag7F^0YFczC$ULZ|(IwqObgO%RqHkre+`vcW`eMiTTj%Sga+#wX1Cab(iKK~Xu|JVV_~PY?Z6VL+s0bA
&jTAC_GmuNKDN}G`=C4O+Jr`LV^rOf`66kidi*)H2Q8ou^kZOp!6H6pCgnZK{JbT1CxOEYtPW4Ueq<frG{2Akn3I=HeB=#8oKwiC
1@FsmID<oe(Yo7k;+sHHAp9ZsUTLxDsC55upOAI%qPdKWaeU9~F42EK!h#&Zpf=XsaMeR2H2S|Mo&d}zG)|ZSj_<Ia~rQ@;=y4{Z
WHS-I6C<Qm0FdwRYDpklTYgEIJNy@$FHDhY9(w!Opj%}5{xuI|*Q0DbN@rwzk7@JG;JC$p68mC_hv+xaPzR-AU4h^E7UH?+OxfrD
CO~^kTjXmq+BAIapzbkD52*Dk3hNbW8oa;-
egAK!^Dfgq%rO%So_jJ++VLCzUOVheI4!PEjyko2gfA9`R&s<dI1y?9LvUUYlIMkyYP=}u5^7VV4?Q9%#eKXicUva-oIS>#6y`=J
}r)uK66_9fH(TMSi1)hXi)%vcY{t2Pyr2>4UIwfI5thxb+%~kVe(WXLJH<MCC^hTo7wD{!CeK1Dk_UB#>Is?r`kjH?FdF@blTE}!
2%CnqO9j8HkUY=1j8y;j%onJGl)PO9{d6DY9vgVi~y*%$lK<xN61?W7chqC=Td)7w1^IW2^RUsYRUDMAvTQSse;q`!+&dO{ly7+0
y$N(ej6wmg*&9CmM@|UpmJc_N^o?enBJp}!>d3B&pf-}nsJ5~-gyW(zT3V-$Gq!Nh6LSoA>pVjiWuI^D-
$7c`!hD}Uq4;98rmcq2T=wy2nIhFPmik?&4)GXFJpRARZmp@vou5H3ir*&HsgWh2ZSzV^Dgh`sztYQXDpA0!46CzYrg|L$V9Dtmw
^p|UukBpg_xF}=Vp;Voiuj%BW#MJTbKRu8~=vQ9$--RKg(-Y?&-
o}igZw_u?ew;Bdw?&Z+e}DSJ?9+Yxqrrcid%Azt*UQ4xv5J){_)@#udcx1^w0i%-
!V&p@P)h>@6aWAK2mk;8Apjoe3mCr;0006r000jF002yHV_|G%b1!vkE_q>XY?WJEZyU!Ie)q2!_@y==%T9_0g`B1c@=&C8lOSpO
5(LC*Ih3{{cbVO#WW^Pri)}f8AtjAMp}AObQX~&~p()9vD3JpE3&_9VKhXY!p3BVa%<fWl9va)+IcLtC%Xcm_Z6)4<oD-MF{~Gtl
gYjsxKJHI8CY$5VcsL$TcIU*Mh78jn3fBaz3{&yZwQE%=o8q4W{u0E}Pd^r~k9$CH4y2oJz=u3ZBdW@JQu1LjNYW@?E&1X{VJdH@
C0}Bh$g<y?aa0THQhYQ%heM1ecPH)f>Ez+ZB};+9HCWzg(rLVE6;1$0J{}M7=+`HA;V>uT)3T$;+s!BjvdPBy7#6oDyJZ^$jl!zS
mtfZl?^^L&aSZD~@2}6-
BY)|WR+P#&?(o;O*RNYYI&_J*EURd($I42_<1?^Re|#eN)bP*q$)+H4oPh#{uwpnK%{pA*z|7?bePl5{0@@=o`bdns0)8gq$^FSg
0jIEc8;uWfk+t7s%iW;nfgxyz@5aZ#jyRu!O*SUGig2=x&NA-6|N25JT)-
bskarLMIEH1%<3nDsap8GkciD*k5meG3t&=x@1t0K0y-6FH9-<m>JH1eXn5!%xZHaC#{1$j)L(mF=r^ij&z-
0iAv;z_&leXE64~tCpl=4ncLLkDEf{>>=h>%$ab^3q;>l75en5NBS?)vp~wjr;hL6GJ3_dI{;9j_scA~+&PKsEr*Ak5kG^?xgdEH
~+%1p+pfG^99Q2M)Nd7sav$5wwU4ACWP;WQczDy%8-NL}0@?3;eqDVj?FSqE-
65R~Oyg5=Og#l0Ylga<$o<R8uHMO3+i|&9<!NG+iUTOGDx_&5szGmMY;4FCY%WWv?D+&n6e_&|&}@<uFCtvnk7M#~T{{jUY*aaG~
@-
#J)$wCm@_FSUqS2+7&U%z~hILEieoC&?#;WoHpkKMa5J0M%T5K3Bfkv_qK%Xad*}Uno1LVl(gq8Bl&=RXR=3J&@U!ipbm)E$vr2u
48NL8{lyo6MUNER;phd?`#HB}mXM`n97pk*W{p7kLe4J66#ale4Ga>66^4BqUjR4B*y|9?2IluO3QhqT#eIaT3)ZV0GEi~009AH1
ShgwVNb8dwi<fxz%bgIwW9`|g0MGjK2k*Y~M=}17hSnZ=ABX$oA?u(k5a1C;fdIS!b^w4A5c&i1V0JTwV8<qO!DAGQ*}{Pfs8}ZS
xMwgQT@k&m^c)~R!~sb?L?1gx7$Cnz<Uh@%%Z&LH-
M%1PC}p*R<pBX3amaWX;2scL3|#c!9i7H0UQnIavP5<4T1ULwl;N9{`*jR`JO0AJI06NfR}@d@7>bZpfse|hM+)i9-
hE4Q3lbhH4ed+?1Iw8L1#;g~*4m*+;=+!kfG_|%?_<>l3d3MkQdx4KPke@H2T`tPvG={umvt3ek3b8k`VP2~a>xO0MTp(W3HE}@K
-q9e2UUq*of)J(P@lUP_+&A#2gWPH4n$R3P)X1uv|G14tPse$h|>DBBFD9C=^@xHn8$tBubnb#s#^oEbTJ5*z^)K4vIz+Zd3}kA9
<0H};&S@=`cKy4M21x>KOE^)<B;gmsH>d=6OGGf#S2o!XFnqw5=)3wmA%kIenx%p29!0rZtS4P6m}bTa#E+U^crfvM{q<8hBG>7R
&^Iyw~5P2Orlnj<pp-
<4rQzz@xkB!bPWzYf;_NJsX>8(wJ~g)L}BU1>?5%CmNGC<DygH^!eW|a$h`+^&Oix$i*p)9bvTz7r&jMoDR&1m{g5JRod~J&6nBt
f&D9GrsYapXFnU6Id;-
VYMK0*+J>USP1sBStjKL;ltZP9Ch03Sq=sHeVbww)@^(U>sU&@qL!L|*_zeiX_&FLj<PzoWfRQ*ZyZ50`M^D5H6Ce0W_>y@oUk_H
maj>VJp&32f~DZl@!T#j+^K&MW&uoZZjWx=^;XYor^jWVkra1hw$avcK5E??r#*7{^uKA5q%4LQalZ0_=<EIA%z-3#svj^KNBn-l
xgDgC!!YI>~A6m1aJB1Z^i;Q@9$Y6WM$d-
%KhEoy1+b$(8R2C?}WQCu&@lJDKWsDEWBen5vn45F=+I!t$UkcS4{R?)9$u_2mAfP0~u0CE5)ZJi<Nre4}gOq>u%68Xq{Gro}%M}
2nE)jrv#uRG(*m(177d{kZKEjR^bIgJ9*qM9{i8b$SYj9v03uMRO%UByTYbYt@qP@mXH4OCA#lXqAjlLuyl`BW!b&Q+9DvpSF$B&
}w%E*m^cAj7k2hq`AYE>UyUs>>b|R$&>kV~R>Q?Pp|D*7JgS)d^rK!V?_v&)$N^-
gZEKxT%IpL>2%##Gao95Yb6%UNtS>*@=f2)}pupPy_&=>KM*b>TJ|&V!k)1!Y<FA1pq3pyz+eg%U6H*8jTL%WL^3lBIfF>V%}`c*
8`se0CcaaC>$*~Nr^f^H5IWcWQ9V=_J~I$NCF6i;=^|^g(%y8*42SksQrXMHlR-
T9E~lo!6Ed2fO`!|M7yu*<az0+L+BtpR5jh?9?e^jqoB|NKgG1Y1xyAsJ+aw9JyKsSDU&hPQwd<)*R;4$*?iKH2~EJBokBC_g~^J
<Zp>zUaqXvjd^1bPZ4NqptV)e1AURj;Zh4B%7eeykP{2B&efbg`M|!C}@G)(wIS3TGu-Pe>pvGruvZ5xGRv%{-
d{ArXd}qEFvYlBGrCy!0@qHSu5k%>)NvqNDVg;Ib;0*%$(Rh%pfs7eDB^w5c{^&t%3V6prkT+f17DJ_6^pY;S!v*QZ$hVrLvhm{4
qebB_%7&M4m2i)izsyEWFNlfgbM#G;QMG;@gc0k&vA-Dbr0R2EhZ$_zQXil%hT>gSEO-Dl9>ETSdm@}%>GeEU%2ahgH4fF8M1vm$
WY1<RO^UmeRy{%u%Jjygn+OePou`(_?2|ZfQ+YtA${{z<kXv$=v}a)ZSrg2oN=H!Lg>tz}ynEQ78ZGN~bl^(vgh36Ald4q4Rn|$?
R5DQYTq#VtFShL#-
@0e99a$F;dlylwa>EtsT;<V@$Rd@a&8jRg5oZjh?!No7JSzU87cS_ITbC~n1vjI*Y{1JDT#aL@I5xF%7$JE&4H+>7QLAspbhx?_R
1IjASqwJ-#!C`0<<0lr7JAfYh6f#I;O{yD&V!tL6q*WgO-Wv)CMIWky5Ov(3xwP(MP1J*$#DE#DA-C{NpXj(xHV8-
Ri=<bl=iSpRTV5%s%W`w*xPC8av+cCWt;e(X9H+dluTEmc&S99Gc#6d+e1d6@zT`u7gg!?{Oj-
k+us#a?>o%!M_JGelANIcvYq#;Sqd(xp9`fk`d04bbksruRcgZm-i(XQNCo8jOhb+t7_;xGE`-
cF4Zjuh7Np;%^iz}O3pVNS35<qarABduZEQC)$Li9g?UMFO-Ni&!Em)w&@ugcv4kGm6LrW;Xwovh!L1`S7dF!oPe`O+u7EYMw1pJ
W8bLgQ17|@FA%z?RFQ?i|r{tXyytDk!+zOYm`n`NbV*TE^u{;+7?gO0lu)4DHc9o1VP#)t3UDnHE?E<>m^SGm5&qt3UlGE*oDno!
}TEgoV0Kr-urAP%#T4d1_69o4?L!fq*U@R;mX%`OY-
A4n1`)wcAFW){b~;NBv9=}hi1Iaeu8uk(Up1&B&U7W=w>2Fc5(?%WA%2@Q2N{I*@bN${yueH0h;%6TzqmS#838+i#zcM?}_h(8Ei
i#}ljce17Q=?q!+XgEr(h%U3u)u=*8=LrA`X5TxM&uH{fq3M&ct;GC`0+*e2mJ{|39SzVe*XuJPZiSWRYPuMO@ONmXX?#B;a2^PM
$ZC+{#J3vMYSeB~BBZWxa&JZ`xINR%Xr8-
CzoD*%f;s;dNJ~dg;%~Ap7h<nrS7g?`2e(4hSdkrO^LhZx$on7O0P`@`&QAq3;LUweub3n_DzKF!935t{-
cxgY1>yNR&Tw{AoZmvX7hh*KQ})^xct@bHhuTL3;}ZTiS<&l!%g8+z7cR$kKGy2o6Sjls&D4R^BL;GtZChtJY$U9}OcuB5(m3}KU
ly`|S(mdkxGsO+GBu;&71|4)9k^k>5`@)g1x5KL%b&S`&5VN~KVUmrKuySokuo5K0j}N5a>0?^dV>gA>(X)IX_xO{_~ihoZnBrTZ
BJ!jn%f>jF!UKhIIYl5U47K74tV9Y8#it!NXdr32P9~RhGRzUr56N<^aPn3rMW=qzpZNJ!>d}eji%?PW)4kl7{;6nBxX#adZdThJ
>@1Dpi5WKI9W%5wQ;BQ6}Xg)oM|3+I239;KVme*$$N1|Z*_y&JA-
^Hs9wK(rkjHNa|3b5k6K~6HYGV&Eufid6uM0{ShS<DP3_91SS|;01v(Dt>p8f4v9>$?hCtCSc<G{y74eVcciY$o7(y%?(A#lDcUQ
L-HV4o5WmA=jC3B`8i=qqCUg1dr4HH!V(r3I>obiuj8e?v~2|#sw&0|OV_K~+9SUiIe6z<nsiJCWHO}dMoBrNNwOpxbe9xUWbP{X
|yddpDqV%{tmgPV}T%~<I;5E<&Ln>1RIA>m@lJ(ucV@V2_xMLAw>Kb<P;o`kK6BMN4MvqOY<gSmucH2k2h9XF>Ar;<XB_dVqXCB2
TjVb?~a3?;eUJmP0#?ihW@H9<~!N(3k;QV9`yVYkI3>M5a05?z+1tieLmD&C*Hj78@JzoncJUMr0N5=*Ns!94>Cd6;>h#pbGhazI
ZsuPBW?#iV^TFP`ei&B>KYNBF#<q#2lF$vA`HydH<$8`RrFTQno0S`GdKy@40Z(DsRxOIjTKJqACMab5~pt3`Z^`X%+5Pw1AVQ+h
!w%v8b^4gBztJMpH6OAMDY0v%K*Z`4wD54>k*-
=YDnp{yz}&s|07haYdx;qk@u^*!;{qL+%dAam6v&cl<Nq_!D+(CPy)ak8U+5OBaUS4z`yFxe3?=hrtwT!LKRmq`<t$pm$cPa*7su
uJt+0(r_0e3WzKZ_}t-^lnpbWeF{;_-1N&O}YCg!-
JyrD>9ANCALG5W>Y}o8)eT?M(U*ql5!=2Qz$j%DAbS2i3`|eNxseZWETQip?xenMfr6*XP%Q{x)|Yo@Ff*gRIgV6)444_u%=@VFP
lXvVtyr&X=**{D7m)IQ!IP+mgGLw(N4Cm7RY*a%HSfu%9;z{vJc<Cm0yv~GP2obyL3@*{+VC%GSh+r&6JTqe%;Fe+jN=?hW4q~!L
H%7sL@hv$X(bJ+#dqviW!>Zlr}9Czon{aV>TCwe95JGfWl>p=ltKn{uiS7V3%%jaaJ746@B;7&8}nB6vJ9)7+%1OW@~YyWRY%3P0
E2_&A3)|jj>rMcxT;Xv9!-0eTDN>HKWQDm#hS-zi8DAI<D-g*}xjP(|k3fw;t5x$jctp73qEOfwXLUf-_d{6jFIRNYbQ)lB;zdvt
e2)lCrx1Q~>oI`o~(~T{PD<HUjA>ERUeoOFv2({FwYVSx#eFcKG7_x34-E*W>;i)n3?OASb}_`(X0B{C9IJi?0gd-_L%TeRhg}RQ
Qi;&rYwpq8a>}CR-l%bE9|T3cqH)>-
@h$EQbFFP)h>@6aWAK2mk;8ApnXKVXnCW002$|001KZ002*LWo|)dWo~p#X<{!!Z*Fv9X>Mh5b1z?CX>MtBUtcb8dBs!9Zrm^oyz
46npX|c*2N>7@izEed*#=45%OWronQjHxl&c5QMUsCnB|kR1>80qQI@l7$8InV)vu1#%>4Fayn+EhS8tXw4885vy<b>#=k3Wo>zA
yJ%I+Sp0jW^2lvq#lhqgyvhg>Lb?I+`vGd8rAl5JL6RIan?E!c^1(cp=Hh9@`ooO=OQI=?<iz#SZWnsyx}^a@cnzC^HO_7~s6+)6
=wr7uXp>*rZ<xA4;~inwa<CImeUh#8|+`3-Dp=aj(focl%I7RaNInXzENJV<$wbmEWh(tjhurm!EfEwl}-
$yJmZPbI)O(vo{K5^&iD~UDdhLE~&6yP1<BxwliGtYy|D12B<u?&>0K<2Z9RLB6+a*GobSoW5iowIhRkeclh6>U1M3P9l~88uLr!
g*4R8-3r~54IE=B{cGe{;{;Dbe8cM_n%A)kxtm;o<$x+YpkQ{K{p3HCw!EpnVavN@;NEx1WR(HUUZUr6_Mt+<0ejf5-
fpG!}stHbq?!4-
6vJZ33UG|k+7~?DDfjG_+!)kbD#@B4(pTnOL@7duYkL6CKZQ`d8zX4E70|XQR000O8001EXMf7Q|w*vqG<Ou)(CIA2cPjF>!L1$%
dbWCYtFGFu`bYW?3WpZ;bWO8q5WOHy~V`XzLaCxm(O>f&c5WV|X5IhueA<KI#40wT}HWq1(B&gF~vVlNLl*5!Jwftxtc>UjZhWeI
W^s+iw6gBha&Ew2ih0zC+riFLj@H8djP-
^1{Q%XDLgjRMkY4+@!%7ktnU#wQmTH9u2pCv!G4`Q#FoJ=OGuXi`A?fu73>n&LlI?tJ7bEz{X=PRQ{ZcCPNJKqU4&%0*|o|$CUlA
h5gtsE1Io5h5{MJZh$dFCA_nLZqt$}JI!FrwIj=frrWgxdE3z^+C}z<Cl-xMDjA=1cNmJg@e0UVtz{374i(*ul$kS;PT+L98<|@f
N7y5)-
2_;eidpHM_m!1I(1n{v@|r@x=f&K~ONq+wcX3fERchzUX4X>+YfAAC9Za0#q1h@Sd5yKXB!2oriU~Pz$nqb0E>bfggb4tt0JxDfy
#N4$aL|$6pi#>ZO;4Hr+#F9W&0p3ilk*8J%`+co`-
vC*PU$d~J+25#4gAHS&{5k#}d623R=RyOOJqdms)0oP)EqblL*eC6GdL7T7<IREkMKXEQ`vo?3cm`qa;(ReVUZkDRa)NaPWMp=Aw
*%X5zmf}yBH*r3kv$bSV2n8E8ZD@Z7GSMs8TiXPwhz556H)OnUhL&c*M?3IbOg_F#1=6GuTuC_=~q-
a2nT2JHQ&MX`4)D(uBf&Q`y)x}8eZ|>JuRUuqL4P5b9t-
s%X+iWiIwRgV?aAC`hxn{e4SlxYl7+XW3ri#C&7EECHEpZ%lHl47}ybX^M7?mFSB5k#90-
;7;i3|jfLgpPxAz(bp5fTX0xEc;qS!FussMcluTxHTSvdIr2Wx0<UxKiYCJ(H8|&0k+`Hk;{%D?etubmYGB*=YU4m!UDQM=4=EU%
VI!fDh4h(rL$!4pgcXOLC6+Mbx`u_5tT7#<ELlcqw6A_u8OR<C-
`yZT^S@?s)VK%eoqUb<x&yFMF+4!<h&D^#6>+IvC7ABg*Kvv#)7&IBtF@-P>@SAlGaC2doO3<>XY&hkv|=S_9+hnY?>PPPNsUj-
{;5DGaahA3@;<jsQjw{@UlTmeBNVqu0${*YQYfp$Z)#T2LkznR^Tp>)i{_Twj~s7sQBDiU%6k#nJXsk0J)CIHLPdpB}_Dp}%_N#G
#hDp#5(GL?s0i_z@8CqriiM!aDU3&(p=<>QoUs56aSdiByqKA~nlxR9Q{O#UQLuFk@84qsl7|D*d)9E|^xdfU8i||K#WG-
R)(oR6!>H0Z>Z=1QY-O00;m803iUu0%*uZ0000<0000o0000_aAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBV7X>MtBUtcb8c~eqSaw^SB$w^I7C`v8JsZ>bL&n?K$OU)}O)>H5VGK)%z6%vb56;dk-
ax#-MOBB-bixiwole~e<B(Tn6JtZY2E&xzV0|XQR000O8001EXz*ufSJp=#%kqH0*G5`PoPjF>!L1$%dbWCYtFGg>2ZDDjTLvL+x
Z*FC7baO94b!lvLX>KoJa&&2CVPkYIaCwzh+iu)85PjEIO!-ht!CJNhHwYHi7Vc&jap6nguG=CP7_2n%vX)4NqI^l3fA0)+@yd-
2bYCoSE}S`Y&d5TDi`8=bHDo4jO4P0fsWW(g^bRU({>GFJN|_-
TUED)%O$mi^Xk`HwD>`y`=VBp55U8>;)<L6HYBJ2ElY#eF20GI(_YUi$v-bFls&Z9eZ=)M8-z=8LhpWY#3A|U;l8iy?8po-zgXf`
hGF@}66F67tdT!`k(`yi%9R7K^JUU+d1_`{{4}u`W94^x}rq`F1bn8&d5~ol*JAoGy&{#Xnrtp_B1w|}nQDX$#GdQJu(*WpKNlOS
Mz=3gHQSYJH5s|m4976xVKW$u>&jVPX4t;C{KP0d>xEbqBJ{@WXDin>&w_l4Wf*HKr-
`#YT`aa~uoQdE4U!~!zh{Xg%9E)%LF=fl@TSYyF0=$tk<{Lq6Igit)Y})$xar)wCaWMO5i_bSk7^l+Vm9gX)wKvaG&OXoSYR>NCx
t%t1G#xImQq>5*%c8-BwZ?|xLf0}!Nc({S6M$n0&~8>e4MQSXIUUV<n4KR{$EEhV%@K28{7{g^x+xq@unTDIwP|en-wA9)_!QmXy
JOc_-
C6r`JB|FmYKb>I)S*y@oDcTkAo1+*mUOL(%%YC?bRhO~@GkBus)Y&YZ_j!K1JeTbwqNZ7Q9$LAMBP#N8Q>nv<_S2T#f;}$6AI`)5
E7rrM2}rarYzNFta{SJm)&iGu)TqpcT4nR2GK#Sj7~NeM+B1gmnG<K@Byh-1a3X?%Zm9r0{Fr4aocTBtLkKB8;nM-
*LY9$Zi+=4TgpOxAxfPt=Ts<Xh)6><=BCKPaXbmqFWdyaQmPMA^~sm2sK2$eTqkN0gCzxq<Pb4&yd_D1me99RGO}?!6y!l?PId1a
KzGZ+-}+-
Wol%zW6KigCUZ~V5eKl~3JL_3A0L=+wnPtA*k!hodxT!L3sVijc*9|YewKOAQMEEecXVqFGUWdEUca?g0zB*bS&Q}EV=zGyFZ_#U
l#x<;;i8pO+!$EKLq)x;di^9a!y_i*2Q3~;v4@7jZ(>u-
}wMhLD*cxH{agAZCO?*KJOQ;Ij&C3hNe>b|1YihLfW1{^JIdzUTG10)=)yXknoyv-
a5e@nNSTkIeOzA6G18W2A4Q4T{*0gU6Q}gJCR-C+Ix4~<xZMP(J6JaGOEQo@4=V!kzo&>F<0b|xZK0ww}q(v;l(g-
GYDP1Dyt1o7cL9K1NQxX&&*Eo(hz&zOLvd#KdH_;{S$8g5~nT)qvyE;gjpBtn$3+aecEoDg&waRcn?i6p(l24A7QHH{#1b@q9IFW
a%Y)bfP@8$09t`{GrM@tY>(9i{`ijX0O_v#oUdSy*h@z&ynlk{wiX$ljln><%{iHI2(hW%eqO9KQH000080000X0K5`OfCB;m0Bi
&R05kvq08embZb4^dZgfm(VlPH-
a&2LBFGFu_aBps9Zgg`mLUn0ubZKrcVRUq1V`yz<Zgehid5u!bZrd;ryz48ryhH+I`p}$=$UqVJ*2G3z^lH%5N+v3bEFX;n!~b4B
B0C0ZG`wiZeavWQ2q9k;X9IL%KwAUj9IX|*0YQz!E4&D|hapuk=NR8h935yhQiL)!QbI^kbVf<g%<TuU10l6C4mRQXmZ6j@gHz(m
c}@-A1m8cZ@IHoXQ4}q9uuX8=NT?JJ<>IPiWD*x(ovC29OdyK_!inh6q=(c+t@4IrMe(57*m{emtWu@uU{o$OP+_-hXVu^xmK7*-
l}QY$JU$-
7ghlwt29GOalqt#TppiRlfsHWD$xNIAmUc?cpox{lR<Nym)d)=k<c|^@Noa2~s`Xtb4s=j2k#1rmMmQ3x`kvGfzS>)I`Y5M$-
@`g|K*EXR{>MkOsBZK56iTSn_vE7lo;LT8XJ%M~&YLmK4r)KHpEm2~)$@<<K{@AjSa+(raz%NDa;&f4yQ4m5y1N-
X97FyD*6@bRCo$#`Y3|hghzBMEz=<p$=BaYIcyn|R%HVI0Hge8ZKc=;u=-
mZEsumj(rUw}=OKVb?tMVUq!9<B@&cGXPl=1Q>CCSj(&XPxhvaRAiIy}bNH}${D^<Fs@YtDg?tVgQH{zixNRz%W-
`BtP3XBht#Wc+-iBMVkfZU_M%gigBOXh<%uCp%9;GHo?2rz-veP)h>@6aWAK2mk;8Apl@T4d7w~006uT001rk002*LWo|)dWo~p#
X<{!%Z*py6bT311ZE$aHWo~qHFG6)`Y;<XEFJ^CYZ7y(mrB-c^<1`Tdo?kKK%O)btURQ8Bg{DHRw9+9s5O;j4s+F6#tywqD+0Gu-
(f`hP?4)mD;Y2<(v1dFl&pb139LMji7L|py(mU8_w%ajXfNJC(TFFEMYr$o0fHgI!)(X{_3>pOuH<s5>3(YGlp1H~6IF2H*Yn8UJ
wL2L_Ypr&Wi^g)zNC|@Y2dS#3d)C@c^9&x)^@H=0!P}$my+YlFH#UkMe);WZC`W}!1o*@*`Z&Y4GlL&*GTOhHz>E^J!b)Do_nI@y
<M~W9ZD*ljJKS`?F-
W%JvW(xk#qIpYAD<a6F}<KDS+f}wf5Jt_HqMxb1)iDgP^;a?^I!LNtD4!Zmkid<75^~t{Kxl$((Kkdo6oG;Y$Oj(E#i!dAKYtp>q
V&RvYJCMTq)^J8kkProYu>9tDV4YL<-mD6W2NX-iVJK54CkJyeeg7^4{WGhYw0L2hBfrSY#|t+pVOiKr~XILCgQNkW43c-@b-
w%d|<qLsC3*O(!s1Fuc;-
9*urrEied>S_Rd<!Zhtxt8TM}yUFwwbUwO3G)UG$qoJCwStl(z@cA1smLZMQdY#{7Q5r>2C7ChAq(H0Wlw)Z@5uhD3&6@;cSZ83_
ra((N17@u@1xR7+!gj6X3);pX_zT`4e9L79l|ueCwm<-
E27K4reE}<_WD1ixX?ZX15o>21$}&)sFm99$#|Az3xM1>{w{{C(moOb<Pke8X^`B!RYh2(LQ59)U)rt@J<<T4!o;jf|@#r0uodFL
u?GZ2I!(li`8x#Y^Qb0m$P#WSm%@G{YCaD`7F4W9xBRC$-!zmVtOP%sWB~d#Q4j#9Q`jjYcd3U*6qTR1b5-
d=0d6f!kORS?mLAq{9j#DQjnB8{Lm%)RWj#;9>kWtkWomljsE>FuCa02WS4vXceA=d1VnLbjB`4Bxy13)2B|4Py{9U+7Vs)PrI4$
s8cQ=M+2Gwr}l)DK@5;;oSNBf*0z-tQ$>F|H(_bmY}oWRI+_1M-
VNwq>Y3ZV<69;GttH*N?fMPC09_4eMl>{H{!CdK%J8%|f;6ZMc&W>3om-
R#ZEV!?zw9{<IF%?$oZXZ;zHeq%eh9dE`~<R<FOI)}@VHm{w!+vz6pY@aa6%%(8x@;7~j|xt<9q9va8lJ<`SV?~IL$$#mKG$mhO!
k1c!nciIdgR#F*$HTE?76uxkh8tzBi2t1e5tQg@VUN$Y)Nt%0Cs89BL(^s`Up9U|%khiM!^T0*^<(+aNAjYD)`-
_ry_&26vEl)7i#c3xMKJ4W%=f=S3hwqtFl*@3%oN?Y&GY=OVQVZ^is}b@-
I$WOO7C23*{P*EOHu~86yWk)Cn@nd{)1&Y2a0&dsE_b8!+<$-
Xm)FKl;X6Cyr)oJ8s=v=dtYbAAsxilV_f<c^13~cm87?KadiFORPCD0*{n0Nf;&{?0iT8;0@cTKGUd}0R^>0v10|XQR000O8001E
X59U$g`2zp|*9QOqFaQ7mPjF>!L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO94b!lvLX>KoRZft38WiD`eg;Z^C+cpsXu3vHB7fH2
V><s7z&sNuU%NC$phc5dtIBq~oCrgV=sw5RBYx<-
17xv3`BxT15P)vYf@_4V$b9aofU!_P}VNmhXw6_SGPL?+s_KnmCrKA^OH0%a#K;SJZaC+PzNYl`@Y85(5oiWCOpxyOS8EDL|JDe2
;wURrixZ!2TwMGr&(@_+7m5jbiDLb9*rMl5QFY%zd<2QI+wRIf?!FNZyh|K;*vAk3R#(@*Th3Hy=ZzS0X%6=XIeTHx6pp9~uR?um
nw58CG(w(f(-Czk!@jdfWes^6qT#+K-L{DFxU4Q-
Z8_ME`i}Q23KMNN*D`qogi93fWEbJBPw!<ac@m6I0J%f&m?UMEPrjddbiw)LNVIjL}k&ovEuZfvL;C_+&<07}73JAStg`z^Gfx{r
$y2Xkps}QWtw=fWcU2CcBz~G%pKuDJZaaf|(8GKJ1f<_Mn@$_*ZHml^|o$8_T?_q<0yWZSq@TQZx72AUia8bEn7GBCiAvw{gZn4V
X7k)=r5meydOJFvgPQhZO!AQfqEKGtp`04fAw?DrB^NT=kdDo%3Kf!X85ITmspusBb8)+nHRW4c1H(GXs!JKD*^;?$zpV}ttg;g7
CUgQV&uvK#CHJqihslx`fA%JN<2v6sV5d4EM*4Wi)IU?g@SU7xn!S!#iFWysi3bT?*Blsi5uJnro-
%<ABReWUJK6s`_xxbK@CDz67@L>NgV)Fa*yUTaa9EV}(JUprRN>8X}k}v5OvDF8*p0I~-
^&wnO!r01Q&GX{H#m=9a7BP8D#)v^sVGX|J+$2U?4yyDsleo?jeCMw*q=g%$2cQju^Kq0+*-*v~lB^!O&Phf$u^-
Kvy3~xSQn|~)bJpr!(Gc<t)f(GZl1GQv7z&uZocd7qQ)mVyTzn^^$)XX!J!RnBXP)5b7&x--NGsDl&5i5SD2`#`!jR!JdEq+x7|w
-I7AuWhQCW&Da)Q<~`{0O-
3!;%CkWcbA0vmrhWj9;P$K7`<HaS+~aHv_Droi)0hxgA{VltV)=85Frf2Mw?jbZ9=(c3NKc81%XOJ<kSz_*yX1y+2ri#$VJ@*X2A
O5o!l4KB}lr!oG#$gMH0CF>|0TV$M|>z<oNpEil>imugWMVGZN+bL0vtF<Sot~J^<>w(=jc3=5!nA^^=O`n~%O){FCplDr^2bcOF
#^jyNYPMd@=ILx5XOuzPkKCU$p0%Ynu8iKdriob2j-
BRGCEk}r{QL>;BcNjq$Fefs_cSif@G;V{MBjy0AwH$WBSQH+jd|v_t<BLFzVd$N>q9AkM2XGeKTt~p1QY-
O00;m803iUqJ&(Uz2mk=%82|t^0000_aAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBzWbY*g3V{~bDWiD`em00U@+qe<`uD=4|mymOmWG8p|ph~(rZgS^oUQ@ew?dUWbh=eTE
6u^>TY+suHy}JuO08#QoGqwoq1G|ggKByoFE|d`kPmKI3SSkxaPvwYx)Tzjr5qE|u@l_P8tnxgQqGX&UJj>QRxna6siQetFN=HEu
3<h$S>%y?D*=5ahDUw2%a<D1%j-
}l2B;#cXYHE7B6|;>LSvs(sm%<pSu3NUV4<A1N{_bz9tFvD&WA@wU3;Q@2d_4Qt>g|Wm=YPLsGxpQq%h@mQhyp8Dh7H-
bz+4a4l`&ccG3yq?Lf_UKsZOe$PzIO0N~OjJxx2=%uQC<7=1X*z@oN!$9}EV6Z9NFV@;`-
|T@{sx2DHVT@SbaMMS=FofWgP`>j^7OL5pN7v$R`gawpA%No8m$6%Z;=qE*>3?cj!J1+E6NI|uGzaPjHt-
9OIGuP%Oj2h@=G51A4M$yUompkF%21K{cORZIf-
c{z0D*gDh64cNd99A6st6UzY_8>x843Xx~`BlacZQnCM5q9l76fP<A=yu*yIMOL!#&5z(OFUlxpFS~;(B|(UN<r#=NOn-
6lci&+T!|nhOAbU=(#IU0_ve?nd$yOvcnFLdvqsnRx@dY4PB`D^qyhSHKm)Qz94Ipo-LXFrzOTn~)Ly=Yp@Ue9(W=b0-
?)WaxAYJ}YFWrz$ZB&_&CKI#Z_pMB}KL_)v4YBoc7VuzxHXYl&ecC#hzwKyat8eZ)p*I^*l<ahP`ik)ku1Im4x-
X;nq5HPM!3&2!|E8x+<nBc|3;r$20KA+9pL8()Qs_j8^k*=|^2`}8Z?G5u?^x+JG9%Z<3&?K`w~4WmrWDx*LMD>R2)sF78Nh}7Q@
|D6Goy9(i0y{2OUgjLMwp)X#v^r(|C_L%LB#X<ds&obI?f@AK=T;h62qkcmr{pgOqx8v+)4vTD%q>y=?TlZLL5UX02UGPv>xYB5g
;I0rf*pR7tVgY`uG8H!fc%Z%<M!e3A9e7eb{ACD)C}%&B7z#`}LmZ9n&12#h%;sR!wl-wR>Yn-
t~G7g|Q^3U!&9LUE}j37;BP_%BK;#eo>iriCJI9rN|&8Y$G@%A3$$DMM*zbaL3=bd1Cj+txnGkqpz<aM{TCqjA|WWl`=A8wjdahl
4Frq)$2n3UKhLf*r06nzLCnQ*R|FO!^0P*f|{@ZT8s?KB~)N)ZDA@lyvodK0}<23{S3JyQjqIXq6(_{z<**}1eBt-
!b4fdJ<w5CtPt}lV#7Ic{Ew|6fhMina>I~5LPOaM<V%Wg&~e}gS~FBS%UL_IphaWQa&fvG9O9<Qpm&H=d1V3y=^)6S&{K9Wuy3)Y
911Go!s&_BJ?ao+T%QnD+f1G(LqLC?$c`5`qG)dF2shuYQ$A_tp^?!yLanyqE<Ak`SvB^C1cpGE1pwjr*}(7+aO#3HfjW~kcm#Tk
OiPQ(qpDHF>Lz*<iWdKm1*Ao3X`rMe9!fj#<-
9N@Xj*Ins7cfH{2LC9BT*(i7Zx>i|Izp97)x?K50)+5h+;vu=+KEx8UQ5jVv7}6Fri?cE4ZmuS`0;g4uDqL_jg+(M?BAkN<%W#vy
!CHKrk-aS80JySbA7*$G9Ntm(hN{1;OY)TB?x5Fo&GPIp;Z+OM3>);OB7d;4+LY&Nv@qB1lL)n5eNq*>STFime4i4MKT`I6`6#9X
rl9H@R9#CCzF@w&Hx%46+C7e+<*1DGnDyC{v$+X}OGhK|#C}cIc%M&d>p{BJiM87f6a(YX-omefC*MC6MWRUz$!JS$guxsmRS1h^
IY;P^`S-
;2@A#$a&buJPK(M`3y80I3|zaO#rdl%{NZd?__VpJ*tJw52F@fq>B>aTL6O?3M(CaN4l>ci*qyjH3F1I@DAfyM@WHlGNHoGp9mG;
R=uL3zNL=PHn3_sBP)G{^vVDV39g}MRm_|tM%MyIJhCam87T-
Nh<73LFzTWJj@dxWItR!a95GMPg4S?4xUM2dcztr>r=sWYdk#U_g9v8Hss=Mv(tQ|%+_&#tp6I+jJ8s|Zo|X(A-
eV?qxw)TE13dtK2tj?Lej3m{H=(d9`tDj>|KI`}^r3`<Z%+(r19c_lM!d6uhH;Ci7Mcx-
#?=OG)QcUo9SZZ2w5hEOQSXbM+a!;GA)oQV0qP3}5Y9nSzx==lMB7L>%nrPpU_||*{s5XfSC1AQk-
67EX^ror;4r;ADc1h5@nj6w3T;#n7ml{}2b2Ta2m?)b0vV^J<LuS|yqQf8BlO@MHQ?-yv37x~Cet7FuC*n}bSZk-
R`A>U3EqzZkX;AqjmJlm=xEvu-
L!EXC2}7Ub^q>zp^>vOfQz=qvZ33y=J1AlvO3wXT2H{53#Gj~IHJp`m7tM^oJ!SW4uo{!qIY7AUAEP^r?Ni(ndSJ2&fy0~JxEI1H
M_odAS+viE1ss|e!Br3`>iHM#lB0Fn|prLlO&t6@YR8CeER$XQG*44JUm{S(O4%*a}5?_jXR9mqjkZd_H)u#wASf8s5l0KgBYmIM
$u=7fr8yevoCH(`x)z%^oQn$!$uG!NFTN1aPNv~CXb>c!VXVUE79M5<dovL3x1lB^wSMK;=k>(<iCAA>5oueRqAGZ)NQM&eH*e>l
=K~|^UY}21;hmz#naE0d9U2kFWqP@9fS#OCG4AfFAQ~uZYvA1Q8{_@Bi;EQDnKPR#6Q$piBR+jht$^=(=Qq?X5K7Lxe|Kk+ZcD}w
=bTa-_hf3%_Z9l@}pd<YM^G%-D9yaYglY(2LA_8O9KQH000080000X01Hp$u80T#0BRNh05Jdn08embZb4^dZgfm(VlPH-
a&2LBFGFu_aBps9Zgg`mLUn0ubZKrcZDn$8VQFM8aCwzjdvn{k5&vJG0!4cxGAHq5$4*=&%#9s8*G!$HBda%^N<0oNf)dVrl>q&S
r0?Ec0DMWZuhooYa(A(B{IC$Ebi&e*6(k@ch#2|8iX`CSFy?oRL~-
`8SOtY7qP!JM61gg}a=9YE6hXea=iePlX|ER*Sweh2DrH$P-zPlDGguR(X(j{7vsCnYhE}lZNvulA<NB?<&5LZogwWb}R%y9-
l1zO5W~?}lb928WwKjC!7x&AGyT}SwanGd;7ORA%azG}0vHF++J%!g^&;N4%FaPVe%c~pWlH=1ins9abiz1vJ9rqO1|9lCr1)ZG_
{~Zj!`<{6i4gcy7y;rp7|LyAh@@nEwu27DF`6TBtvkLl~_4Bw+-
)4#VvghJQYkIMnUT!X?o5}U&dIF?Zf1v|h`q}O&2ljOJ2z&|(`i8>~AV1&0mo@us<Gr%gD>V|E;Sk>`@a7bm6kcJ?M*Ynl_;%e7H
tpHHUN2-3@e3A&ewu~MlI&5AiIByBWKjgA9uuBQn+!h?S>`dDDOU3ZOpk2HSIFmBnNI?_SZT-Aqg5qvKv4J0X!UF*%_9Q6p%>}(D
g*`%lq#i)hMxI61g%QYSwi#W)<~;>(gQ=QB|nmwrIwM`{5ZH}F-RDqqKQ?IGoaDi>``YeWHC>;WQ72-
ReNI5*$m1;JrBQ8+8(r+mW5>7#%~tKJQu7hFw+8R_2Mb!*rq!YO8r6YYou=RE960vrQwcorTTzr9e0!!B+FUK)8&9H;!LOql?5F>
Pg_wp$u}jzVmU%W(~1W!S5~bG@@+TL_*rDB<Y~!jB3i@rDjg97ZPoU%TDnL^p>4M<>y_`xsB57JIFNr0;*wnzMOIi5{b#CVLlu!J
D2BW?b>7lOan%B<0rx!^D@`6mTkza!mQ`KS<g8}trqkYPWhTOA^(}0wyQ;~R2kmtBY2OB53=IeLHT3bG<LdwHXgoafoPy<XumEW3
&uM=^a6v<(^AsBbzO^G}Cz+fKj6z6LO;K^Fx>R702Zdmk$jV~D6cp_4{*W)Ee(FMk=Yat(<m>=ac%G-
jf<3@+kInF*O1Y{W60j+?Wk=*Omr5G=n8KF4*9H$I(*lp(UZGb>E}yCc4ZIHkg%gvY6(AoRdM;@Y+=<FK*4U*~&qiIa(o0@6_?WY
Wgx+k<&5##Bf+KLCVr7p(0y!GDB(5jmlE$J+7TnUt4B{QxPMPPdFg=Pj6yq1l0qfUW4U*v!MW3$@R>Z4uqbh}t|7h%W;K5X)?q&M
J5A+Wqp)BB#mYC?~ut7xwGU_6L5#*wEsJw^+0&)V!JfyoSG3p(YHU688&qiJc3s@xeR=@|fAI!7a3FahmD^EI+>&2=KxZYL*cawE
knN9xW8Xj8I2;YrJshAlNtip4u>QxUb7zW6+D0gyGoq(=_BNcmn){@~q(TUAwvO8*$pt#c;!VDo!vlXi3bXP!L%%X!eYc)+{+nC;
${6DHJo>Cb+R&}ma?-jiIG<aOw;meiu>w4=T5Q;7PdAW9e+l-
wocUjNmS_vK667AJ{$=0i$&Gid#6zIb;h$PPWsX_&MC|2xN{bU+ZzwGW1MeQuF4lK(gv%)RhBpuSRB2jAZox1HP5AL<+9Mik43E<
Fn!;ju_m7Lmh&#LS!Rv_vGfWXiq&9-hVDg`?=t{}s$<+^~Pr&VE-52SS&K@0|#vRJd!wd4-
~k?tIG*e5c}z_p^TwK>P?jN*$vAYM4rcJ(HukP7AlC{6&UFbjYH9og<GGk&xVKV@{F%~b<Om`R_B1?1bhM~ltS0sqHsMT%WdJ9Iu
*!w!6CGXwQ;DpJFd-IBzysL*p!edobp+=A&h8F#LTX^^yBFxSp;J9GNV>Hrc0Fj8>8-
DWy<lM)WVWH))*CX9*j^q&&40>xRe`W8+4psNpAO_Bho{kBc?)6t_*)g3Jo_6Xco{n2RjQV~C=c$tiuR64SI82tJ77NmA(qi4#7f
Td@|wgb9ML3#(P@Mbl=py+yQmO<hrB`gM~YO*$zA)3r;$Kk%CF3PoEa1*MT5v}dGYxA&u*AnOxqF2vumy0aU3YS8qB!dpfgV3cT=
QTAEu^eAdPO&*alX-tby?6bNJ_Vbz2)Z4c!=;z(_u$u(+ytqhIMAgM^XSr}6N>ZHQw+}$k7E|Xd%w|yG~?2rKb?Gf`{@Gs72(b3?
da?ry=3VF59JE<Ip`Vy=aQ%B+0oemzK-
|&!@B%W{vEgMogTkAd3(9zAc$7{*RM~GPEU9I!2knjrU$KX<eW9mH1lJ9yRZzV8i1~F+`-Nf?eia6phDITz(o)pUAG~ky4-
Im+#yiA+vRHz#%r@O>aNwlEqGZgZZ61(&IZA&%Mnj^!4O~l>SP0lUNr0V>-
(N=bxIEfxgQt0f<Xc1bQ#J!;H(=zw(t6OZ$~5D)}SlO7&lb&TbfgpX_MEPf-FGJ;Z)o&sn@g;PxDf`2$Rn58BZ;cvtb}w;ABEe84
b_cKS6+Z>W99pl(-B>(uRrX2MqUU)LO7&i@TOw=a6WA!?Sb*Fd2lP!3kN{z5-
~3@sHoW{Nvl#tFKdtwe!244wWVvJs?s8_S$NHNZuRPhxYYrK2MQ-KBG5yx1k;xBL1)GM{}9^nQlSm{ZG|mvvK-bxq$JiQJ1eWnK|
U9o?2_fgKOCIVnC*s19CAPkjb_B8Q^;Iu2NS*)6C#1z23t9QDc$?gJbJ=4xv_LIcf`Hz4=vJ2q^htMFIhy6Z*si#SolI@!uKCD~Q
Lb0Dtf_QvfQ2^TUidW<Mvua%mAfAO<m5=*uVAP*lZ+xKOZ&Kf0|vi!xFaCr_6OxE_5>hj7i=H0asA{{m1;0|XQR000O8001EX!RB
03MF9W+5&{4KEdT%jPjF>!L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO94b!lvLX>Kobc4sbdc~w!%Zo)7Sy!$Iwz5r54bLgQ$fCR
KcJ(QqQ^@@zMNi1SJvd!!7yEsHDzU|D;&g`0VzQd**OKXBq1`F8zuEC)x&{1)?L8uY%s(etUg6(Dv2O*Edr<`-
fN@q1F3re@v1z6q!`p^7<r)j!7S3TDa-TQOZv(h^3*+mFK)*4Mn;9JRhWeGP_GR6ulVc*s^*r5ujCr`~rXq<o#ZUp0bA7H|Op2Ki
*=AUttr{12N#7;S)@vHo6n{PfgKQMc?9>yu0ggki!NFp>C!@Cm~5Fn|y!GPeOuQ(+UoE2V{_B!JkWbl?{@S0_OPFI<}5Iu*B3N@t
@O*}d_c;Cn;Fz8H-
4bh=MI5busQ^;F1i;9{aJ9*;oUlOCGgD#vV!Hi#ZL!mVmO6<d}B_uWx);cT|h3eMwr!rP)Yp7%+_6JZ)0|XQR000O8001EXXD2Bb
7y|$Rs|Nr8DgXcgPjF>!L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO9XUukY>bYEXCaCxOwU2obj6n)RHxbqX~vb^nut&<pqiU~>u
sM6F;$RwtCb?nS`Xj#|)zH5hs1eo@)JSD!L=iGB0LdcxU2f;wI2X3t1!CGm^sWx~VL9SJnTS&P{)Rv)@$`oB?$~4+zLP!v-
(Ffws1s9gfm}<+{G_k<5Txkov*<v*8^%oJ`&Zb`m{l&4rwKUmeOx6+o>Ew2LGq_pIff^W3`@QjUI2sS;N0HcQR>cgbv&oT}OTi_p
9Ii&gVFcH`@pv%%8o|gL`v^`+EPWDcnMMqJTgQ)X7K0hW7~KtAbZ!4zij3)u^7I6ggESe;CcV+sQH0q(ob{gHUGF^;rR#orHEj{h
c(OV45!A16**3xNvz`0nHXVl%baD2Hy+>t4P}{#_=9kwX2vWA*3y0}WQklC4&k){yf*XA827nJ=L+uq?ihyNf+@+6uH06fD9Tf!|
XsvW-
O|FVu@Pt}aDq@00v6oiLR}%U(hqU)CyX!qUkQF$&*Wa$64iX+!Gm7A%A;9QV&C#*4E?P=)x(rKPr#yvw1~=3!>qFDA>={uZ<DR^g
Qld;C)DzR#y|c&uqZ95k+d@lR%^mXe@x_zikdy%q;0e{u(uWQF|JvNLEI!kKJ8yRoZ{2jwK2766jc~ktjHNPR9T#|{@DS>RrsBQA
L${O*x)Q8OC>7YqQmBNAuE*rTozr!<iOCV!Eeq{AjLzY3N5?P_L!+qc*8_<&l`?p93B>4x_`9^iA(gGMRGU>pSn5KsGdNIf5eWKg
SAODrhEy2l;UTj9&bj{3^e<|{YD0a(!zz|!bV#p?cTAWr5O@nD0uujFTzYsWbVo4^5wF=vOP@VN!82|RU<m=_c-lY?C^t;x@Wkx~
?1q74EM=)L1}nC9cVA&xjB{I;)KJYZD>C}wTw4EkNR$vP!Qy$b!rKEUmlxK=&1(==i2f1rWZ3Te2$U4%KTtEA+)tFK<w~09Tn)+a
p9rSNbBw{3GK6c~v>nzJO&%eomd2#DD&(7Na27kI>mu<*TC3t2t+yl${s2%*0|XQR000O8001EXC4<W*Jp%v$c?tjkDF6TfPjF>!
L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO9bVQ_SHa%C=Xd6ia8Z`3dlz3;D>=9JJhf@?&PpaOve2%){LR*^}ZjU~s9Y^NWHAJ5qN
bT-+xduVs<@%YVq&tnHca7P-`DhdR0SvQ;-3I$U%H|(Cm12dIu4KQJ-Y7{k0oPZgPu{a{|3(>HroSqb^;p_g#_aq2{-
L6!!hRW1DX^7HP0jnFSjEnf?M*5iKQ_DDJO_<<J&>`-d`*nwaq`+<Z*j%bH;-
fJnuWFo(;Wx{xDR#HZInf&W!qOe!r=TTd857K8S*R&5V^^+Qk@^YX-
*WpHh%rj1NK9@H+Nc=t561n(>0|6R@IGD9>8#usWLav8doi1j){S{e;g6I&f}0O6Q99<a_>vJG+)hya5J75+vkqKxq9zRNNDzTkf
GT*g+7M+^buj$7f;OhYxp)5XJ>jgt;k|0<0$as+p{PiKGi?s0Mc<6P9FMr>a9mlDS$OG;I}Eh{)<OroZ^ubiPCO*FEO7NL1d2Qas
i(lK-0NH5RD_)zmZ2`KA*amHM-xVow-R>{()8k-
soG~j_OiSnhGZ5)I6=a!Q##7m;hvOin>D}#+2KshQmUGmAco*CYX(`Pgv$r2!pP;b6T8vjvcYOQcOx3d^fTUFv#MYDD}0M3<F*!;
?_f&}5K(NgJ2T<++=ZBLk;w6QwZS8{r&ft2nyWK3&R`cL_(Hg*momTb+#!IiVuu5ikOn0y!q6s&t-
5myX}YyE>mk^GTOt05hwE1zg>|z#i;r%z<Ad8Ug|pkbE7nw;PJ^??vNoo>4q@kPc0AFFHDUCuZX>*$OHI#C1NMvl+sxPwwKet2yu
9h&o4I>k3%Fc)x@<q|TRK{{Sh8ozC;YP07AYJfhox=Oj-2Dd73(JSTKKwiH?$h2y7T2-Mz-
^hQkHme>#EmsQV{Fu`_h|ue7$ttslT?Iu+vk)lb2~Guvn4P(C0f|-
v0~JDZ(^`{Zm6fD<xGJbm3FG*H96BJPB!AM89<~F*$HBBgASuKELb_EDdhvSK0eBSJdP&%PTym)AcD^m0LwdNjoty+0j-
!?RB}WIsxaMtk-8E@{F-=>v(#X;F+_pg3vQz6n7Y+-
G5L^0|XQR000O8001EXhO!CHHv<3wMhE}^CIA2cPjF>!L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO9bZ*pZWaCwzgO>f&U488kT2
)Z=JQnwqhOVD)PiXIAdTd@_p1cjm4bRtZ)3`y?Cy8QQ%QY`0dSeHX=kx$R$BSmq}zsX|B3SGClfyP-@f-
Q`k0~5?ZtDadY4HQm3z?e1Kq1kDzSRs_kIOj=H8C|nHuR7Nm$a5x<${?;mv~W^4c8w{tQpALoOw5ZOc!^A6t{{L);Y6W?wP1TdGz
Emzz2nof1AF~7m|NkNO3r)VEiQw@J-4!1^!6L+zzCHj`PI$U=c_Mw-
`SMC@KP6DjrsEl<8E;rmt)4;rFNR^vR=?ybfxs`@Pd{HS%SBOmsOG^7cuA&2Js7;>7D5yO}vSb=9j(XlZ4^ViN%CjXZ&I*no@z8L
~UlXj}G~k6w{bs_hX+S``wFh?>EW@eO=IapsRHWlRonqx2B+|pK3)9BOd9oFuH4bV5y;$B1hdeckN3u-
jqPg0tPMaQPg3FCoPszl|Cl&1)J@vN<QrvTLYWMN-7ABT0G^&QW(rkHV%F7-@eOFPf!0T_n=+SI(GYHyAmNL-
I)S*VroRaYx4ORXeP{cEmkP}Bc!iSmSrTvDE06Mp(Lh1r?WF<6kX!&7p>7P829W~B~;W2BMYiZ+3`71g_!AQ0FPM1$eG0)GQ|IlY
AED?F%H|3NJV8J6+F>+%`7(xx=${vJz{J`HbpeG-
~il+gqqraA`5j$Gy3RjD5;$fQdaz>k9PI4vpY24iW6}UVxTPGE?J8OWMKztyyB5O?82-MvPBq0-
h=$RHmqmct$_Dq5cJHHegrd0GiXZtC`k}coQB9e^vybmp+L1TKfCr&dG;&g-
Bh)3exs~I;k~5cP=~MX_#+i4po4{EaiGpT?0z@Jil4o#(JO`xFg<dM$;nA5&gz3Kr$e2N&d*LF_?!<};&5n%IoO3`hQm@n=1Sw;6
i%AYe0xrAwI|(YJ~4kfsXo}`TkXfr_Zluvq3vc95>@&kR0mhaXfvw#brWf2Lj(#Ou#JXFUwc&WGA+a9yOH66&)<TnrL{QyLk#?ek
W9q+XBmozH@c-urQ8VM@E};<Lu<9YGtPlt`!r4d08mQ<1QY-O00;m803iT*dOx-Z4gdfYFaQ7_0000_aAj^mXJu}5Ole{-
MsIR$VRSE2X=7+YZ(?~aaCyC2YjWGj5&q9p%)%)f*rgyj$)7MJw`@!Hs#dbMY}GzOGc*Vc$ywtSU?_>vswyYQpBy0na<H5rM@V<i
02n+7Q|qc_l|%xV>FMX!-7{EaNyHY5)mCmZzF063rAa247srY8q)6g?FwpllG75{|86T{0Cf;*XFUxsWO#SBS^5Q$XGf-pRaVbT-
&Wi!|fWhb4#l@Q+&Q2Fs&tAP7(w*<$oST==FW$WPmaZ2s-
@JW(etLTLdU5`G@#5^_0){vPP2PQx0Nt3!vRvWCo6GOsygqw<^=`<XN$L5U2p$jFc`SM6`BGf-
a#D+k`+O@xVAx$HSyWI24lal6CER)8rKqa?(?lGKm=_aI&tJYAvR5GO+1sCx1AJJ{8nU$)hCJIXQcrI3A?P&@c(w?{YSp(wDMqo(
<+C3bq%e^9d6@Vg_19i*ef6N!m>xG6_@S5QZ1Gn38)ZeiGN>~ekZA(G0-
q7Fkc)+~CVp}ru7=Dj^_`DcAbdG9Es)D>&VFI9feSXFuOa(#SdsuwlEMo|Y?&k>40!2<IgH4!*NYt7aSJ4Y0z9yO$OJkSd-we-
kilDXtD>?*$zf<HaycV4G}ok|4m+CC<*1zbi1|r;%`>_1H(r+U6;QDrhw{%BgG<nN&b*viV~dHHZM--L`6BS72k{axksEX}e#CQ7
G7p&Ca8R_}q&y+vSS~`)Ot@n~mZUfwu0S-NJC$O$DVV`=OO>}sU1eMD)C}Q*zWk3`2c-
20o6YM(lCA6?AmWA3Lof$;96Ua$KQ$~34~?t(Fl|#9qJK5`ENu%Ts*Cy{?X9E2PwVEak5$%(NBW0YF~G87amG>U?O8@ljcTFOw^W
{NGanyWR{a46ISP`=!VQ7G)^HU;$!e8zY2ys?MHpkc;=51)aqu3NWMVC1VE)I;i;)4aEKF{A=6gB#W$Z=pKNKH1yB7TBd2&lmiJW
-ZtIP`on8q#1Ypt}nEeCYTf&!dCz}k@uIAuEwAd*EG3mJD;A`S#7(YD^l)=<sOyc-
M;$Eh3($qgaQ!fh0z#c|l0%QVUD%7Zfws*hXi&j?wM*wZ=tN|P|uS$UwXpa{5$Mn(eY2zXFK%}FVaVVdg~Q0YcV044?-
=b3NS^`qGQRm5(i(CSb&grw^M41ji5)|fo_Z`(xj>3BIEi|HNZTLmn3BYd3u@v)eWkC*sYO|+bcunhKW#kR;*1QgE-RQLq<|NHm9
{>f?#lP*?>ci^kGGaLQ>k0*2IzMsR02f|y3pzsxgGZ&%<EbnbYNwkM-
W!*Ito&r9K+xt6M)Namqz>A)m%QuA}T9KE1+@^NHhvOJ7r*ge^w<bsp0m=iy&JM>bp~H-
mnI_?qyN_V{+_Y5j^x6wS9~9jv6;X27cv229{LQ<iEYS#TgIGBh?Tpn55iYTz)7Z*PIp`e(FiIB9OQ{MM4UK+d`QY~rJ8M1^oi_b
0d#JH(G97M%A0F<LQ`ci8s!gRA8%^r9SfN*^%^Dz22o*<%M<Q)h9mPvck0vHGmD{Bjy~bgBvBq+Jq-Qh(9zO`vC=?<!3D-
l`gwYB*?W&}nS!x6ij?zsc6Kg&sqE4rIA1KFhzaVY&YAU!Nm1^**eU)HR6=Sv7E*(aPxAfLjeNu^=6?t85(~!^THddypSeVbTs%1
P%<xbVIgaG)XoqEj5qs_eW)J;GJ8`#hs=p0*=5r}3b%0Wg|ITMC2B)^5nj%KI}Z5bAjEzSx+YjafuRmBlj`ZlrU40R_^=kDOut3a
I?jT}mZD>*elG-JBRQFj(#J`^AdbMBP}bM9j^YgeVQ)0N6q!%;p!dBk!nIaWS~geDIn7cmfweQx_zTi4ZTIxP%V4zkC~8@!P2(V_
+Hl$vdur!%?KhOL0NB-
>$&RrRzjm15Vc3g%if*;>zRNGAntQyqoBBLDj9Q{L({m1T4_EseE8MWx6|Lx+?Q_8F|!n73_(K(ohQW=NpZs$Wg{l_NbMIPe1*2}
*pF<j%s%3H>_s;<a_(G8W}-GFICwnp~Fpu}l0U%~E=*m~}t$9hBu*T4+W(VZ8k*Y7-
SMSnw8Cif~7+sIf<N!^GqS!(VB@p@PDy8}*=a9i1riG1J>k$~agPc0d)GNbQcq-
<Kc_YXdPuKs3qdp<(<`Z&HEP;Y9mUrX@_Fd}!oEzOha0I5cMKYquqD8k&_gYqRyElu#yPz132z_iHk8PxEJ_dNaF{-
gIH`slE^95kf$LWo~Rfpc>huQ|*(TEmD&KSiE=Bl)}<1JlT|;{N^l{+r0IaAF=T!o3djz7SVdjZiL(bAIxKU=;a&m0LU$If-RM@d
(5wS#;^dvEt05LiaySv&Ax*>_sw!sGmJ<A3|V{pxL&*>=Kv!h%eS1Tv~>f{n0NuhCK9*EV~94%ZZ^nuCZb5hYqwW#6*d>^)QX^AD
`|&a?kpK#dXXFJzOxWjF7wrdJ?#!mSpPSUP1^Q6Bs3osmWSx@*mRc;g#Vl{YAUx=uiYvuV0AS4L~ns%)SH0J&N)nSuC!mz2|#3Dl
B`#RwVl)ALwi(J0#N(5T`eTyYOQYRZYF`P{_Pa=5il6=Tl>lMi4p^Mg65rM`%DSMn*C#QI#nm;zI1bkpiHRhITTyQVNOrmtcDj{(
N*`xNK*hB>MB6$;<qbj@27)%kHWXR(Z9ItZ72_M#aeOrK!0paKV&nugSoorSW~O=oUS#EHlus_PxTx%y_-
9Y1u3=uLoL|cCU<+wK3t){R__Y$y&zom^W{d^=d|mefO%R&-{03g-fW<!=<O|Kk`^wY@^G4@9qrX4_Kcxt;-
Mt28F@QATn&XU@N|!ymSG0Xsc3<o4*Wxa0}9#YKDcUcQm)yeNX`>j_SQZb*6$v%r+aKzKW;d_gH>CFkiihd3g(|qK9(8xD)=VY`|
P4v@uW(Yc3wme)magL_N2uJ?z0hLI=8CJbKs^}=k$kE2rBgU>`Rg(EubB*&J96s^W5-
dxP^iliwdeh_1hV_6yOS*Bn)!4#8%(t?%IX=T4tUI(QB=@k58M2Aqs1qK4o_9b3d>gQX5vYmL*i;p6^St4V#pld^YwTgp?Kp=E;z
@9zx#1T|cyR#$OX<YQd;GW6N@XPK3rrAb>Bz(1tZO6bn?Xjked-cPJtut3#;LRV>ST0qxb&3sFr0`|trLefR)z4!>y@T+q=Gsa4_
E&Bjws<-^>NuOwlaYw7J6um_eiNQpL$)Z$G6@Uime<u-sqnCXFtQ}pUYl0<Z5feQhCi8R-
*Rw#|?S+(93`I!*q*+@OFot)`6HgFUP18UFkyc(J|=+~y^4bXVqP>MACpN$$5=T#e}gKScJamHypc2}GSw!bw_uuA<;iZNAuJ8q_
TqN;TgXnONal919s)x~@&LqLI~NK^7^0@&lED~VP-e8sH){^LKE0VP*x>ME&$D+B=yT<-KFydMY^bSv~TR2KKLP=GR)JA)Fxg^-
3kDA9wWt-ryo$1DOlcer0ELk@Y7T6yT~Z}D}F+}LN=CO?`~@(j$7Ahrhs%)yv+z<1~^njP^&uj+&=rd=0Hx@3hL3ldURgfHk&xPV
0=(T<na5a?KVhECTW+hlw-
d2ekbUO%RPUSzqj7P{3c(Oa~j6rh=UKAl1YVl5DefL0oMLV3M@O^DPLc@odi+yUgo^NYp#Ypjhf&aTerNR^-
poZZeW`|Hsd{$|gP{^A||{rHRd?62eL{7dKSUmidDTHif6`qTXGWcY`t_s;LIyMM&aLXN;y?xXk#z$yZtM*W|+xjfQ^$aou0$05E
uK>y&%Wmn!Z)b$Eb14!D9fP2+<v#|`OD2K<?J~9piLC!9}yZUKyc5!wI6<%EoWi1N?`2u8-!7p;-%--
kIxnpY)=Ck)VM<5nFexDa2PT%KWj*s6zomztu=F)5%LsN{5*y?P)%KRq0on}z6D1Nz82EAXGa!>LAyv~k!F7bUU7$U&?=-
4p@kPG=W57C_T!zs~Cp%3mkRAHnTz$CDx1FO0Y+<d!?DNm?zwai6rEl%qUN;N^ttdH22Nw8Cz>;!l^bL@VDjwU_$%{+zChrLX9;4
6A9E4?Mr7`9>|z1f5>*m)HuWdNrP1$Pw)e)ymzq|F~lQQ(G{E4-rM@#ru_RXa<L>#xDdGc@`LM-e;_seXt6A{!nCs#XFkiI7o1m-
&9E5D`~Y>dm;aDFS%Fc7RuSOJ53wZ4inntXKFRs1GP4i8DlKP+VzWRq0jv?^5F?($lXAx`hHuf56im`mUd16p0yGBe!YS6H2p>*e
Ul#KwJ^8xS@hGz&8@Q5qdj>k|5y<!hYUHsou+krz-
*JN>ieITUbHFh05sZ#>*GVyU|HhVy2QnGuo;kwQx<G#NeXXqH?3km5mUq%iJNi9#^r|S{X{SwEpT9EqOmaPN$lP%#0J3&SJobzA{
QD`rCZNbyEEt>foE`t)b3xf>=4Mo>2aE>+@8yGx~xayVg0tF!FbdsAZOX<ni$~CPI`BFg{02>40p01N{V7YRbJ84|iRR9H71~vl|
p@m|vDW#Y~M*<wRnhHW$IOnhy!9^!ZysiC$go*%!k$gQiTOgi?nnbUD^_>$rA0R-=PuS-
W30L@R#IMnnT&Y<vRM%#%tDB*1J$Z;vXmIs`2B;Fc#125Dk*J~vAyqgyD(>0IIr{tr+~0|XQR000O8001EX79T!nya50J<N^Qy8U
O$QPjF>!L1$%dbWCYtFGg>2ZDDjTQ+8)AaCuEq!HU~J488j+#PrYvY?CY$mId#j(3YGE+wJyHN|@NPJ!Cv`HF84x_0?pO?asv>>F
GV`X^b&X7&>H#==-
XrAl3!!;M>a=V4S_f2tx3T9tXA)%p(cK+89$5ZkmY&;&PaoT8y#inI>=q*UZO1f^qk?D2fhyrAtElcp6rb7H;tYqHqbpPWg8Y)#I
(^p#VLuhd`=ufdesk4A<f{Ji>?V-F~y#WNbQYT|{`Xe!)-
7#4EE4ElsmWxs=lhIl8}jKC`~my@MZ4M%C|J02?}0go9O@?@zlDygRUV46O~R6UIpXgy5;QJ~1**q};vp80#zFXD4u0PUXA#_C99
kAgN!Hv`Cs6rB&RZqM?ev7t08i<xG6cY$~{Tf#!|NH7{ZHI`U7G`b(SB*~FA!s;VcRtTb~N^8JW7S2oVrO2t+j<?z{cGB(@0`;94
I`BGv;H;i)4q`<+p$AM`HoeFv4<~%w<^Xq?^3-cmPUQLZ^dWS2sNMGHXb*b*nvM}y-
=mdM_1xpY&p$3}mMgb$X#~i;<=GA1&n%kRLWix7BmDat1)aeN+E`6@9sa(j(;vY~;0|XQR000O8001EXwUjV3@hAWQ$*2GTApigX
PjF>!L1$%dbWCYtFGg>2ZDDjTRAqQ{Qe|#rWpXZXdF6fYZzRce*mwRFr9K2ReLI}x%9fE(OCr2Io^Eryx0@wpSmsTd&6ysu#hLDL
chB<Z@fZr=*hUQJqDX-hK*<UDVC6&dAwWLJNdB7r2Yi1*-jAy4s_N>VA-Na9$lz`{Q(g6{>eZ`P?^nGJg5YI7S<d1@6zTYCw@SXO
M3H2Zq)4;N;m*#HprUDB%;QR=rHI8O8AJWJO5Y}8mX?*sr=pz4vzeG9sH7Z<<F`q1D}MsGaRPPAo%8d4e3@j`K#Z#|!}D_yXA^i@
EsG4`X5!P+moLQlYMEV&yb$N-
pXXU}em)eRQ0GvkNJLzg$^2rLOm=S4>PlqE%`D9lQ6>u<QeKn;QRX6^Oknsh){9v_CTQcUIJ?BM6aeJ~%uh`6q!d|R?G(wMEK`78
<;(FE)~T)%F;B`8M!S2lOlJgao>W))1R7`boMtlI34&l}XIkWQ5k=D_OeKjTk<J%+QNfe|I^ZeK%AFlqc2&)1>U)u>Z;0cYB3|g<
={#Ymlemfj-7xD?fz?F=F-?=%gez9J3z{C+Im&Ja;u)+-47eJI(;vM)j-
Gvb{Oq&mpZ`FP_avz*XraMA`}F8Edj2sq`{BvytC!L7%UA#6`9Qop`lIO0@#_~qg7!ymP6p!jn^&Jae{me0p1y!tO>NlwI|4og|J
5SNju1&N<1|y9=t4P&;j<hbWKd8JKLSj{h=yraB}F_Y`jX8)!ex{#-
T<9`lwaHmjYXu^=pvuo${NGdJfD@ro4mL#7x7p_na9^jG)bpZRc}$`({xs2R!!}b=f^KTK2fy*^(CxfR26YnPJwV_?UUn^ljpBKk
6u52_Sx~9==ISLj-
!+3e|)Uk4P6ZP2|1rW2lT%AQS|xIA0iG1RESvq`1thb`3s3=E`9a!@rx6?=D++QbQhf*pPmA`qtA|iB<r5Odi5gu=;%#^pk6<J@x
m?F5U9lNEZo`I`RAIhcIaR6h7kKK&yYHKVS(CdYge>Q<aUQmm`q^v2-
+&J>EzZCxFkc`AlUXg%_jSztO{`eaD@0k1jRDT08k+QOav340{W5^MPAUiah#2l8SM3d0MIZj0CS`)?1i3Dr4lw=vM(m-
xH^NX1KbHC0EWB-+R-0qDai|WegYhfT2Xs|Q^bw-
2fWkzlVln%XH_(X_IYu8fYm}8Nj^ztupwc;(O+170yoYVw^4K8SX_^p8r2nGEl!XB=rn@W|KW?{6LT<XN1vVXa_H?84D96^4G0|1
dxR5Mtr_Ykuim^oI<=ry%LRa>uP|;^``N3PuaBPTVIU5Q{7;jtOe!YiRe)r0jSDys0WJgn1u#iG$8T3~HUN^MEPjhWi{x#Z+(d}#
Wr+p6ywSz7s`4yY6A=P}2`>@TRzHj931KGG1o$So1i-
Kj<NBadN6iv{!^wfo;N;M>hhX8@%IS#cPcsRPc7uWHGi*nzo$2R%K4Hm@@lyjc$IORhJ?4S<P;L>Pg4jKz_3%wa9<VVTgmgZ^o>H
f)oE-
u#>q(i*sYfn5l*3{K@u|CSlM8nk8H0sGdEcfY8ZkUG1}qV5w1#sWnDLME6t^;*r`c{YUsU?^r}NwxH5|mSX%EC1;b}k!32`(uJps
?mc?~at+KkQyq92AM0`!4+Dftha_JAxHM1_2xU;$;8dUxm9>{j&4BoTNp$hi%nm87z;-
uW=FejgAqB#wZB!)hJUAcAEYgl2&|Dn9w3LOg{f9SD9f&2UQ0RWwb}LLv^*Dw&_{ji?!Z$GU`|k**6|Gx-wg^5WC4KJ^faN8*Wq1
DJkcO9l)42jsFO>l2_*1EQY*piGLYPjFz^YLGB|$*<;cVpg~X>ggfuKJ4ETSRZa&I5scgR|)t)363S9ah^@n%d<d2K-
4AyPXk1=3bp`JGjbUu)3cFA7q3BNqKk%FqYLJ!#)bVE4N!c;1`e;PoAR78IEI&rE|ips+Z-3v<N&m?MhBre2-
yxOtKP+}ov<9MHl!)|TJyqMHYCE<FkZl3o%HE>XmXz5i!2!8ZtGJ;I=M}b88Cy5u96tGY7i11kiWc)pncoR<72-
*SYbYTbL_||@Ph_Y<Z!W&Nh_JfixT$f0k_~yB@2U4K~uFF@apFC_{%;D$iqcaOrvqWM0v3fgJ!^Ih=HOC;0W9s?#aCkd!h~0be03
tmSv&Qh|YAVgd+PeDaY|5=>t~!vKM+BjO50LJ@Gb0-
q>1S)u1M7x`<5_jKsk~Ee`FQl&ViifXqAXBl<Z+eGRrVsy}^;fTqEU+O30uRnDzJkY%WgbbJkRbCq9Sf{I|(L`m>K51m&^GSeuXF
dGbl&~8*#x3lCRD3{|g@&@~1Rm~0z#le1v2#c!t^5C>s8Y8JU%0)c6WQOTZl;@Pp^B<@E9*C{WNfO~H5CJZG;aWJuF!4EXU_Grac
NZyWu{@F9qDbd)aoamwsg+wleJtx78gNG*3UgPMgxmclx}?B}VxPvFTqi(3>JEB86Nu2DVYd&Ko4Y%ifD#N8*wzPwFgq!e2LY@l`
0yVyO-oYve?!wQ9j@r_8tBkuEVKflpCVl>o3zTB6zmY<!xlEMRO3O{gEgGZaGao)yS4clx7pJy9G~nv^Hk^AwtMcIuYdj<VNDpJT
Ju$$UG~UhY3p}mS2YN`50;9mFZrBlqG8NOCO@_?fsM-aPZQb3l#=YGSgFxc@341&{a*sfPb9blvByH5D%$D5bLYf=^J}rvb6Y=N>
5e@(h>P(RsLUD<1`e!8^-*rONXgdb9P0Naj$izRSP@dqE<(?!KLC;c8gy1sLJt+`2v>=?xyng1iBT<&-
;(vBif15D<5Q(JfLy60U8T8Hz*-
1glMd>K(M4S91qGN`Q%}vqeYlluuv2ph5)U=hha>H0|5mJ`>0ANq8^A5p8O+K<Ssh)x`|5v+l@z4*hu@v9%f@zPITS_j;OXLU)e}
9IWw{R=#^Ny0(vg8Ii@)bElEBd6WicCJkfkDLo3mC)I#u6=B+-
2~3JpzbY6Efv{AE!jlJbiNJezOol_K_A*7}ZKC#Y=pMYPu5w`X+72IP>Mb!oh=LgEa{OF!zf-JxuL%&`qxYk7|A_R4f(uUa4D$2`
IJeR~T}_VykK1h3!zmNQtlKk5{K%}=M`V18PJ2=fy*O6?N4;U2+B@|2t*f3nQ0<S+of6i7W%5(KiU;OS$tlBstxAfL9GP2w4Fbw}
fDJh-FssclXt>3jj)T22JLKKT+20j>?VPtq&;f0E*DI!;76E)wKzWP3tj>P$tknJh9)D^$EmCJuM>5;q}GF<M5XINYs2azE1d5WS
6O%S3aL(9-p-V|;OVPsvaOCYV+&hvn<K8M9)hD0kJDXy11h+$_7-
T7T>Kk~_0^s7Ljlk#us3zL`(n9K9rac|Umf>%T#=c=zl7#DD&t|NNH!{2%`FzxdDJ@t@!DpTFWiUjcRvsL{#svsa&gjKKGXPrfIu
yk!NfE1DMZJW+OxeL-doj{%nu6?2>2a*<{k>?&$Yr_%Ykgm8Wi8wn1PiDA1{wn&s{&~zfJvdu(17M_uY;-
8Q)(nO85X6A!4>R{wyGC09FgH=FpYRzJ-;`=ffY1Br~5aS`AvK&ax+w78YC3HVEKFH973+=ZUvmJ_Oo8>o9(POr9Y-
3n&mlv;3?L#RD6_yCi3IJ3#QQ1Yf_NHpkOK3}gI|{+*%Zae97r9-
|wg#Hni(ipj1K4()l{ZQ8eKC&5S4cu}DXN=X`xN8yT3W>g;7d9(G$-
F^b_{Blp{=XPDd7Vpv$1eb!|>LnN3~ibYs#J}wtz~|j{ltlQ9Da5uzf5an9gcjmg2_^XFJ+>(|E=LfGFQyO8?n`b6DLJDUxagHB5
mgtc3w>8#U&HmUteaNk(!yPkj53e0!lu9S^Z7!*ZTpDN;ZRkf9<IjNzEZh4NA%(Ijt^3>3E%4e+!T(hQvfvjkR4k%gQ<lWqsK*_s
xet<uiyYzL*Bq*eG(`}wkLXBKYnlG<>?bD7_?Zf}1>czc@Ko8BgvX;1dIV&Ll@ae(yD5dfPwip!jg)EYms;DK~-
as`YJx$Z0mS+2SQ(M_oJCD{*$JwS}b0wZM>KoW~toMs%dRK@8`lY!p#MVl{AkJ@4c7Sio~-
0)_g3JQIE5+ffrO|j%FBV+AA*<?fJ*0_hY5=?O+rtz;zt64(pv*@$tN+k%dNQToCh3Q$p2)_96ix2x}|LVgpiZ8O!qY!^WPlQ@il
eNIngOQq@>fSI{SINAj*aOxGT${oyJ^beD|L{M=(+iuXs1u}{3!odQ6xicd9i8p|-
hQqB8YWPT+#plHa(1|)K>)0!GC|nZXSL`DI#>#j0vNHz8VET9taG;e`+Ix)qhYz2rBy$4^uU{RQe7Q<?+@(K3!sea2(*^V=q4{F<
pC|QuMQ}&SGS8RP%zv&z6mah#73Q*4p}@3N7b^#*hzx4U9NgWay?u?qCFz1UT=N)v|P^dknh^=Jye=5uc|Vl#o^7a+L@B?3Wp5OW
Us9XfR6l-Y(V{fuO3F;vh-|m6_<&9I#Ut5qcQl;IH9>RZA3W9#wtSPG6w!q(4cFwQaYi-
9u+%Y5v;XoY&M{i(U_$?fKR{JO|u!kLYVGhKvwJn<t)TP@?-
@gp9^zqu+lq;u40Sb*oVc+FH5t(dTpsjX^XbmI6AQY$Rz8g=Nd^zu3n@pHqsiwdths!b0BJq&%UIr6emzsvwi%w<3!&`JgXR_DkE
WNv)#*)yP%<Ta)H=Yo3|ubIi{L5kV&f^=|I_xv>OdgL-7B=XZi`vftSk#oQ-qnuXFH=Wz{+M8jLmmx_I;0wR3F4;9VAChkr>vVik
T{%;W=cqUR_2grrcKMa3ls1y9qWMB=BxAgJ4t<&rd$nj!05hJDv(;CI%@IDkyYK}~_O!pMa!hlXdX{EA_Z@;PuM{;JP+`J^GduzJ
W(cVP;Lt6tBx0J08f)Ub}F=AdDTS$1;lVdi6{ODfF=S;Y3r<bWf%_c;RC)+rIJBowk6?DLMVqbUc{L`V;SIxg7lNyoJf3P0Bgp4B
Qcid$MD6;_b(Ml`5l1JS&+Y$DWlU~+}AsgllYy<x0oxNZbg`}4_FSj+>8d6Jfw1M#G3?bkg@E@HziBO-
8kj??dRClt+E8jugssfa(#=h7Tg4~ZZ-
J`NcQ+s=P*YI+oefi^B{8?IqAGjbJau7t{9)Cm(R>FDu1v*1}vb_Q!nah^Q*rdxxEXrKl$=<-
E)d=O`5*~o9W4}b=)VYT+<$oOYVU0R4>pBJm84$~M^;xBEza%{HkEm4Inu95(C@5*jspgH2l#0cB~0r{v2*W*V4{U*POmSs{XDG0
wa3gtsQVZ8D4=Eqk_9#%4ZrNgfhx?HnKH#@dS#inLQGvZd3ezZ7*Q(A9xR+5NxrEd@&c11ojyoI_lZ$~S<D9&#CRP63fIwt5z&8W
D2XtNG0&T!hpNpzYF0@{9y<;5%=2ijV&IPBFZBZD3DPwFyKF|A3qoCCR3Nxx%2N~Yy197(S%!q&j^QU&Bw2SX@G8~Yt_WK?mG)MT
RMR<Oa6837Fg?|$-
kfuBQAfX1)>oj`XQ6<F0sUGNQ}OlHY=%TeSDx<GUWlN_DxjXK8hm;bwU9Bvqw*;nxHmp`RL3h~M()Vp8)`}PTQyGN*Ndwa9#s(o`
<3mmTZahKR3Kh%?q39t_xwO3R(rWi0#%p2wt8hV>^ye{I)G-
G#y5lBF!#WfpL#S;Ufz#h+JCD<dpHUk;bfFK@;Cu{LotkCgc)RR*gSyBboKNNe-XkyR&u<ovS(r{IxB!3Z)ueCqSfQ>=oPlY>@t-
E{F(p^S&vjG{kLZ60e@B*eB4;x?-a0Vk~rGr}LvDd>RDpm0X$XP_Y+(>gi-
f7alZD7Wgwa`p}@#&sDsp!6s8$~q5IoK>B2)$cjD>9XmCgYH-Qqb8GXOOiqgGM<J#Eq3@@%MHV#-*bu69vkG{k;L-
1d!u^^`Z{U&>3^Lx(b3BC7@uOQ5XB%(IbX8lCc9$Yi*G6EmzAB%xz__`^X2b4KFqHa(OXNN&IEx?>6b#xNsP8bxqm+K{hohZr0SF
?iRXFcc`Q$OfI7Pcr>N`8dWl{4coE&bQlej0`#?b0;=0$cFQ)yhJ{C(z76Fst}1dMMLe69z(2N(>ZWH-v-
+ItQsfB|j;L(LWN^9CE1j~w$tX#$rhCGQZ8$2O9f@X0zGZ~2OnD7P4g{v#>@jSz6_odv3mCUYGnRvv%CCL&`44jqO|m`oT#x%sG#
cZaZe`+<#$&~YrS2i2G(})+2uPqq1ipvj>4EF2WJYAVH}Ri_N7LF5W^F~To)+#dA*V{j7HYLy%(4f1qTa+e^=%G<E1k0`#!Za#8G
6jq3y|KKX!y<{nuYXzS7T!km->z;Jl}QV@z}fFR`$%L)5>!4$j#4HHhK(wj)oS0f_+3c_=FzTCI^G%q8z6#2f9x;1O-
^D*~>VeIFPv=)yHQRE8Fbv&=(mZlSkX7_u|%fX3BP-9<J<<)iQ@&m)tK-3#z5Y-HqsyOdYbg-yV^*<qT<fy@BfIK>iI)M}#j>(X(
oJ``R%u*F_Imuf8!7pUG6tSU<w_49P)HUkC3IPdVt>CM6Ro$N_ZqaNTQ!^jK~?tZhW@bEk)Xb8Zt)9CPf%^I3)W!WBw!GFr?zoEK
zmGOj$3z}H?^hHF2mE2Cl1Bref$eG7;2$ZOeZe4eZyQ+?|e2&qyuz(WwsS?X7)Y@>D11kF4eXT6JfR`y0~JI?T;b0f$VFj(CM&!!
+n^66Fac+--SRBSIO7TrHS(<5ow0rloF<i@h!nc2x9(}i*$t3#l6V18$?=tj>FY!b4+QA9#u-
BD%@)}4{kFZrUc6_#&EupW<qZph>`OS9{mGFTpiCKd?=`E@XohL<J;gRt&+x6TvsUOO@|ZBF6~iYJSBU&^WU+<SM9Ev^kN*LgJ#S
HV!VX6fOIF|uCq)YcqrBJZb|)dP+n3GYW5#wA{Pw5bxl7S&gm{PU{8fV$$1EfSZ5x<`bz2}KPoYzsy<_FJuYp4DFwYvI7%i##=Jp
P{{~g}Y#851Y9_$pgjjk7AIiAB)c^5mkO8vpFO}+Ut^u+-
S(gw6NV7I`S=@Li$j6YI)@vkzzpUrH))FlS<~0F_DP70o76v^y_>jP}aXrZlx#F^lFw>vLK&k(~0?kpe#xv2O)7EV<wARsb-
0rd^wwl9AjW^Qqt9Q@{ugL5qS3zZHT7*(C~QT2yL|!OOzjN`};yRgXicGk1NQ!Csan|xB$JYS<hlZh!zj5&O5v`k!p6}%d}*E?&2
}hh>_Rlq?g#2|3cD`Z2)#IXdxX0WZlIqJIc~K5W7!8ix9<ANsqfGIr@N+?N$Pl-wjx};B6rUt^(;Z7}j_Ctb0YSB<ivhB$tRn>l9
0=OCBPr2P7t;dg%5DEEMDl)f@l1S5F^^BO#L=35*(pb)bB0$hNQ)Lsbbn#<gM`UM)eXV+S8L1S>hfL0ibMejWt&J(wx*MUOu32v^
*^XKL#2{`<fAhu?lBJR(^%o~4UEHz7exYs`VZE^rYST#XZ6<rhB&0R>oBI!`MPzrs5KGYsy|#Q8ZkIX}lNVi;6UIsMS6Hb!56g~j
LR1PAJXOj4AZ^-lqWJm6_%v}p^Ex&g{XHfo^y**<|HSqgo7%C?2iLfDJ+l*KA6Qqwc8&XVw;X4t&3c14-
~mh(6heEC@&V$>XM=CFSI;>q`h-
@6`&fA&xJ@CJ>VP$mx`_On?x>obhgcoOaH?cx6(xq6ks(OFj*KAEnAVZjEXU@r*u_aS*Kf|r2}x(n)70I!{hp`xF8f=3Yx6zQ(R?
2V#_UML_GlMO*#<bgHB3xZm@<MUJQx)diTBhAsOftL#(^L=o=Bn+)Jbl<$dErkxrN2y^u7rjZd3Ed0oP7uJ=EJ=lnq6ObSng)-
po8A00ToYx>PE55`hrf4SN6-=Sa&~r0)wQLA|Cx_-Xnx~@M1@Y+1`u-
+y1HriNvFo(4bOtEu!VMRUxYQr|L!k;YTuBj<s*DZW@(IkWh}uOvlUu^e%1=8CN&cccKbhXYfNNm4#HlKI~&L-MhDn-
y$$*I1NY!3m=F>+-
*SPRyP26%pt@2HQ0~NyN#T~?$0T@ZmX>&53ZJv^OqpCt%GxSV9K9<ENNZX#6?#&j5L_n4MfW!AdW{U38sKcVIdplE!EoqM9<l@K?
<~L{ft6B#f;iN5K$-clSZ2_PO!?%voVUqyWx=H2bG(3Qq^?pQLQ(5Y|1MqAcSq3Ot<I3?bSMo%uKTgr0_9cnCY)d*HGeg-
7yw2CY0*`x31Y*>;ls6{p#u*U4R}}-
DG;MlII!aoud3l8qv93EaOgAD%Jjy&^6sJo@hGEv9I(=ou9Xk61X=R(Y6kzKvKyB|E{YAnqAWKbhWcpBlQ-
nl?@9DptC+YY0gs4s^J^J#;SW2d26Cb9rXf-yz;=z0c4=H(mTlUg-rRD5+B8CsWePv24K{P;nxCz7L2KvP*swG$W@4=p0-
~tn(xATXLG>&XEC5gV?$L#N`?u&*^|Re4BWYCzQJI8b>dibtrDRMGP&76)OX}be^}tr6M*N`B(|1QYVo+9A4m-
b17=f=jL(Eg9PZFv)hN|K6qSH&d1{*3!LqI>K@l8<G*d<kC!PkB8%+jielG&~8>0UK8r)%p!gJz!Pu;l=jJy?gZEPLQV{3>(CPnW
6nF-v*CkmbQd<BDdBA-9q-
>AA|7h)pN$mdC0U#!4*Q;bTI=yvwPn&k6TfMjAAa=6Z+b*ZS0U8C$pM9vb=?pZ`)8BLLZ@*_H~YurO9`JeimcjWYedR2wPofOT-r
Z;Q7(hdez_3meKTx*E&`C=#?X>7~V1L$gR`OtUsRernN!^AFUEpwo1c3W8FGVR1Yq#WtVq(wIn`p!WnQ&nJ?W44WXMNLo63>OER7
hbD0avYTk5z`$hSRR90+*g|iwrPbkw-I;`=o{b~hp(*R$FH24Bys$@<PEB&QmyJeCN6;4;9CP1%{j>iJdY5?&7)|-
43u?+$&OUei-A-9r$TU;_*yi*(^u!v4-
bg*9fZjm#WaJ7~bu7}`4Ip1u_Z$JIaeg0TK;5K$5UrX;Y^H2w7(T_qQYtzUui}RfsJ4uFcZfK`kAJ<Vd1uHGceO%-
TmvmClXLq>zQ|U+rx(Rx&+x`!OFJydYp7_6DP<&>=`BuQef$bE*EgSGzMxg0(kb9IrQqz#5uT}O7U^u>So-HwifE)n#84te!P+CX
O!8V>ndI*y2?)08m6+54L<s~+he}8(@r4fY{k}d*Ch9gOh%@m_y>y~Z0s#=ZBxii=WPHG)4o4oY(MBQ20U}dTxKc5nH)P)fRE_MY
eUD6HES*JD5<HMrdAPzKXv;q|Pjo*#YuQ^MUTBCH21MI8zp6=$(8^~7chwsKj{)+b?M;xBTYkdt;wYE%{*xy1Hljf0rj5~h85n-
*)_mGh(5b76<jVzSr@NRX?THsw(8JotF&YeFV(<pbj<>>@t{>Aq5Sp98J3QNe%a}Gc3eS^lSqHV%W%mu~TiW5+1YV}LE-TCmpq%L
VL`sG7fyXl4sM~JC))Z$MJr(SbF4Ame+;;7z7Ko`75XF-
}kn+8{z=vZzQ&%9#j9SWxORv~na#aW4eEo}G(Zwi738?b~&lmjeg!&+>qitj*jxLwCP6>(lVig_@UQO`cyl-
52Y)v6RYQ!C9^_#!%npFYE`CHCcagUift-VPRwx8XG$kWXmT8-5`@6DY}^5#}R&|<HpBq^F1l&>W)3-
~sWB|RYQeFfMgf1+ey#<JQdynk0{6xh@c)p<xKaapFAG_=~(Q(f^P-4V5I>WV8pq?_^<wAA^=MdDfy>Ig)ndAxB(s@g-
kTEuB#cSJn2r(XEP&qog+1y1Yj>B36*?eD@Cp%-{J%Vgtg&h@VN-`dXLX}-tFK57TTJ$l`fSxw)0^NLk^-
yD^na`xMNN~t?3q@<tEF#Zo@84l7E<yC%@sTAib9)-
e%YnNHx7T%WIY5X}Ky0<DlvMO(vebvZB{vUrSw!ZbD@Mm!2JBCfF8@Z2HH1sV~+?sDMbC&YG1vwsF#uR>_gB{6M#=&l-
4i=&?BFa(^1c=T|y0xrUc*rvK@dRJECv(E!i!#}6Mn>-
0t+=^LNLeZ<WoDVrlN<U`<+8hh^kcEtfdeKi$|}W=mr#Zyf6U`X_ZE%~>5$&Cl^9PS<DA$U7f?X}BU&W*8c&Mm<lqY#pdmwIVVsk
+1O@OGqnc&sLxnRI$vOf(70Fv!!epW48d1cJV!3=CipP(|cUc?Eq8buy40<J%9kJE5kIXBFwFsq|Bh}y`?D9Qd{y{SAURVd>QL%e
B9i75^12IqOdbR<m4q@(!C3BN>=omQJC+ooo5?7ZTR8-
?W@vX*oxnqE<m3BqSgY_%)S_57=Q*1u_#~k^prtY^A6F%;47~YsN<=YEyt%<3T=%DLG1Z_dDTA@(HrMQ>!$?rY^1%j_r)FZFsWF2
DOG=v7Cf*5(3>YaV#HNRjx16A?F8Ph!49_ooPmu#kvQy(3Cpu6=@QA@P52P5|SJgxc39oEScPrPxRI+y7#A;|7sd=bym%j}>xPB2
`iw^foe_w2`a1Z#IJ{df<4So7vE!j!I9ei02EbQ2}IQ5ngojtADZIPwb<<q3`M*A`1B*U;gK;gAxo_Kk268qGoddgQ(d`YeF+9Wy
YgpTIJm6eifl=8zo*c^ZCubh7jdAP&%Q_%VWR2|H@W6cOrt_l|YPJ<7yNDutl893KQTnAQ?H-
^FPJhnxGtdd59s1lVitK=)3uP2^ix?^RSf-Byxvk-
W7;>4D@~DMOLzh2I$K1|kDxdTXc<f0#1u$++Sv32YKRCmi}dk>Anl=XCsmoCu2IHPGcUn<Zr_p&M}lD!UOGTjNC<K{Lag%n9|-
+^s{I-RtTS3hsB51S~`;6utY&&z<;BnxwBTz;M|G6rJt=z6|yLulm16m@?-
YYFb<I9Z9I~+4sJ!()Vw1)o)2^dy9(mw&!|>5v+rie5c92Yp=7EDKxdoSC{P95e_U%tNR4fMaq3cb?06rV0WP3+p8`L0CLJEliBJ
{Baw{0d?!<~Aizef!X588GDkD7HC7Q{pj5g282|f1+9ZjTaXe0<x`yd><84NnDx^;2X@!U4jK2d&`Sj>Cdj4@Es0A}Xa-
4Q;N}nX?2cgYI;V>rE8yza{dtV8abK4@KbS6rA5w9MT^s1;@JS<<XKO5~_Zxh-Fbpp(Nqf<}XK-XH_CCl2urPg$sk&ySsV;e3#d4
dguc)@faDG1gcPr!y(Mj06BxMi!aa7h$|`ob+X92W^I;XaIPN;ph2MiHWc1_tZo8@8ri&$oVAYP%btIX&)y=c4WjQ&siO5W^YQeD
?+PM?w2VoRw3Vwno1S!}sw0p9^>!av;xD>9(S`Y!BowBn)Zdp!AZ>{NQS!^dh6RItSkKp+iu;XUo7mTx5ivb!;GmgIR>qNMMGsxo
@y==b~@JA>0G|<=ytC=L5@qnT|uO3i>>SznC-Luw2OeA#SGOJku9+mBC^lKKu{~nFO?^^+HnKcC1C^i&MMCCAt=t$|I9`VbS--Bl
4bW-T6_~t$JK3G@t2263(GtU#3<sKs`A=IeGr-
^XT>SXP+IviC!Q5;5a&Y{>R6<A`&!gJtkwimyJZtwywT>nSE7;WavUuod#Yfb)f4=1na~4u~&-e$Uou6iy8j-
ru2hjGO`=e5S{dRdLW}aN<t*`@ZsK&eJs}2^W;b9OHxsZMhAvL03jYAbjj3vO?DZW%+Z^cws~o}CDozl1mHxK1HsE|4Gl{U2==ad
Be{W0nb4AH;yz<g*(*E8@W>p4g1zrw1^aELI^Uw1yVQ^a>m(@-
C#s=4!iSuS;;c|Q!@(K{AucO&POG!cn5cyknd8dDM(90C&6yek!s1THDe3uE5KCQhuY<Ge__76(nxWa}*#_N-
$JeDfg{J(W^F#9(^rZ}ZGbL-qj)k6|b)|KK$42HEC+oW>6C*c?td|h!(P}_$W=qq1x>YDIcVox$nv6443A5RRB~J`SC;2jm^r%m7
x@$gdp44`dA!^)`P4o`AE~&$oL_@y(w!TzB>R`Yj(JOu9MlQ(`?}kUl<pivA7SzS2Z4Ez4l5;}{v7L0tGD(tWM}u)x9rf03WSezM
I<NJ0N5`TvEt2x;0Ui#yVI-hVz0j)J;`*qk)~W)MIoa<4>3rSpR^AUr3I-~@51b&Jtx$p$?~f6s6n~pIF%Acxp%-
;63?)S(wSu55g0AUS8CJdbNZXzK{0e)61zqUmXf}wIB(t?xF?OYH+cL#gxd=aY@?`V83yqfqG_Z45uA~xmv_y#Fzwu;p4~3k;LtA
gmo_^}l$<<3F+*EM-MH2N(Bb+MojSz<V(fZ!(Rw8Xx`i+<7z_<-@)#Afl4y_07?C~tYn{FF7Hq~p{*LcwVu6A_TB-
{JEHt23?ua%R-4xF+}-&eBEjx24jxkGP!Q9I}Hyi2+(tVqp@-+<xHl}q1)voV>Z6^6G{R1rEF9Y+tjJ2+5?U!tS-
g!1jUb||&KQC>G<ZVW-DHc-pHxFQq2H07&#VzYi7u|gv=P2Ae;1^b}`3_jNRX3;Ao<XetvNL;S1H;p@Au&{)ui@e})DGbntZh%aX
@Ze8j-
Z{d}aMj7O)z}DZR3;U^msiHET|ER8EtwAxCf6!3*Q*>b+8*7G;CVIKsxw>~&UPsKnz*nWI69rf<d6mum~S!DFQXaY^=t|ZLcv%us
!yIDzxep1`C7w{7uVW5C|c2<bzsQ5(pQSAV2As3pa_rXgo;AtL9Jm?gYHmy>wsk(tz>^|@$Oe&{ljm+a@e&#3)Jv%w|cT`x|Tc|B
>dzld;L<)Lli%qXTwGZ*7z1qs~QJ^<&EXJsELfPa!>_JiB89xWrNxNpbftH`saVq6*8lH#~xY^)w|$wBR)6cv;(g;Za28l@sr%%P
2&J`{q$c0(Y^c0-
+uG;FaBGT{Jgkh!rumYzdK~%N53H{Sebhhq<O%Tk^iWf+@!swNtx@Q5uo6hzZ5Uk>9!~Qn}C{p&}&#_?hJpCr?(19ew&$ED|uGC!
h?Eq>ODiu-+-iWlU7$07b3T*DLE`=OOD-TH`=Z$H|2-BiVyl-Klc?NT&dp<kE){*%yw2-
f;Yp1O0LlT+Q#>zMr_C%pax#T(u~_|BQA4O_}eGwtsAx@V)T7!5^Xrz>LB%)tMxjP2f6!HbsfrnbotLwubOrLWAxiahClM6fe&At
!S56w4|y-
Gb5%zg&&e$BSpO+9m3{SQ6J~q*7Br7gUOCn+xlkwBt7}2gT>aATLRY_y^p?74lGop5J{<G6N&zIx>~|v%c6>wUL=K$;S1xh>MM#j
}tvAW&Y0@jtRl=Q?x!Y6m%yjeY%&Rr--1LQwfp9NW4TO>LmM0^eYdZGzE%l}pNfsu4MDvX<R$InTO-tRBH4yGgi7a50z!59)i&yH
##;aK<-
pPDhi3LHvVgV}Iuj;4^)a%cz%<T4*YL6R^*Yv;HXj8$BG$uFx(W>f3AP|;X;$*CbiY2LT91D=mNnD$WQNNai{x48V0|XQR000O80
01EXHa_!E6a@eP7!3db9{>OVPjF>!L1$%dbWCYtFH>u2Y;1EcUtei%X>?y-
E^v9BR{d_<HW2?`Pr(ToK&`TtbY0OJbGD#yF{5cxB*w5I3k*i0Y%UTdkW|ui8?blS8}3PVca&r)c7tI8EQ`GF<BxY2hT(~_X>}(J
yL`7eJx$7tmC}h!IKl3f+f<EXMI|z&*Gy^aOp`iQX$uQiF}IPdHdR@>Bn-nK$l;r<R(azZBUdY?%DOU+39Tz9NG=H4y`oyLL20)%
(hH;Ev=G)x+e!CZo}(6SQ>dGc`T>@n;2vu7((f<jN4Gfd%{_>+X#Gn%mUJWBN@S(dF{^5+#ae2&l9_Uq34)9B^W`O*F^(2E1f>cH
DN1T#fGsA&$)+kLkJ#5NOnMC=F72%<3L8ejkMrY``NisV@qV!cZHF(vdG#U)f=uRYwUHu|hC^1RD5tH<5t|$_*qR0m9+fjsPT-Xl
N=yE2lo;4kH4lH)VZ^?ev2Ze(gkAt2Bb1fwCs8zVZcJr(SSo8VIlmmgKV^^w?N}+ClLkB_30VrIkz>Y&9upC*S|D6q)AD`;nHWeM
v4gE?<OSBpKKI;F&k2zMDo9`}j?WE9-
45B1WgPNsCuAQ4z)rI;On$4B=HzxX^2{cphGWWzwk2(2nao%r^?<ya%0@%l05ihLj8%r=<+17$EcPWg2!81C%YpVu>e<pXGG?}@o
Tcw5ATql|%=nNH<Wqte`-7cTTGDPNZ3;=ii!{X))20K|&<fIychEED40F$|EOG#Mo?8h_3UOPgQu*&O(mJ$(M1tm-vSfL0j)@B`U
$wgZAA9E2U-
vRtL$*5Ul5nZh3Jc0CY+OEhHL+?9XDV!qnz6z0C5c8fkHpr45e1)g)9BkV7CD?7_xv$?b@=*u6zzz$xFqRar6Zi}P}?lDC?XZn-
t-MzqJ%|VN$83%-y(pHX@CtaO1xr}PhX4@-0I2&I&Wl>H$?#`OgG$wS7P$%VDkF<8UKDd=@-
#gVNA**gfTko7f0;ni>GRd(s!az8KV-%GG$~61@nPawdI6P{eK)dwVfFi>%@v&uCVp+M-
YgHkt&N_N$6B^6pq24)KNgVOxDuz&^v~862G1bjZ#}SmM(C*q5jqf*v2-
vgy8Dd%3weItczQo7=tHAk>`+o=P@(jNPNYMBBUK2Jb&^~<i{Gkgd!wH4puok{O7N~Q5xHw5x`??U-
Su#1TDf_%tF={&ygQ>p&a<pfi!DJ297;knrYX|lT%s~Uhx>NAb{AbzxKYvknm2*n(~?}DCx{Y3A94}^=VnFJFLVvjm`?$qRhgSAy
b(FkR(kSsH~;T*zbK_9(VDChMLvc@%#C-jdOGzvA*s0{#NQ_e);BN@nN|*Kl?1ta{lwO*BHh9=XSLCZ!YZckBsk7_nG~Z-
Z=ouRERpwXoA^-#+iq4J?oIIsJmMjiDbr6I8lHSpz=X^lpj-BJN6bT?pfvDR&YE7y|Ky^nxE2*d@Oc;Nz8cXVP`DkQIy;ZgDsecZ
)jYEMgs6?&lrOF(oW$A6$>4VQA_l+Wz593IDv*ixMK&X+sy{dFu!%v@VLhBq!1sKZ$%SjSN5TV`Qet+<)$L|coW0x2sl>qXn&*Gi
D|D%Dq0Yq&((fSk8^y|z@1KEglVfdykRiP+7zR2yN&TlkG%1#u~*lS)p17~Yi+^7TXe*OiWd7OfFo7AzL04HgI1+!9qonEzEBsVc
Gbhk*Sj7@U1O#&f`0)}O9KQH000080000X0C?6_<pmD_0OKJ503iSX08embZb4^dZgfm(VlPu`X>4qBFJow7bYEd)ZE0>UaCxm-
?~dC>lK-x!XmCG_<kirBvPqnA6u|b{IU}}X*ptN__7-A`Y)PFVyLs&9$U+hzz#?z3@3Ontmq=dWp5%U2)ug1!WZ@5IAhy`-
uBxuTzbYonvM0T*<GFRpx)8g*jMlrL*1l7^YOJ#%n$Eh7x-_-fbh=UHR!3~;e52ylD7`T*=2@0aChxv_@$%*J_2XC1)Iw#n@0@95
>CGRXy?grh#hc3)U%$qN=|tgA_DwL%jkb?0J56F-
s2abCd1IQD>4MU(l09LrDhR|cLkp=uArpd)4gm*3fMlwyjdp!IS4~fQ=W3;$;~y<9;AO3~X-
)T)Ws;rUY$JFilHk{xlHahH!9;op#8s=csf-AmXOmgF>*cfmyu>BDv$M0eCbS-cL&v1BKA7$-s9L*C4-
s?qN3WcZDq6$uPwWsq7!Y&2wx#krXS%uaE%T$R?_r(>y09JO^W9!K-
I%#b`phSj$0r(9JKtR?8&u_;Q9B#A%(7_raqHbOCL1r!ds7x*?&}LhJ4;>H_{*t)zex3^t-wZ?an3gBOzS)R-
feAdpq^HPpBxJc(kh7AD&65-
?RR`+U3*`h*S4|IR1oxczf+gsr%LZ2Y#Aq$`?>nE_A6b73ssc0g`X8_O6prdUF44>w30XTapC;c({G-r72LX-
%~fHp=^TELLYB6opN%;pME}ypU>xj-7rF<TPWd(KCc+ms5(3GoXmg7NrmDl<mDcl5>$fqs^z+-
`9sS#xBFDAb^BQ8**s{|Wmmn*IM@-
)LvF#(7gq~_0qB8H>4xC`FIWICVQz00f32fWq>#sofMMFvtYFbDz4hpfnuGYO1Cn7;kcI2_n<GwXv*!pyfs4(>#-
9=m4R=XJ3Z$dFs8&4hybF(a^uS`C9fJ@oNcoF>mgL^9E>ZxuIzA`P?vWxro?%gW}#f2GLo-Ax#Z-
#(y=6w`jEWi^cT6_*CG0+5uIBssMFN#OlcTJwOGvrE6^)5M&+QPrd_d$;Y2wM-&{|GYbZewC{fqbyPnvw>Gr`cd<4s80-
ng8jDd5K8kG?%N_%o&ct8wPe)X0J4I(jhfQW_Y1&<X~CJegq$RPqATVF7nAAa`m{3khR_;VoYboyg>eFiKHaFLxeUumfJBi9S0qS
*E!VCsI|6r-
;q_3L5!~GW_pD!bWS7lfrJFwQ>3GwLhPK9Ph~^talt(YG`pRcsds!dsg>;d2#JG})vE6tXm;2GK2BvY6ogg?>MOOjU5FW7O$;1Jl
Vb|uEzE#&a}F8akb?_9B>6eatvX~!a(37fSEQsC1~XKB)8hS3`PH{bde{U-&@mmM=v9xrLuErEg;LlUV-DGrOO}HZb?SeA{M)E_(
9o5{;Al;dt@oVM$}L;PssFfq^-
_htX*BE)_3p@N*fyq`%hL`n(U}GctwfKztyf!LgSt@ae2t|4PVW!<Nuz86IP)}PzZkOtMNl?7wkd+P-
iuAwJt<Xc9BJ}NUtb|=QUSR(lJA`{RgjR;&B|_i--ppxM=P-!g5C#}akkjnCPM{GE=UOqaf%hbE<1G@A?Vb+hu0{{o-
o~9r3GwgTU>~aN#K(iC8NPq1`Y(4)nHZ>W-
{27Ew4mx67JFWrGx+%zq7Hl!@eXM<sh6y&a9ET5L6w+AXNxe>nQd)ps<%L0`D|+HJ8%8V#ULp4sswW;JFP&Z^}%E8nZR!6|tIb;1
&FCjY>BoDwYGm=$fgq(>zihTe_V^#()%dy{C=7A<7ZKuXdd$EFqi~?0}%%IN!0)q_+om?lcGm3Ej7F0<k?MtjVM(Qt_Vr`ywzQH7
pbtpj0w*@LgJm&{*Qh#{D!U#o2`Y3J~ph`*fs5sg&wP$iFo4Ikvu)lsQf73+$fFW;s!raP^wf&%8aVFG~*hIeTy}knUuOaGI&o5~
DCBF94dlY6(>@$=7%Zh4G5^iu7qQ#(Ig=Xkql@<AgsN6tQJ6s6$mqyH7;h+Nv^ccw<?RCTv(U&^MHx3MSpXPyi^1aD;JzY}+#`sL
WdTbzD+ZEHzhP0NL^i>CNy4B#3Wq`ke|+fVhrqD{Cc`xJ<8bj24j?00BfNg}?_f9P(<{S!8}7n~mNeD>DjNbzWB`k_bIecvAo}6o
R{=gb5>wWK*FqO<o=0Y|2yN;x|3)!$HLSwpUMl3=`6NxXmk%%`qMADv;teiqTAse+V{4UB5)ipNJoQI6=fPbi4RX$)~f~1fCYa=K
p~vU709Sx6^XkU?vyro*)JuAWLCCMZ=OEkw@0$Tgy%ks5U2NZO*lJDX5>!F~zZ2zT}nVa(<ww(KuwxaVg!+Ky>iwUtLLj>sak`bq
6Kc=&sx@vTVGoywaNu!`5rFc#e=TGeFcrHW#Tz1}*`2L%$MCH0R1E^@7R-
4jh;fY(%A2l*jigU+o1n2(CiDH;#Cb9=AO@J@)#*MZKjCP*X=6rMzi^AT2r*R59axzabp-
2DnK|Kda*+q4N_9o362p#E%Tj{Q|WK6!x8oKtci>QqZeINF~xD1V>;&B2Xc~+gXlmPGPPnA*BW_fy>*Z5#!Z<b2B17zQ=v-
;<D?_(Ab*vBoLY(AT()*$qbTlp#ut$?z<E8i)J!)WKRiNj6L=d5Ja<YIvD1hJA-8A1>dfBovE!})za4=&;T{e-
1%V@0P3o5FUT@{loyLTcYgWl=fA68e*F0#KmSYp^3yMW{rR7F?i8bz@1+KF1eNW!)2Ok&EPG_F`=8!N7Y%$su)M7`U5>r#MKs)x3
ao8fx+q@0;k1??r?|_<Z@+wYiDpvT_s{NsbpOGFPd<D234-T#>9Pq*!>u`I04g`lMTl-Tu@xQqbAvb*jgUl4%C1$D3!cI$wOA;Ti
p8HcIo*lp9oZ~rlr^34CW!nOPA-
;6F@m1LGiu|eV1}+0jAxQ<PGl7qxkX%@`m?>T>i2Z=FSDVPXEX#rO<a6Oq)Fu24+996HDdR}(7hckWn(GMSiHq|a7B5Q=ifE@ecD
DUApHPh7?mMMaO(r~E+n&*vi_tyOPLD6(&Xp}mZX`2wHb$=l0X|LGE0aN`x;YOO|uR7F#%bAK4;8*K$h57!C{0J0GV}_-
_6JVw76S9SpJoE@O4t3y`(^2FpISz7TlByJ|;f2O%mq|0$;BZ*XO+U2F<GvLY767hBt7j2DDs8pP0ri_bj>kiW=f_+q)|`zI0@;7
b}oPFQPM!T5|Q9)*iBaTEL|Or}@rY`>Qc=M16&@qKjCDsMKM}C?bhp4DDD>f{sUv#9k(foXSDu1iLgnx}25atZk}c7RdOLJ${5V2
?4(vlO^@9Z&R`*SsH-ln~4)D{5N?Ve?y3RNyc7$PPqf(M*TfK)6@5yP9loO7jrh@s5hx`<01@ovNE8(lf{i)pDtJibi)$enhfC9e
po{Lg4UiLYCH)*dP54Tw9jje)G?GGxL(2P2P3aiL+Jy#p}gdC#aOByNpn&hv@tj~sZKj8Qm|V-
Ai0~C5f)rsP>F&qRcN^1r?MjLiz@!4>)t%;Isnf{QVmm`CmV%v2y=G0h7>7y)U`Fc8<#Gq<cS=>>!6=1=ltewal_uxcJ7gZ45oBs
I5E4pF{O}M)NMR-
^$pRvxRnPY5k|l1fYi_)<Emc)3DO#E;!#WBKDe#>AQH3vK&<j6jR^?48;U?JqjBCuS{P^)XN@^4koNVpIcQbpEQ|~&R4PNiZVeX3
2RFmy*f)=X#i<Gyh9qy5=Mx7`_~h7sWl2|+upOOTJMZ?5@5co=A!R4B&p<lJne>QUQkzAVvV-rk8F|^bDfx`t8!q)$@Xv9;urtmX
b&?*@?ee87R-
JV>m34HFgSJo&8PuZXKg8xYt`+EXlSJ=+i^$;^F8o2qZ~}5Zc7V68Gzuur#QIk_@;HYb7*e&ItFgXFuM5`$)^c$$n?~=tB&51H+s
39oBZicZpS4@lK<D*XKh=~+@E}SU-Mbme&ab5~!?{tO){v`F>kDAtjU_3Sqa>U(8%NSifoxWNj7aY3rSr&LJKa^XfEXi&G*;zoHG
Ukrw!soimHg<X>n7GTT&J#KL(TU&Co#A}Rnt5Q@wDr7+w#mX_<9Jk;Vhyxn0h@bUWU(y%ko90JQORqfF5r<yqv4?$WVi)+<&KOHj
BmvytaBtZ-kn>9noVk6C*tzzflEr`IpE9QDzp-
AAP@)*;tT#h-FSjQtIhx`0~ae9?v|H3tQV_&vjDc(YFE`hcy7<5&toM!+nNnU+G<0_Z6eNBLOn`u1EvDrUf=Q9kfuUT-DlLsp5DF
RIotB=@h7-J_tf3@CYr?<m}{Yom$cS{wj&a;-0oc@~tBD4X5T9#0iJt;8-
tCW+YF(zI+E<|J^6|KKmH`$fpnH>a%+fKmGXAj~+gF_`~D_f-
$=b5h>9E=F0Z;jVTW`klyrTnILe#@WDOD!vy?q^cEmN0$)sqX^KGnqb-QS5n3nM{hBf;)tAoEc$dD2z!++$k!{knQ;)Mv^PXn$z;
}?DX3V0>1Qn3v`F(;HWU{I+L7X#BX=FY?-ax3~5$_SN+QSy>K7Bf_b$LaD@!G>2r~U1;_%Gk{0GtARMJ-
_3K;4Ar!FFEEQeUYZ&utH`Fj!gKfxa4qM`>(KG5~`6h_XYDfwCO9TBk20=vlk{5s9P^o)*{Mw>ib6d>==5tRpHu_L!qD>)-
+`#3PCl3ZAElxMYEw)0$%VP!YC%m++YABY`MR1Mh|p*9>tGdMTBmolkR7w7!=wQ4xG=OWbFeQ-ZpwNxnmp-
)au8<b7$to~tj10r~hHt)_8IQs+2G=eZTk!}Ij>&Z%sW;J?3zl!*Iy8S88uH{Ol)-
EjbYcN{>s`(nmlN!@9oyKPwg`6Y;^QS}$oJkMuTWhEa`I;8?3!t#d-g1<0Ux9J;-E(CepERSQ1#-
~`40mjKH?UI6(R&OqH3rbUnHSj<CFu6AMb8s)WmwuORM3Lm^|4QJ`aw?6;)7QN86=T-
{W2uejO4QMKOVJ1Xd~$YnHu*nLO9KQH000080000X0E`HJ-yjbF039O$04D$d08embZb4^dZgfm(VlPu`X>4qBFK=*VZeeF-ZggK
|WNCD7axQRrjatig+_(|l_gCO(7Lt5g)X8fjXOhT|ndppXMv>)Ac1<*i?ncBW7=V<fy~wxc-
U2|f+fGirvBU>ZsJeCQR#9hXXKx1E^jEf3whg@>s@}RbsEzZ=)V8<nR`olhe(p?ryESdE_O2cpQ=FZhEfybtxcl&7_0#Q-
@71^J%;6c$XRi3B^JnS)yZ0a8KHS|u-
u?U&9=lj5{5$&;jC$FbR_X9$YSlZ{xJvhCDcdg9#{P;Qf9*|ME7;PT(0|nsW&2>7O>wrkOxr!a|HmWt@#p8~4<>XD3*dBocL>Ix2
i53yJHXIFy>qH{Sl1f4f8+sJq*drlWjD4`?xi(;sc=NE#VO$sdb3}u+Imyrum{!ZJ*<bVYp>gCS1cC4Db#ls+jH&U249&_C>|WI=
%%^&*I@kN+sSWdm&$I`-t4*DP6sh=ZQ!J8XDYghVd-}k*1>ID-NP+%Q#R>zzk}1d##Xj(4yyC++17Y(eHb0E<WH>%gYEUYiSHoZ-
tF_wI+<Jz-qX=o<)1iXq5f{X-
5k;zFBW@+ooO0*0lV_Q^512=Q{LmLB3|XT7nfzBevBJnQEyF9dwsz1lpFdQk*^E&QJjS9{>k{Dv^T2!=&S27=s#-
P7Tuv7Z9KmH!LG|GBCl0h4eKY{7romzrGncu@KzJnuGJ0VU0Yzz`9j@B{39yxRyi&xd%@=#c!aOSOXWKodRdL((J8WsY3BlAe?a7
aTd2DY?jO5ZEO^$o;gw~In`@gGoSoa78Jr@n<)HXc+5H}g0XN|_+tdim2wy+6s@&i(F!kAZ_1B+&e7_{d1|RIRQQO9?!%~$l6fe4
YDwpX*1438Z@T5YevD$Y``Cs+EqiqP8x<B+g*TzFjpl=qEyK;f&Y3v$yb<X#S(UzNXif`rjf<Iqe#&@u|cQ6*Ic){yS^@{%$wl^M
!zPP-
+kq7w?NpK+#U#s)4h5!7ruwliBTwIESzWy}O5TBIwr{(#t^S15fwadjK`4KqmhF%S=Hx2P9866~&!N9RV%oxtfbwsfF6<8R-
NSwo?wX7DY<AC_$tjJcdovn7H6+D*U(HcTx<A%0gs?fVmmcqj~>g<=D0sNT)$F!G-
M1mN0ZfI(Cr>cf)@xcj(f94*%0lLEKCK>tZ;e+f_gHdg(nF<oj;w<B7JD32V^2uddnJEqT;Mgq|>Sc3c?ZqR0(F-I+h6E0~-
5{vb*3XePgaw6P2Oez8SS}X7E7ThUbeLRjh+Lfr$PtX#puGM5{ZEe{i#;H&V;zu)i?>=ZR!7Q{z_d6PQ+W1<ScN!D6p0}4=XhgnX
nM6nRUik!X(`)lXJU@a`9Ss2J+^&j9Q+_>eJe>^ZY?6y>wXC8>Iz{&N?cvVLNJ>Ay&bt!%rDfvH-HRM)ZxBYopCrXDpWKEtN%i(=
DXy3Ij-1GR8)=8o~Y5->&5veo+8HyPfI+Qb*3|dX2fn|{azvt$N!!g-
!$$ex|64w$_sd)nv6vN17A`PIWou)^Q>7LusdBik06~w`!h2}HzV;$)?gpOm}yx_S<=S4kyph8Gh<_<+98%rUe_M{*P95Uz3#BLo
FVInWAiFkPh~!OH73Cw(!3$eTZ3c@8mz5upB-{{O8*>%#o`ZR?Gso=s9@)vezxS&s&XJPN+oxURRm1fneeFXW&=<N>;Df-Bx7sSH
SWM<kO(iC40{_huN%TH+wTojM3CzF21Rv)VnPZaCU&|XZKWl0;YEk6Ca_n`+reVJwdr3dHP+CBwd7&rbe;8I6kE$kbta6uaP$EJ_
z16Wz23uN-+VJ;ta-
>5i+fQIF>1uIc$;O4z9WB^sN10K>yp@R>xjy7&g$1?&bzrxky8=;35{6zKr@l}DAI@h+BL$N;6|t|sK5gr7F)kjk6r_)I(t*3Tlt
0RxIrL!dsXf0l_<6nK^x!?6oxeeB=$<0A_zELh@69h*&(!YEZk@gD<oqNbu0P;rL|)qgKM6Jz#EnpDf~6|AneHANJ1>J0-
jdM%n}Je<v5~1C<sx)hFh$MB7w?Yp>ju>ABCN3nbPrMXmtm|>SKzPhU8WNHvP(yJK?b$*Q|a~17Z@3YOz7&%9A;$i&)~YCuLnp-J
zTEvY;F)SF$DvYSlZ}gmUsx`G^Z|qesdpL_oo~v&#otCLcmxxTokFapvU48^P^r&t!&2kYFL0Ju5<juc6*UeUIyVBNB8u6VK(t&<
d(LXBpX4DO|xCCA;mkM|la{4N)lB6vO}r+(DAbF4sIAa>sRr`oWk^-
QM3_jeSH8lrV#ICvZA)v~CDhvLH7~y4?pNJ=OraO!5VajfD<^p*2>@hOQCK-eRFvBpifa<UzD2wym0>PHAu(Yc81ojmDw5+Yy|g5
mzZFE8X|H+U)@b_)-
i+poWf|z`8_<pF@xCB^p$w7=FZMQ=ljtYElSMuwyu?=<F8~9n%wlElFxz{!utQ3{6jc<OTex`#B<+Z`9j4l+i`#lzjr0#%@e?K%r
bLuGFhnx0UcrGW+J$t1mEgWPeVKQiza(sGRRss*5ln<Kcj=LD}!LrH#~p*T9}7d7(*7c)SFJ(nhObKN~D+_tf<|8pXGBR=FqBhS%
z|@ec3nmLfzRi0`CCO~*ho%|K6KBUC0_FTU$QbPUdf1O|cSJ?LlYyvd6qeG75ZyTOZ+654(?qo306^wVGC-na2eDVz#;Owk3^w~|
~saZ;3OBc?`B1fmW1QMLfbkAM4sLQ(u5K$7NV#8B_HMp8jqPm$uCw3OMsVnd-
m(0`H)r~?u_`<cJ$BV<g%59v(#nNFULHR`5PB$)788D|+{4i}Uc2}z-
vVEVC8Mjzh}Xh{L1Dvbi@<jvP;?<=$kZ5K{Fl=aR^=ZM6`!X9fYZtpf^Xvjpcl<q-
#spS{;LYp(5JwR^3Q@1l%3hltxfDc7OdCIh)S(Czor;P6iYmf!H{6WOH<R#fAvMxM%l?=VAM%EXu1Z_SI&~)sGl4{wYUuNYY2a@1
$B$eJ`qnMV&MLsCp0odCKS*d9!f>~z5wG6y$dz}+#!gaY!hlm3dX+*B1KM#gaB>}$8Z4(0$<9VM5JC+zpnNu$zIo7tNRFKKh(Xc6
(w=0&nq_tv|OU8|kP174)Cx^!zPDHdk1u|F2@+cL*(?Yg_`}QjbQ*$U3<sCqh#0#il>xk)e6h-
>V8Y>qnB$(;s7=SoZ>~nfKZ+^t~wRg}v*ph{C?D2#{>V&ur2V1WdV!#=ZL)PY{uBfMHoD~Ry));|ij(tj>E4Bp9GR<jXuL=+)@5C
~b51Z#XNw3MN&O;<)7zr@PNT<9@%8Oh!667(wGTX-oy(m4)vr0`(&Ej$j9l+35lTJH2f*klN%_llMC|%Ym2Y~4-
q`oMc=zbP1!Xs6(9JP_AlFvtnNDjsbKmxHwL{oa5Ca4nMY;)wiBOZ+cBl-
z0L#?EDsGn8mx}gzNorqNtbB{R3gVcF(6hsc|)^T~1J`|PqxR5R<dQL@D@}{bW{V?`%sj8wn%iQ-imQ%~AfH^JM8LO}3fCkKoo;s
Ka0vSunNCcHR4E{7p#<Rh+BvBwM0WlLvO;dG7Ir1=fLv}Q8k1l($QdPm>Yt4|7)F){V`Y?Jgo!abhG3RHhpQlYlWk}s!h-
B~@Nl}f07cY64%JMvUo{;HlIUfd7TFEYR?S&PbG*CT(^vh8-lyvPJNcEuN5oC!d&=2E)XzftEWw;zu_MbzV`P&whf-FeRjR1QTnV
l8hNfK7f2$|hdqL<Re-
8TcQp~#)L8=T;y=D`FQ65x)#4sxwynVhM~>kVkXxtc^fJCPy=s=_Y;uFE67tkuV1Z&bNM7h5}@5W(4xtqioDbW)L&N3lKjEnjpLV
?!p$zI%6C>}EY#N(Vxvk8zlQCW?k!_C>KiDQddbT|~aTtAh;o=<+BwPkI*lo?%&Bq=UZ8>l9Hbjm_KiMs{kDn8m48N)A9nH}><K7
*hbE7D%^_XBlw@l<XW6h>2bwB~cn>Cp)GtjRa%cVb)c|<fuhpS`HM(n5YX*Kl(6BC5ZjEqZB^M5)qK9<2)^4TTq3Ag%>)yO?o^@-
Kouv$!=!u&m1`)g`_}bp692ID0aQs<BY;j`Sp!8WCHO(@^*-
E|M+B^CQpCH#FDGwdbMIUu2u|h&YV(h!M_3ILgWJI@+kZJ3UwJ&6u(Qv@wnMYIy(yKQWh<!vr0)1$7!P5Y#>=9+G3Z4%ydAr2t+W
mR|s=WjSfk@mHZOnzcXTT$|tdcWA4h^E^<_)&{@J~_ewh<izd>J(|1tXUO(lDpYZmlyBpCgtO!`ypj8t?*F)d)vtj)B^_N)sMaU(
@%asi=%a2E?(f>|<zdo*hDa$9`Pc1S<N-
Km@9KHPj(s|?72T30A0GY^>h}Nz?$j3BD>Z$!J{}}r)sBq3+|AhT+>(mzT{==v1_di{K`hl3EH}lui>B|CiQTc(o#DweF_co#@b%
r;mt@SjjI&Pw~0Ll}u)J3O8>#k)=_Wz~XWh|x7ohCfNuvUH9>dpmYaoWyK^NrYl=KK`op7gD2eoGsNv>RjMM2%xQKQ@Z77|thukK
{5AU6yeOlbOt*2zU7-
0D26R2Y=#`tgohzFj8OWY^ilOilUI8GC^X4Zsr*#3&g|uFoNz_r<SkfW8c?`=SDs;$!KeAU)4J<Peq0TWX7t%dgiFc(`OcGjq=Bl
uSsF9o!hu+t{78ATHe!#qY##gH)(HrArjNge`Bd~%=d|)xQnn+WUAt8ej)#@<i0FIjta+rA;8*TIPy)6hwuj&>)A}cPWFtS_*d~y
Be>-2$Y?AbbCQZ5kKz|P=x&<Jg{kP`H<a;@97;L8=~?!0{yGLGPF?w%9-
2OVcS#S8pU%D665w8;akg<%QdXO7@s{6+wtv^n0NTo*=||GJ|DsSn^T{~PkK;=KK7P=-
$R$306U4@sH1{4kzy^AILtjdAf5|OJU+v{DQDDhIO6zirVJ9oehtSjr3fN^noa$fxlu@Yf$IngjmFYTv6r@O#FMRn=U9{gC*1_}h
^TmGvP)h>@6aWAK2mk;8ApqtE_x>dS001KZ001Tc002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFJE72ZfSI1UoLQYODoFHRfvyI
D=jH4N{x?K$jmLsFDg+;%*)F!Ni50C&nxBv08mQ<1QY-O00;m803iT&Mf@C%4FCXFGyni80000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBbQaBO*BaA9;~XfAMh-CJ98<F*xk_pd-
WeV|s9yiW6^Mv2`vmrj$-PP*F{Th-7cXfdWpg`|9m>;K+!0YHERE!*4lp`4wygv-Ifxqb(rvbx%e^*Y<P`&zEoBH!++x)pI*R&Ct
oRoNUJskUF5s??urd6ePIG;ZUhh?_<>da7wU;vw^SvXRNP>Hp#E-
FNHvXFs3)7>RhdEAH2|Z1zPPi5pqx*}a)n)l$znyOL%5zSv*oWh6dSRl)!Nr7Bx_*XkL!Rejy;;>1i#Wg%O+&hkP=qNw6jeXJ!AP
uIyNF0bJ0ZJom?qI7h${{G{;zpsD(Ml4|%FtOdil<-
KvQwRS#Jr%R?BArgcuNM)0n0zfRrh}%_Q}{N2Gx<YsGy$TgMkpch`kO45AL>1<+!R&Y(C5h!b&K!!<@JJAtBQ2pv~k@oL|(S0DXI
3Q)l|yc{wQqfjjF5LW+B@Bu8`;af78~md|R&~5ZrwAA|Ag5iM)^7WYaOai`&ft>4|@fcU373Bi@b;Y|`+9J2p(DG7~r_+0e}JCNB
1p=1;`zD~k><P2Hd=`a5rSMc#(NMH@uoWODv?HHY!}E}YQVJk!IMA~;Uv&2hOeihv1`kR<p(*>R~S%t^k@Z4Uf|L3|9<gUjP!GU=
u|e4Ky2SZM;_MXIx^htvX~f*rxdMF6_u0Tx4X-
bnFJZ2YFKt2)eryo51%Do8|vh5JC$KC2%Cv(dP`4|lK(5)A`ncuxP#VZ96%)P0WJ+%3IwaV11*?etkUlC>Jr|D8gMylKykJ*{~8A
}=AFEO{N~j+#Qf1cr-6e=bZoS8^{?c?VzL(l^-
eWuB(8gqAR<Wf^a!pooDYQQzB&zBTzaFJcG>_lgKMCe`k~n?T=iIQTV^zuf=_YV?<)kYz}`T9U-?ur@WH)4-MK16^UeZ4`!Ii-cD
p0Y^{PMp}W$(At{)PDN<i7$}=K-
pV#c2Ulvc%(K6KFq_R_ckbf6zv)t(IL!$J;Jidl>lPghV8gZ_<09u@ELPU)LyEu<w|=#>1c_VFd}{eQ{7$FS0l!0G?aMsNWh&A<g
Jl}A&6_4KuSDK90x4`{oXXk~kB(lRooF_mvm+yrob`j@1^hGZ==VF!jL()`2>o<Z_!AP=E0gzv5cW+gwm8eR3!7;#!(9k|ro?F_v
dCCq64vg6k4gvR&zKD?SH@?|!<eb3EW>Nb+35H%AXaCytGp#&?_vOo4A~ajDwWj2*dn!CC%vVfa2&^Z>_$=snw)|mb82v`ZqnZm%
3#~&<0rM!MR7+xNFRc^y-
XL=^<xkT@CV2uq&4SPb+zAxCzIh=0wJEUpOa6YxDyPJ@l5#RWH@$=_!mCnBU)fsM0VFhMLiS5=Ww96$d1K(OKUL7H9o+WXjp8t9<
umc)-t{xp@zVw4lckqQ9zV+;#NqEC>i^lpQf@P5{7pG?P=iNdW~&dU&~r-VhlQB2iRJs7+BG(NeDeFvV}i~xCIQt<^ci0-
h+vM>=RyukJppjt)WrC9{`2a0@x=I)7gkbp6fMci{LsyeCRQQeKHFXv2p^*V>o<dt8voq<6?~=d<lVl8-k#-
{Eh)0+l|I{)Dej__Tl0aA0Z5ABZQ{UBZM%sV+wLr=khSwT1KTYE=dkYD6dAcfMiWH8pv=~%oFl%Cld_Cvj@Y%<MH&tEcytW8ljp&
KThm+f-^hjABPiNDNydx>c!+0nkX4{5{bI-
7IngixB?1Ewi7EMDzoLh_>wG(ju7W1c_PiW?2%!!X4T;4Q0Mx{BzVmiQ80{YUt;t<UMB>MLTpwjM{>2TIb!?)K^98y?c6{MupDYI
03=f_WP`M{sjV;s6PXE`7=CMHt6H8aWcm!Iu-QC`TgiM90k@jrg`u2@oBJ{mRMeDJy@iPIn=WjU_HJPxN<^Yp>cC%SDhL7?b0Z<u
wHt`hfJ4DD%6693IjE+%7k`#luw7CQ3IOaJD-K)Jb0G4ZTFJur4GNc&Qdb$H<bpSE-q=eHOJX8!#7-
n;Cqo+FfGZ6s45aVboCU{SI?D8_eY@N1iVxHCu+}?yvKSLHankX`P=B-
}^TK$Z<Dg4q_2Vu@!$EIa44|f}9@NxYZmS!~LDf6iIjzvoIwI6eu>@$vw=rN-bCiWvM~1c;#AY1t1?pa{KqN%Tp{-
CzgoK96`VgSDIQTrYH~l0wrnj(_7i+x)ZJ{O)1AmlmUmN%+ta2EfaeBeQ4&BpJAJq|wn!E(Sj<OdMjKoz1w*0`~{FoswlTC$u@*q
4>@>&ORJC2QBgl|7t>Li{>DB+LE=`c37RPa*ZHlhg)-
t5rxEbOL*_yYWPKqUvk_R|4Vp`b3cx>?nJ5(k=uY*G;eId2J>c<_dwBP(!;%c4rIp9CKGa0H)2UL<BRs&e9E6=WhnVt58~sT+C>C
i}V}cX;bGBQ~(Ng~l<q3FC}l_n4j?gi8$y<f1fu*m`KEb`|<5KpLM$#&xn;(<$Rp?bl~Jyj{QLaNk;I#1b~;2h;e3yQ*R4Dw11`W
)$+m5qZ9e^^-}rG7dEz=P-
9QiALAJ+~e;ZahuHD!)W@_kH^)?K@_hhn<3Y1S>Wv4Ip*!IA{=(69(Se^WF5Cp%G)n%Yo)%xA>3kvw%G|T?PpgX)){>)aE+-
ueT63j=9^z5eqDL8P1f!CN&R?qGYDknq>_#=5#xGM2R`~}$Se*bL1v6!%c7B{cQD;Pj&fu(9LbSNh0P34Wo8ew`eS6(mttxfyE;=
KJ{Y5@VxNi<Q}JXJ@`Q6811$*{cFbs5jAPZaG<_vdwP*e=C{>?-
KMScQbU7`OT4EBCcK~m&a>$55uK~qrDpPOypr79dZa(iIP~idhPU8hQlXl0oD`RsyYiEZ+YGV2n#G%>R+%>FuF39Yqb;|19)#@Ov
V*~or+vu&Bo<t8QXIg*4uJaUT0Fi*jqeL@Cgy<?f`B~QgS30kMr33UP|36h~hmaX*(A6obP-(BrSr8FXtq0XO^Qf_-
a!8e|jvqlikS!KMmm5FpTinI4@_6;VDH?&OcCzO8U;>-
D=Fsg|7VJw!Qo4mln%9te@*50Ryg_zM`@BXSczo(1n>xM;F3Mp3OO=DVh%Vv@Y}5DiEDxNo&ayxs_B$Jq==v7j+aK<!mNvHYRnMk
5Gka~&xyg3}a}V-
odC3Q|>N4G?55tf;SeLdD*c%weMIGp~OSCmY9H516FY{ilpfQGv;&9O19P0L+*YqlM(XUZx^KYGzY8e>Gy}gc^6=R)CS?>N)iw6F
2%U7e9QA4vaRWE~3lp)welc$o-B7xqOZ1n}LA;Txf%7ZzbF%t{oz{(dISB)myTJDNCky}~%^^Olj-kZGIH*1BJmLlkm;cdi(<`0B
Wt0cr>RoxYH_}0(Gh3DLWhd2v5C7eGG_YLyf7*sg~ZN7`C;r95$2;)u_I$qf76s}}4$TH8{nx&pmf_S62RJJ!ALDS}(nBPr<DJwi
CHs*0Cc>2nNm=PF6O~+v#M=jObOgF>?78r3foa0#cY9x&E6bz#jYv}%!ng}Yora>+qV0^c34<JgXj0t*o2H=0q0#ZcMy3uu~UJJn
fIk>1w0Nop3bT-yNDrli*mHe7j#CH#>5>__^j9d<<76Or%__{_}l{2~BwfBk(BvD><_c+WL!5!bNh`I=ws5q{JFC~lNt6?f&gSA4
Ji6eY^X)+IBtjk}(kZ6OElc{=#n;0#+HQn$ptysZ<Z%wIxX{QMLX3A>T_fv)dz5<IEIu;$PuIWM>U$h;<i53~hr#u|^q2vFgv?7e
=lhpy1{(DH5I2fh+8j5@`?uA4)4C*FmOEm|r-
JqziZn|RCn1tSnew~F!6e0LDpU17njo!}%x`J`C&cs@|T?~l>=?4r8n_xj?9!G5QfB^vU^MH%1G(e*GQn53HrEg{XA<`zX;j6avv
Uu19#3II^G?2D?5MaG;9ulR9*qV44#kayCB@7u=ihH)g)e;(t!f1UdGt}bClo*+-
acxYmQVfS6>t%Ugu{zWQPwQTu?`HKR@4Rl$qsEj(($SJ-
&Dbdze}XVi_uE|)J_OY@m?OWVPJZ3MSNi)HL2_^K_Y859<oS}Y87AQOKYaY|Z|^|H*6#@z>?1!*yD$v+Ff^4-0tpifz-
3n!1ZM<DBvc!+h79Svg8_Q$U8q}k_^Mvn;%^&xuhy$6&H<?^9vjiSDUO7FA{P<j=p9iwH2<OLprRm{M`Dk}=#w=J$&hR6c;7_ga*
yRO8fK%*VjM>A6L)p-T$~jJU-~!%VTW|<7GnW?DKp%1T;6k?3U<imkj}*iC_EH=f@Z)-
ZG1OV25nQkycg)>npP7NugXo8G<mo><A&e{Jh!rLmJc17_I@Y9QUZ3lpgZ&qb~Wy*&B>A;99vg#tKaMpRJdq(iXK>2gabd?=0YcQ
v)Swz&sj(|d??V6tku;qY|JJ5=zitkx3GU(bL1Hc!S~mF4iO)Qo~tdbtnN5Xb7V3u-
rJ%e|KVYZ7~|J^$$umKjmw9he)<7Ci(TyKKTt~p1QY-O00;m803iVO5e?-S0{{Th1^@sm0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBhKVRT<@VQyh(WpXZXd3{yQYTPgozWXVrI@#d56nZENDTL6LLb}NzIg}ELRy+2pktIix_lFYbJM<0vBppfi
+MAT@VZD~-@B6-
)S;p8`u6cu?d5def>QJ9Is67ayw`d*r(r5>@vEVldW~b3sjIk`Mt!cp@I;k6wZD*{9bA1@jt4bJ)$MX>JTJ??8CEOUJE{yiL_gR(
+#hrtT4fm-Io6n4kMF#W<rNJ4nHd_1;WX$5l8lAAR3nkKh9?!yO#H5ViYKCbeoj3LXA%ZJGBO!zvRM=SFrqc>;9m3V}@*C_ns3Yj
!kr|t!TYTuzc}JJh0T(ep5hOj(yGDV|aY{3gCM}5G+E9S!?!JO$%uA&yu%`D?qdJuH1mss6rOXbbcHZ_Pi6AvR^v07+ZOG6dVW_1
Fj}ckONc;kY?RsC$gN`*=^u5(CA`7)|F(QvFS0F5MkHdq&>2)$nZv<|atOK@L@Vcj<2qQBUNu!YBbZAL6N~;cZ*_th;#Hrh2q>w@
qnFEBAniEqE#Y}E7YGB)Q+aTdPclVP-vIgF+WYe3TDrl5hk@}=aXNfdHyj3Z55x+Z5qEn65QSbbka#BkpTaXB=pX9{K>4xGE9xu_
+{p1nvQWu2tV*pZ)W`mKksQZ>qzK<G&v&3-tm8fEOkL78|z|pfrCnb&<o?FZ&BN%?%Q+<=nQN2{an?b1j?cd*j-
n|btmTZZYqJpbdCZ&hEt0$>u70-Ug`H&XZ5%NIH-Rz#P*D@S(bv<YF6ITwC*<%(T+#R$a(QCjxir!=HP}L;}zhBJvND0&qZUJj4{
C6Uy44de#fY%>@-
WJEq)F9+q&GtxWkEPMLIKh=hglMzY*hS(kIkjPe$fwtQ%cbHgh1Jxr!zwt7<y6$5`3S!_+6>EVvWPNM8_aA%Bd1W>_%QbQi=9)1v
5%H6><g|1<{@es&=)U4lX}aQ94GO($>J_x|EcHI*>RDuIJqHhv<|)4<u7M*9ST_=;>1onXUa2}^Bt$Yd!kgHDk!5*LH``rm$#q4E
Q!kbpGT4X15ir?1QY-O00;m803iUGPK`Yo0ssId1ONam0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBhRZE$aHWo~p|Xk~10E^v8mQ^AVcFc7`_D+Zln>Kb|tb)f{d6hae9dfG0FVow}pWyzJsyD`iDdq+|n9EdKq
^k&}7yeA1Eej^Rez-jOVbVR6a*IR>zzzrHbIQ%!DCv0Fp#(>`0SJj{^g%DYGaJGZ8EFY}vB$cZv+k@giM<8FN(sHly`O564tlB!9
;=Z?xZ1vD8Q^3wzy|RYzOj(vmKbjgEJit+!M&qKU^Ku?jfOM^2LZfQR;qy1}<dzxmQiPp{>TVZ{Ju?KZ(vu`CTcm}MTHCj0NhIrI
7otR-=aGtJ8=1IL3JnJ$Vd?-
2V+oX3hRIBgi+~oOmFJGEgMfa4uN7!C5zD7dY%$SHi{qsk?=Ti&vdG7q$f?X_#>3^14<dcOyi&Sku~;3g^_T_;4lF^yClCdQ@?_O
bCsWE_Gshk|^{EUExuGUy%}v>$ei?XQaP(=$oZZ{5|NQv*i<O%>yog1N?64A7L!OVQdr?HFL0>!7hZ>bwTiF2L0g`9drD0J!MX59
=1~s~Hkv2V=ScALo^%&<YFMPdpT#V59>iw#Vps`26D%kxAYr2F+gfDrIjud*v-;>qx=aM0vlVeaW>T(0IILfr*qqwp3-
V(DZL*_1c%58dhQ*^WgKOWO+guRpX3lb0WF=G|sWh#dar#_|*pJu3R8Wo78-
p*%vklJGkyKtp9<*M{8GWKk@*{s>H<XrY2P)h>@6aWAK2mk;8ApjML%Eylo001vI001oj002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y
;<XEFJo_RbY*ySUu|J-VP|D>E^v9p8)=W*Huk%J1y?~g_C}+4iZoa_b%7v9k=@RLWV+d6IuJNAWve4gUQwE32h-
oa?>!zObvSK$tUe?ok?--
{2T2D(@ImD1!4WU`TCCWsvZ%#v&31XS&I*>66+799;^kTtbu^j06})aLAs3Sa_O6gSk<=_{stQI~qCsW$U%_~>VnWv0me+u_F0Vu
(BLF%nn79_z9egTtmhe1hQ&^`gVxHEbis{RyEU#vZ34`a=MkH5~WhvuHom~sN%1u_R${Qwb6CqZT)f*a0vo(;nVtKaBYBmMxB~Jy
60?nH;U(F)I`YzQoGO00$RmgZ#mq2fZG~6-11HJ*X$5vLPCGl2?q}*;{0?aQ9Nm#R@E{PE2?XhHKQ}3D@-
q;PV3L4p#E0Gfd*{s(fAd7xW3fQ6`Wi56jtW#0R4CcsYyX7D=gsZEjNI<CZ21ZKwh$;eFcDW!)H<c3fDa;dAHzaLE4+yhhTd_shv
dHhENe~2+Nm`X#7RPCW`i*0jZFgl=!;(c=YaS>1+fTAA)cpExmlbO>_hoUX@kCK%_|juwSD<!Dm_nv$kLxnt3MqkcX#satd7Z6bZ
d8H-cxEt=8NNH!qh@+iR>H22MtVwy8?rOtSR3<X5`Xyq=;-
D9AL0)`d^me^6ra97IXXRKO9rg}P&SMM63)N~vV`n4ai~2of>v4pE2tv&w#;*|K2WI?tZH&0Lk5BZ(MnKILh=I5G@vl}1OzL)sCX
fhD%*i8oxyt}Ma8rL&=h&WngZY@((sQDC&y%F712}ktUy^Ko?Rubv$B!KFhW*V8F0;Wg|ZU=X~4FCCN9x{I9Na>c6o+mk`bXffJ-
!aEhBbTfmbthyfS6r6kIYeYaX#<bX8!3cr{2}h7@_x<YSf9C_%JC@Y9f`@NWa;Y+$uAP0{4Ehg!L!gBYrFUaT7sLIh?D60NQkdSu
3(R&#kp^ecrUTjCa0BHFTwyhpwOJtmn%4TQKLC<H`T(+fC*(v1=W2@8ao3UHD{0BGw-
H)W;Q0+t2Z9L#uu4xFVKjHg)+is1D|Dv54H27U<qt_hC{TS^KLOu!kPX<G6xK-
=(VnP0o>6%=eR1iXNWxwu9)S53t)alxwmiDIs@>}c{T7rcT6q}cHaY}es{JOpDHnhm0l*gu8XX^|Cti`GCKgbdlMk+DjP2BRCt@O
QHj1qv!{@`$}IwUu9EP}yc+U4VNfz&LXtSMobx>8dDiAfi_^71T}girA5;)?(0nA(q!08Y#q$<0SMQf)>k5S_jfeo*!75ppAj`o~
S5`p-
dUgZbd$<O)muEwcmiNZUjehK>m7#fx{Y<H8E}FllP8AX@OWv0$A5dCP%JKz^K+eWeHOB<kZnZN6C}dTD4lG6pSY;k+Rt2&se3;DG
o0Hs+zHbZ!p`a6bTUT%VxbX`4;SZ!G3;*##l)(fJ&v`2r=XQN??+JgmXJR3|TG;LOf$npR#8&vo_?wq{-
FdHO~zRCR#5bf6DqC;$?jf1cey;FD`t#2oPfIoZc`^ZB^>gDCjdj#5pK*$+pp2)YCwJ2xfK)<bQDK0z+9Mrg}UiS+scCMV~DD($h
dK&PVKJl0b;Ai8c(0RDGyo15%kKk3L%B+KJ=z;b=%A>X1jt8l^x}{4pAb<PJ+EYAJj}bp|tZr~8NAbY88IG7!TQ=PD@p*pS^Su)r
bHJm~yAIQ%#cGA>wzo3SVT0i<r`njGN(3rljyOAPByU3Th3t#bF&$>TF?;_98L>HvLduxw5Ej$dYZRzs>IgP%C;2CBx2ji=GrN~m
B1VumSG%XgqqhZIo3k9AxuVdfSqL3Cv#!_+xAXi~YZ7$O$5=w4zHrR0f4vkQrZWypYM0Rf!ioGLVg#C!}zD|qlK<9WGmu(X6Ii|L
U>9J(v)Aju$j&N0yLxb(|DMgOWQcT}^LmymcMhUtpYMf9OxZlZJ`l7Ij~HJHz!n&62F=Mn;Pg251(wk4>GkZREwiGi?~rZ8I<?7B
L|>`0}kf>Abu`D_aWR%qe(Ei$M%MX+E&d5M`Y2wed{#aN;0Vf@~+;D9Sf>VEeyf;)g@9E^5`D4H$IIEN|F|HuI3u5%auxog?O*KU
O#Tnu1z%nlGwdlQt+5Yeb};0r>>cEKJi3LfLf>kQJRYeg>{p?ioPYibG17_?_vN^7cx!8)#h5=xi^J&xC5y@$KkbaY&19BWsCgc>
cENCvw;_Nb2fcxJxHAN*INyqLnkXWGOs(%=b=L*N9d+(3~G8OT;W;M~*{kl-
%`N(Ks!@*0b!5y^bSVyxUE9_&}!s!#Qm)I5V1tQsh0ahQ4$YKToCK7u$Yu~5_Pg;#HfUU40ED&){Fh`oU1FF-|6=+&b-
BKh^tuUF<36tyvAlsYC+?$;+6xLAwovlaRl(xdgJ1%tS72|fg>+?EpikObqI=TcMbGM=`Ln7Gwl!fZ@dVC={fl+wnXK)h2Z%QzI1
?8}fr3tD>KhI;Sp0nC1rASssp@q%>2$Cxm^C}Kndt78*0BEVKwGw2T}%9RCrL?uk-TB)Yv64GqS=*xz};b#OB3{1bP=_%Rtf}krP
9S2Rpp)5@Y$tW15*ZDKhZoQ(srqiR&R1Xtf8bKovXGK=W@f5OrO7;CQh_WqQWdo^cI*aT)Z)q&NmIxW)Up`q5&uWVE!JpYy0%~IW
?$3kDOn{**pU>y*z)bPN<sDSk$dR}eNmC1A2*O!?yKwi4LaM13%<pW7ad>O_Rsw^{1gGn|Tgeb>163uoMfCo*2@C%EHbN-
TqPiA#Z%kF?=NA*V-!K#`?Ro>9P^_B3B_^FIwt86dce^ZI^3VD`+N^^SI-jjv$Es^mNDuo^NS$7zf*KPRKq3*k(^m)zHCV_3vQM>
~KB(IMjnyvh663+NBSW1}Vl`87IiF2DEV?hj4b5oPY<IFBtoja(Pf%Wg-
<(yA=zBAbD;BH*7u084Rz`tJ55^bx2$0=n*8&5$R<0v3zHF2f0nU9Lfy`uF2wufy6`PIo(HM`9r>Ae&+#C!Ty??Xxr~Hl0qrVSg8
yA|ja}t?->(77ae*zkCznjY>%a(6>E;|aH4f!0{`qXUzdKG`C>(^$+Z#ZyBAuLukfB`_;Rgoujd~d|t-
FCxYhf<?*hBhp9vw8?waW({o8$$Dt-Uj?0l$2prxn$=(A!ZZ<vQUKqY?iQ<6|KGRi3lFDi_W?+@d|6YB%Ch}kj4u{N~EJ%3DBH3%
g-
Q)W@Y2n+#AGxdSwIU+>a2%*y@%xur)dTU7L0Ti^8ks`W)achC^*%f++<EvquFi9ey?MFJ!f$cQgi;vcqJU{g^w%^^>K)`T;wf&j+
Er1^b3z9?S6H3`}@waDHz|eXvJm+L2avpTqWwwkf%HNqtbeoEO6jd1?nH5C5#_uNUsdbC;eGNJlMpKMf$A&m(})ps5q0Uy*cvTRi
-P`0kaI6b?vJRaI8-o(A9R69N^|pk!8mJOmHn!1CjTTsMZcHR-RY?7~mfW@<yKSN_=}3{|?h=UQ&mw$n06bu+rZo=^FgcFcN%8(z
oR%6uM7C63TX<Q#lZyK(j$Rs!b|JMC2zJUD86#PBE*EUUmyGT{*Ds%%ReI6IzI>L7!!@Wgrt4W>E~*=DN)eN+-
Tm`?Bz#x$ZD{8FTJ)Z%U|>?)X3Q$Hqh_y$z9Xauacq!SX~pr&n_k?Vbl21lh5rP^SO)q1m#1nO9nwV0Y$7`_kL6Uv^KU^Y{uyhvy
InYZ1KR62^o*RK_xj>0%@r2UKMjd+8qnFdGt*i2t&&|+klcv_4FMZ3&(CQ&p%7@|K==<R5krcxl)=;fAJ?F|^jHMmQ)FHw!*YsjC
#f?4eg_N70oYQw%_5U9Cee_0M4<M#+TSBoqzTDH2?QBOiIm1Jx`u~Ns55DSxy*=4q+R%^+s3tn1Ao<4Orv8VUCXKQ<2)k5iN&J~s
g8LYB&xingA(S`sOTYdtjeM}3kXg=svU0BU52BETIN+99z`p#ZN$PQ=j+NSvV5^8Lm){)E|40SEOJ0(^g-JhriT-niTJ`3X#CGr~
3=hkbey<J*eIt^7$bR_MZz7eLO!$I@(EzVtvZ5wn)p*B!)_jlkl4CgI1(GgDDO$Vzwq>avPM+y{mn?<J)^Ex=U&#0LmcJ9WEa7~<
ly5w=6(cGd<Mr}Jo7;FlD&9fZS%M0V0?1oDsS><U=JHxe$c|KKpxX*A=>)ag}j!vWaM#2_bm>~H?ne@dVhGA;-
<(=g(68C*zNQg}=TD13j0(~+Nn}a}XbuF`d<oZixI>rIsUkF)@eo5V{vAIYVd?z<$J)Kd(GS1j|m!R0Dh7eC$?qn^t*tMAEVZny)
ZGFOwT9ml+?juwx*@Ix<tj;nrGB#q0Dncj;j$LbTpI&x$pN{9NdKLrRD1^R$Lq{rO@yVI%(wRaZAvbX)xTL!WwA}$k#=71((u~tA
uR*@UX#eaOq>w^g0QIYYTJH{-$_iVH+LO%xV{lRyu~#E)E~bl%?$G}9>1Sx@b-
fgikGU7M^zLHzW#5a03l#w`AOwy@NgW*7V!%aA4BJm~x65?jROIRPO_4sznL15VXh{qW!#=J@?6kRrMsK4ojM1fI>P_&*<0Xf(;D
+up$|j+U#gPYX>)=DS&`pEM3m{j$pe>4Q*6~T`HjFJ~ZyIf9p9l6LfwPGIHU?rOMZ^&xb_pHenO`CguNv=4NeFboxo43BC^>!2Rm
lbqGR#%5F-
@9zgvixrUvheB55khyv$1*K?0lLI_Vd$K>7cDTJ0ciFz3VFYjBOVMJ9WRCw$Q2Nq=h>hHNSdir*|R{7v&8m(@!0+IOl}Fpbb*Yo(
Fb#W$AOYLVxY)YjoaGa-P!dB%~WVm?gf2%zQJ*mr6)`wxJZx-
hPqy8-vbnk$uDMNV;R$ej401>gc=!(%XBoBl~xo!jbJJ*YG<>gBQ*=u&Xs{n0r?(9f2vr-F+au*4otVwXDwXH@dp~yu-WSesK4Qz
1GM3DJb%iCs*z7J5=lG!ee(bUogNOvBT$A`r;hoeE#f8?H*gq8!qjs7SQJJKN7_;9#Yfq2E5am?kQKV@f|<$>ZkG!6&N>qb39_w;
J(HG@bunA|6mxNT9k+L`4@PH!2c!9%x|ql-lG~-
)jzBIYM|2lgE)YKG}!>gd!)pn?P>Q25jdPZ?B}r`i5{W8l{qOqbY)51e;+U@Hf`uCCtZH())*i0_dXy%BRsIY`5Zuge*O&qC##$7
vk?XGyGZtDSF~1^n{2(Y(rF~!bTzkTT5oC{X675bONUP-{?v(bm0WxGY0Z-
cKNde0=dVtV&))p|jD39h{`lSTx9qR%{hL=OM@MgtU%xzicXE93W6|I1NrMA>(--eMF4%p`?86wud;h0e3-
$`HOFi~413y;xfz+Ph^3(Sv8+*%l=*n9fKzuQ{_T7;bRp*W_-t~kE*8M#lUd>DM@}_e$X*M3zp(u6K&^xg)k$-af-
S^+VI|en4Ud5hG&Q4CggBfb-<bP000|XQR000O8001EX%cKNQF9HAnN(2A^A^-
pYPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoMX=Y|FaCucz!H%0S5WVviBcDK`d;k)as;aFjMcqidZ4cQ9dGP?=1)H^vvQd<O@7P
X&`T#bb_vXEsp*4Dhx^8DT8?0-P<D`uPu9SA%Nv&*>v_7UN8g1}?|D{9a_QTvsmBW+PLwtVK%HfB*BTm}9*@-s`Y|vcPtsF3ik-u
RrWZNc5!tGf#Ah3m=D=}c&xQ}v6m;*PREkVe}W$@`USZB%vXf=fB&_V@-
DJ*HmqC=Om+Xc%&8@OCUuxtZQ44Am<Sr%FRs&i0$BxN;`@e`LDxn5AzaEQ2L4hFfXzVpFiws24a&jD0Ckm@dO&Ec2f(jxrf!;IgI
(I#z~(u)s+RAzw!T5U?Wc(yBB6RdW_ReAq#@TcQ734y+<KIE{#mSU&TqI5VOm>z^T5)TSb?3nqqu*Pgm6#i_}DCHQQ25D#%uxItG
Sn;Z*N_~#N5jKR5TBt656MC_6%c%GJ-
R~bif05eFNTq?^%cz*gu{`=h+ZZ|dsjSk)8++{a30#jbE7?jaUC6CT2X)TgatU}jhaeQvkGFu6AxGe7$SkmxjWoMn`bNCZXk7t+r
R()f81S9X!BRR4d>9tykf(?oS(G|)L+TwGTU}Oecb<@y!1T*2Htyys+)PGKXq=>)P}l#PmpE|rb%E3HOVzO)*rp=>Vkbv3=Us*pI
1O51kXNwlnr*XXTu?m-&WHV0LYV6qc8iXGrm5mPPqHL=dU)7T<6;Mse^5&U1QY-O00;m803iT{-
vQS(1ONaI3jhEj0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBnIX>=}ddA(M_ZreBzz3VHc>cs|F1HBsX0>L6%6i8E}$nK>m1X>zdY$#GCsW@80|K1@fTa-
8392VFdl8Bml^JeDFP_@x56h+;;-e6IHXgh5jaHX{4PH1JbY&`pJwaT*EJFHe^gXN<=o8R5se<-
#$Uv54z;9Vz&!l3P?WAKDV)WgL~8$A2m>`}R`?Ds-3c+gtL-@j|+@Y$U`4%$50j+YlVsd-
h@LLvi$gjW@1!_}T14@NjFf^(K}JE#&WtbyKE5*MX=UZ(+wsM*^!RHAfCc=sDvXVw|ekCs(I4?^uNY=YHlk8Y7C=lL>NDm=VsnVg
T7q6R7`2rHCzT$Q*;&=^QziG()SMhVbp6e;>2!-Yloi_0EwjnQUCkQ!Lc=(W9dutOqg_>i!Ys8T9Rc(Vy-
iSK`l+3+U>*C1HlqKDqQhQbHPj=P3|q8H3p-PiEIMbcy6HI@|CJLC-Ve0fR0`w0v8TH!Bv*13lZ<*jwEsx=&a*wa`DF9?cGSmCjz
P6$;Y#a`@?o`@f>9hxN_1FF77!yPXE7Tvs$Y1NXl%`hkqnT)tg79Jw_#eP&vG?`%jC9{OV*JGf4`sPc5ZRdu3LM<tApQTTB6&}tc
(!kM*RPg?lz_YiZYA-VhDrmVY8^C8?IyrzQZL`=2IEH|yd<Hi$8aop>8|)-)f_Y0AydTx{mPFth3htBl%fO+6UP-
i63)({ii~uby9<Y5`B34)h*?NJ-
l|`bo7Hv2QOKw!^;6+JHj=6r!X_J_q7(_v?M+xU6enltOb9D+Z>26%a)wr0{EoqPC%VZ!}$eT{a@Ubj$My72Sha}EYun$(V<rqz_
aYsAa{3<N>Rn@nhU5vpP3Elcjf!k7u%^zG^Qc9L>@BaMo@t!J?Ebu4>kH5*W5-w-
qph8<3(fMm+GwCJ2B@5sXCX(hU)NFlj4j?C`_^FPigM)BQ=mrhf`D{{4&fT<Kg5*|k8=9R!1PSW0?9EJqs}$$Uqz&3+bWQnQ36cj
fq(ai%dYvGV@&8JB7Es*UY7X`=$%(W`SCQk-?}D1hVK;#9^f=zc{K<1%bc1U&U4_0AECm~QOLwEwty~5U9AZ-
`Z%Te=kUvJb#)4Xk{2fb&)hdE4*(hN{HKK{Jo8tuTh7L)tx!!r7v2Wo`XLN_g3AFV7I2+Hi?2rH00T;Yj`2_D`k%+<@ZVAfQ*e5`
(5p-LWbVGBYsLq<k`_RxBSHkk0L=vTrrj534bp?N#Kh7@fUy==%;!9j<#M<C{o!9C0#BROPpf-FTHRUulNL8<qPQM-gf70m`usBq
c_~Ydb+@_yMujLb#+B*G0%w901)%l|rCalh{muo(4Ae)!wTjI+rS}2qNm)lgcVPi$JF;e^#G@JOBWwg#7K7YQWT^5&G_7hM`0|XQ
R000O8001EXZ1_qTPz3-0lMes@C;$KePjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoNWNCC?Y-
w&~b1rasrB_RD+c*%u>sJsu$yix{ug<zaP;`q0vT0Cc_u?7`Esbm@5~-3@6C?0{-
x*S}DBDT1T_0?joYyyRm0Hzoy)IkZYFMwCs2im%<5DWitx(cLQFr!Wl#HU17_uziLH=lZ@|)}1&+EJEuh)O2j5kfSUu!UJWmEP8v
?%vSE~TO8x!!`bcU8L;GG+HlRsQ><k`|tA&+(-
6qiJ}4WUCY})}^Q*Wg1XkvCel~Zt?Gv78cfyIf@D>*}4)E)*uTZw+TJZnX!7prXT2c9x?oglF?0uROU(8T@ruO-
()=TxAf6~u93{2U*<t38K*=NPtG}sb~&A`qEK3lHgdC<IU`FEK~X`H+vj=c1azj}nmH>(ZpUV;2DA?kTR5U@3pR<N5Z0kK@uW8u1
IdID(pWBYNCwUnEi))rX-6|$1PHh=!2aP?3!k)BI@G}G)>yUy#*tl4p>FIRP0@Uhx}AiEYXimHsae{#sbDE2f<hFl723V@E-
?TSBLkLh=^P&uZ+?lk30c5%$}qMyJ~NPQO@@X@0-v7)CdSmea3H$~t_;vEU!2~<YJe%3+B`sRJJ-
^ONYP+Y;R8Si!F^6~ly*eYodr~Ab6_utNZAIn;24^-
TXdAWbozg1vtI$0Ip!gVjWWWDA3(xk3wmtei5VRT7t3FAYu3AFFaSkip^nv3VNuk3YQ#)c799P5<@AT6K!xr&iC<Ugq|RmO`*rnF
4J$D5MUDx}d<%M^pF^O8Bxk%RTx^G9Up*PNQ|vQI7x>Qb$+5!hE@hI}c%`a>dchMHL6fAGk_HWe7^qWWpX&Pq@d?9j5&j#6U&bWP
r9r7$iB<hVY7c#_d(aD#mKg+W-
9hpQK<1mpy>4Ns=@A&`U2N@8Bpx$$cAOgqJl9~APf;aNj|<C`&B9O}uRq{DNar&1^Xzn@d{oF0s>L)bkr0Q9Gu8uT$!z*ENIgu>>
*HcZ7EpQTEPL}-qkCc!vV~Dk35XGE@2B6+Ct5(*1%l=V^2BlWphRzNmn?hA3%q<eDvQ-)j3Wo#oDOF$N#;JShEvLIDDa$|-~%-
Yt`R5rd(+lQ;11`*^(fjS?t}Xdw}!+o4atzU6{p4!WP0jw;z<X}BlO8X>;XReeUUi&ZUhHwgC{wa8;)vPd$OXf8<TX(QXE2t)+KI
oAr^n|%3y9s(cR78pZ~l?{|2i~;zW`BML3;3^a4z-
MML3RB!eqIAssUf<f0Tgn@u+yz13A%*QZ=D;xl$lOa**C4#SMagQPod3=5hPH{A>~j20JPMYwzP!O7S)#Q|FqhJaV0D3XE#EKbt0
1Wl2wRNn0%+^QOTTvhF_XioZFpbxmu3=;~oI~3%0D0aUC=EF|KhZ~XQ&r`QuBIeDWQRs0#l(ab-
{sYlwUQm}lm`mtfi|t|&q_y2QfT<XF6FW?9O|G&6gD?*YAx!-
7=}2BTqtbJVAeKaUhoUGz7UA*S&DCxqfW|3?+v*M^`qJ=CMIBFh(w#CkI}v{v{|(dVO<VmgcEMEIMK1Hc?YptBUiagO&P~*}C`LN
_-Q%*-BY7>PsM{JjW<Q}k2}@W^3^&OQ=u>xxpTp}{$35=d*j~+@w+#LYO@(hiwW~KWn(CHD6!(AqEV$}Qt}iu8C0Abm9os9%v4-
!h(5}HReNfZE2dh_@aI0~{iC1@Fy10&c&T>KZsXJ~QW@<%OVGM_tkyeWD?HTUV5_0oo9=^6l7f8pL`_(BZzX0|-pmvh|yPjV7-
!#I>asTDZ4UP>zKcasDP)h>@6aWAK2mk;8ApoR}BV{}W007hx001oj002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFK1<RUvgz|Y
<XX8Wn^h#E^v9RSX*z~HWYsMui&_cNt>&s+0YfnTwuMTSZ~0xy(EQ7OO(S#CIym8;syEdJBJi0%68Ijm>&|E`p*61;h`y|CrY)%o
-<2obtPNHYD1W;$(mb3glrUHE7e=F;k96}09Z~m?^?m@2UfwlF>K8XO6hFYXtg0_+4Q#8yex^>bV^&$CzWMZC~0Q1VNIFvWcj9RM
9aOj-F8B*gXC{=J7_J6N@*U~*Ie2UZNC<BPA~-
j_nDHGU)vyYrSygASQW)IH>$nlWykD!02LU_wyeD9F4Dgof}G7}%xq;vYTl4@$WqI*%3d#0+jGM7+AK&dDtl_Io?{FjbMoK`fp3c
$fe*g~@5z#YY~h~Wss%xA%Z*u=qK3Dqr+}4=4(4H*<}-&C%??}`0y!q{l;qw9ekv$ZG&Fnx$@JSOMtEyDmYrFvGw0TvP>-
W?2g##m)DksJjp9c$0lNNTZO>n5t#n4EA}74%Yt1%M61fE8L+0tIy+S&s3BUyxJyCk!#o^^4A5qcZp<}fR-
Q&qOOG4MJTCtW+y&udc*t>LoMbrpikd7Hcf?<e3_Y&i0UfX^KpsJXFD<<rauEG`D6TxICHYcJsOCfDGp+Y{%04h4{EQdWRNkiXyo
#bYs<<{|{QN64Snko$02N>kub%l`msew@)L;`=~OXS%-P#-iryND<IFY}>I6@X8EKm7+L4uW?Q@ql9o8$;kCQbx#DNM5cK*80$P-
FI}T1%0PnXWfRT8uK5NU`;{+Mum6R;l3glSmbkt4Pa>Qpq5qVJQ{?y-}SZxiOFWf<~igDTpB^6Swxg-
^?6Q8kW8CyHo_+~h1Qt9D!8o8l>mH3e}u5;*%{5<<`1e1Vai(QY=?C5_2vTKc1%NE%<@F{d`|eaFt$_|?rT1g3uj+hbAx*y{Rz7A
dzc&Tc}xGl*{Ml9Dlu$;DpMe`_^gD?!V!uE!e^HmNSo@oWO!7To*<)j5Z|y1Skxv9TJLmq*Ucc{Y4R<3)#JJ!3Sb*Ct+xc-fu)8+
Dk@lAA(aUX3^+gdJpya?J3|a`6Gnr=DKqSn*N!T2$0d}Fj<|3#w6UBxm!~@=(FM%Gm5?+Sr^!aZ{+^*P8EAJN2MfbCadSf)duID?
2P<r49On}=4vcP>M*PhaERI{Sau_SwCdICp;kYybhrmbWzmkVX$3KsO;bI9415FLRiMU(xlnzuoAWpvjIxXZ!k1HNFx8(PzF(vQa
l38LYUlhln;_cHRvm4=J4_)tI_p4RaZ;~+u8zP96FiUdm9=*JfP{S}hA@>aEJdLhFf5gg$LPOb2Ujb`P)3@!mp!0|vTj}fPi`{lQ
!M(%{fMo($tl|{%2iDK^5WtMZJfH^?g_t3Qw<JpoxY}B7@~M}v-
@d?E8l^B7LFdOqL|Kxbj(>UdIO#KbJMDAWiwSm<gmaKs4cUe5t!fzAm$bLdgU2wV!I{!b#qr}#S2v9|Fmkgxo3=t%l!A3&qt5n(>
9aw))BIBKtHqi8^y$-?q<hF8f}zvJ@zK%I#{+<jo=KSdDQ2OCkOqOAJRvCJ2VqL{1ESQ~omx%KhwF-Wmb`HPpr!4e6~_4NhZY0=`
~K~M2X@Xry!rFh>vxc&<bva~f$Uk*bR=>ozIz9quhPPqT#mV;&qLqB$ro&D0b`20)9H=7jZLn0;q(tZI=SPG@zOXtg%Kr#)@nLli
3Y%Ays6{`L3$gf%N+*TNrky^-Xt1*G7_BU7BX{AB8}%xOt}~tTv+j{HgI8>PjjCOIC~*emTR-
T8I8D3uz&+`^_f>T*(tQsKx=K`;DYxzlY;q4XLog?5B4HZKhYNvNlg&=K6s9&l#o9CF<d;K;5-
G_6daw9DBNW(BjMU@RY9KfhV?C6%dtWn@2O002Sk)EcAUALeogO^_eKUL`I_s06WS(rMz;r<ka&~F+YT}opY1SePGhNhjq{R+eaZ
iD+q=*C)6x4_qK{t=<e9tK)$ZC9vxL(+aO6_JsZfv*>l}Xq*b4xCyT||Jk+QlLUe$+`fG-
*J9uFJP{$~cg^#A>ug@z6rclqdOK7+1t^8WoBXc@kD%>DsTO9KQH000080000X0JBw&1o;F202>bg051Rl08embZb4^dZgfm(VlP
y0Z)|ffLUn0ubZKrcXJvF>a%FIAd0%a1b8}&5WiD`eomWwB+cpq>_pcxb7?ChXE3h{M9#$k>S0GJ;BnvQfg}_LZ!&V{%l5XP~{_n
dZDT%VJAebKF=<dFc$GcC|iBfv6R88y?vqVVK^1>Rp<3#he7Q8&SiZt99w&vh>o_k*NwPp<|0F+TmXR}JHhU9s*u^Y|voQS4X+7c
$Evdju4O^C7ER>*bde=E1ao@Is7ytl8pv^Vu;E#!h=e*W);l9oT)4v}Gs+r04B4y(CQ^>?0oXGncEn=!MM1u1z&o|r6ao)q?Z8Ph
HZ(`&ONr6}xYWAy^l`;wCL-wE6;X9O<(9TFoe0@%#`@2mwBsyBxlQH|~lfl82TB{|`>;bhIBE><UwWI?EpqYD?3I#y)p(GCfDhYW
(nCxw@00$3kdz2Wb)Ryv_lMUC=2N_TK<Byfb%(R9|W_`m3<NF5T}0Ht9+n3!lzR|Kq=khPFJe^fRX<&c(VIZlg%-
XuwS177r6h4@almD)h%l47GZCfdu{H^s%GC_(8=_NX+YJ#9#&WR}BLl4yN^W@yepB9#>lPw4!g^LcYVFUkC`<^1Dveitecw$gRpV
WIPg9`)Vn3^hVG@|#pYq|d`U4VNX?xnvDyLTPLiC72HBd*8ISdS#-
%2Cm36RNU(Aa#Zb&;ks|H=gc679Daq}COus`Lc#hDcyf*I8t=8+7~)`Gz+U%tLuDsNc)TjQLqJvuZLFt)*t4@e@%EaH%@i9c+9W;
6Ch+huaT)_JJq>Z41kU6jfBbQ<#n9*UnBv$HN$8l$RpYplht>RL1%)BWAHD`1exDAC=g$RiEqUjD;QStQjyr?9JLog+dVstTj%6S
A?;o><mxAR&Rtlm&f9V8!sO<JhS#`YU0iCh7g>@2o<08{3qVJ;QuOoVJkuMYFAm|gVIKg)7jwJ^o4m3@yMDaS#2aN2FuxUcJDaGr
y{MJQI5|yghG|`)D-
~tb{FPxAeDs~<|*I;tbQ_b^O%uXQvDnq8?1Q?AuOc>*bYLKD$d5l3Lguh8&C_+UqLjok(b*b+cWQPmlFOuxZ<JNMMPS?s<QGDb2x
KzQ>mn+=&epcHk@8HEQ)>wB+U(Wq5uqQi+hi4p9Lq`9O3Et_fTUFPud&)3yk_M*&R-
Dku38sq>J4v>F<@0)_3O9XrCySdC;}`fLarfXv;yVm+vrR0{@OtiF9PSpU7=y=Gzf?tUM?=Yn%O%<Qev5KX7g68^4&%;$u=p8H+;
D21!M{P@XXzMw3F8C+ajF<Q?%a_JuIM!0lf*64AIBgMkC{Am{p4m<-
k5bXRSa!#J0H|{8%<XLiMM?~wIBLDv~rU7BZdGKmLmJAgiHod+EI-#^d365JmvA950#gPe=HK-
w07$)zxsTLlJz$2q!dO^`mdyZdB+IO+0E78?>}5a@1w66uQ)9EisE!MntwydOKu8K5bAX`D3reEI9gXqH%`iKNONhqIUA??%6*k}
x^iD~Xz0e>LNyJ7hQpJ>*cDH`3COtn<lDM2nBa$?s6^4x;+s7qw{FuWywF`*i<lQxw+Pk3bJ#5Ubi*{A`n|Rcz8kpZ+N^d1+#TIZ
Le=9}jz`7dX|-y(wt^e*@Ai?0m8HPCu=*yB`IA8#eOQS0UwwMzf4vO{cD1pq-`*@{(7O9ipRS;9zJas<08mQ<1QY-
O00;m803iUgDZ*OA0ssKs2LJ#k0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBwMY;a$6Z*OcaaCxOw+iKh}5PkPo40^J`^#>SSD1nwjNCHitmSs_Fc~^-
oxsu!@g#Gu<NWSi+FY&{!Jac9=bB;!?jc#GLt9#cQvD<-
cJ8c|rrL^NtYGtEnusvI?qNt{TEGxAUBlz21DEH9xd#O@*)Vc}3H(ELI=AtO#_Fa`wi5d=ERgH*C_m(d)DR8s5IaIQA34Hkq)|os
4d>n!-
6o3&~SZf2Dt@kP33UnbhrtoYpT+GPG5<)SSWayJ!oJ1ZkYrw92SV&Hf5!ku%&1F^Jb~c_|^n9$|=wbSWVezIH>ABCBi0;jq%O?xf
<shACGg_y>Dq%}3lDHl{3)Aspq8i&HBuEt)Izw&O#U0nLLRpfV+fvHnJ8$fwmw_xwi{vU)CyxDIXPXkCQzuXqp4lXYJFP@AGVb$8
>y4jg{iM{%DU8tu{Wa^=i_)*5z#KlPq9eNy!T)mE@TZ2<*vw6w_4sKXJEJ>coD_75DP`7igIhUah7&s@!nyqjnj7(_mqt`{!Vz{c
bi{<f%{H)(!_c=llC<NHjQV;J?<v?$l+@h3X-56pIGM%qm|}pU#8xWnxGF_VrgWH6f!&VjSG#U-qb+T{qKdiqj>x7Ip?Ggd)`ZR-
<y0?KI$BPE>#>=$F6}AZ0dw3j8i>7m_D)K^GU?+KdrABh|F1NUT9{72wmgWIkGNUj6WGKqBB%ADwRw5%OyYTr9&UgC_<4ugEUxT$
x=Rao5KXtELWYr9lwHg$v0n%M3hp2v6pvqvYAR|OgO_y;Jah(Zj=$ke1FzB@bnh0Y)oEy?MGJbT`3z&2h3G-
dnWbV@Y&>90KRt`mErxzMVfm@XgO(R=oG~ALL)8A#C9)Qp(Fe^FnZbQ4-
Kw9Vi>tTEV##<_Ny^Eahh^alEeCY?nwlc~rx8m0cz=J3`Uat+e^5&U1QY-
O00;m803iUJFH5=I1ONcf3;+Nv0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBwQb98TVd0%02V`yo1WiD`etyWEs+cprr`&SUWR6=FdPLYcn1qk|u0ByPmHtk`%FldRknaGqvQtREi``<gm
AuZbLZh)eDNMv&OX6DV~a5(4hrD&#|ZXcMH!qi(Pbi;bFQCc|FX}0bRb6d&k!5FC>tGB{^Wf_{PJJ~Qd7;Q_=`DC&--Ht7n>jBo}
a>>-L?~DUL-8m0tCzG)D(RP~b-
9xYRCfdHy4*{nv>(0pI`UZSowF87zu<NdCzwfk@_ii$o2>YOG*2p#6Lg=l`YIna#Z3+l>V;8JZwY#y-
6zJtPXVcdVek~>p{;Wf16@#<j*B@K@HNT5FFI5xw>6hP8>u^+A_O8>C0b9}f!ctW+zG=IaXgT@CKO>Zt?03-
)@<(Gjlku%W(1%DeA`M#H3Dt^K3xI>Os*y~1To&Tx`NTth9wZ#CFt-
d7FE`R<+^_N+gW)_cVN>;4Ue?0Ob=Njo?$5SrryQK!iTi9`u$|JG(k_AV1_U#o<pp~&%jx6_V4&!Cm<0fgCuoDGR<Mt#>5&|nJi&
mRK{mvoY=I#Bikt_W)COf6mS3^?bL<AI-
C!M@02cesDu+BrzERUmHIY#V@@+Axy#RK6y~|*_th)hH3H7BUcf!?M34&{(j5nvMy9Jn=TN2e^EYMhms7Z!3To#E!n;m~IV^QX_*
$k7X0((wgl9@)i63harWq%VV6_Ms`_FDzgX{F9Wd^zw$&`4eM{3`J|lDNVnORN4uOjO0oS&;@ejpy@`_ik@5b5=rkk&&_@q+byo1
%*_N4o5^t9jlGNV`OLP$CT6Um677paU~}Db>+!Gw9&;W67Jnh=eIYr+oOeVhae9hdJm1N$Nr-
2UK(KjLU6}|A<OiIS%B@D9|+*_PkkVWN1oisQyecDxamp{r|E@qmZI;aZn6Up;qk>7C?`j-
6hr3Z5LSZc{5<Ltsl2Y(nItY#7Cb(&I<3J``pMz6%*Voj924mwgO>#SAJpKNjPw^B-=eY^cD>DxmWPuwy!!-
1U7JA`r|Yo`_(u>4$4+r(L!EaKY7c2+NM|-
dlwcLU&h{gI$oy<K$rx;sUuSmyq0nv#`a?thCcfb$3eRtlGCnBu>^K8`5^NgbL=mJ5?QE$1gI@B{$K&`ZwZ#!Y*jlOTCjqUB_Mo9
ou73IO^V@e&n&eF<;<ebxDn5S8z-@5QNL#~`g-
)xnOn!P9XOY25^Np|;5Cn8V&l;mC<7|RqIPsK>k4S$gw}pq5%2Y&c7+K4R^c~xSO*Dwp(s2$##uB`hs6Xw6X;?P&pbP5W6j2WZ*P
?Cnl6`<Co(fjj_=v%g1TEhDWHKv3kP<SXNdLWxBCTQq`FZG)y2?AS2h)?{vTG;?MAEgW1rsO5l2CH0OfL-
7%}Hac@z!t{>%7Lg)kj&oL?zgYfB>f?3i@#Qt{k2;kRu>YE_%a@rxuAs(C|0^1rIlN)G6czqNHcu(*pd45<)8`>TJT@iL%esP4$i
U?U`8NDV7^(vR@ANJ;{yq;bj(Qk+(ls)^@&{FyF#IPzmavUy6`swf`x=U&X!J4Lj;UIIvTwz+$*5*?jr}h60$w#n3vO4xfoH`Q)N
$6jkafRYuY^f;ElzrlS98&8eM)TU&iQD<=8mA5cpJ1QY-O00;m803iUO3Yqk51ONbQ3IG5o0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZB+aVPs!(YiVq3E^v8$R@-
jlHV}RHR}5GzAR&s7z7(jjSs<Iuwgu88$fYRY7y=`YY;Gh{C8@+g>VNN0q;9Tv{b0)+&T!_;IYTkVF1EEY2zG;Do<&(g&Mhz18n|
3RsrU*EmY7>yfsn@PCbvRK14_aQE83JY#%8lZs|vELXl$b~%Rp4M(w2fqWqIo{n{{jEP3A&%f4><ey}Ny@g<N;8XYwtCy+dosU^>
g6XMbn+*VmWX^~3$m!+m!C``PVX*qf&5ohzf?yb>l?FQ_|nt~B;XtWnyVvRMn6z`auCxsn#Qb~c;kB{v2xss1)xG};=^XFwmxD}+
;E4x_Avj<xG6G`SYFtC`GEyXHRZ7Wp2Ah0?$S?4>XsW8g1bl>DhgAJwG5h9D22R~iXuNe-$g3|g=Xa!Ovv2B~Wf#nC~j4-
mKCHP@86MQtd(_aQQ&k8BQ1J$<8gvt+Q;TGgnnKtuMyqqR8{+-
mPmr&6z20&E0?GhA$WZbPxH*Djfc@|8@232Mh0wTo5>DXONT)sr@M!JE=;J{g4>Ju;2|G(zKwwk&*>OK;uH+Mkw%)U1M-
oS8QQzsji4s<sgkzDOXq+xeIjF&uv)Hsy9fB_=>$OZXSAl*D;|s&5$K%3rzYnVwpe*^Q?5M;#m6@F~fRs*8Jfw`NE#xL|FhENGD}
DWs3x?-d1*w8H9qf~4n0o7xaMsG3^tz?gf-bWB#qMrTVxlZc9efP%m=QM{Y&ov_D+ec}@I(PT%@;6XF(shTFt3zx)VZk~znUxus<
aMCOBm9MCRWF&=wf&{~a?T?bdQ9D=CRa4a_3dJXY(zx-&O)kXgS6&*7C-
H`V|6>VmF>fq>ha3r|xi<3=KWKa{TguSCp*>+}xXtMrZRD95A81q01;1~~hXmet@jexVaVT(^V-
(tGbqt}YeuwN1I7k?F=fz1o3)RTO!)Rzgm^|ZZf`k(|nPlhW9C=$zX@*>^%Pj=?2q%YAqU*_DKAgPdvBWjqCNBtKG6a9hYN|m8ps
#e{s$cfjQsq31=7N3Z#Kjd&iQFpvMuW$TqULr(Uz#TVj=B7YWkBK#u+NPs?QtiN0g?@AoRV^}TP){ZZM#SL-
W^QO#LwR2C%8p}nkq6i&#{$*o9|(m`&=uopDFAU7Vh$*8A7S#8(PUrQM)@c9qJR6a6LJAN5V0bC?lUGkrRIXW!xt3`|<R9y>NU7)
!4eRVXsvROvQtYJ@TDaM@+E<?j)j<%nzod$J;$7p}|Qw@Cbe$n1$OMYYWl!-
G$bQH1`)T8*HCrit6msV~3fWzH%)IxQLy%uPERS3k7^29e*%HVy_~K68}IgjqD|oQZEaQX5%{;q)h#Df2AwgT}o)|2%4Z>2gqU2u
T(#dM{f?CTsEYnp8n%DQj7hC^~s}l5PSEtn78&N!CJ6Kxj66MAYKJg-N!zC4-
!4{!FEfwe+>lIA3=C`y19J#?T;%uV|aavXa50EO9KQH000080000X0P9W7H=+gr0FMy>05Sjo08embZb4^dZgfm(VlPy0Z)|ffLU
n0ubZKrcaCvlSZ*E_7Wo%_<a$#*>Wq4&{E^v9RS6^@2HV}W;r{K7UNSmXsee|XRL6;6iizZmJ^}#V@MWSuCGO3YNY9q*Z-
yM&#s3z^UVtTM8-tq2u_q#vjoL_0(GPkW9Grh9x^5C{wJ-HICz!z5QMlh+Ygg>_xtl9|WPAo%)jj49Ppq$vdoO7NeYom9pEZ4p3j
VMbdcbztlRZ3}BIjNORl3~rd@%5l;sfW)GR;%INh~W*Dd@@x>I^3ZXb`bvpY`lVnQMS}u=el4|p4Zxlf%yy%aM|`7sb&lhPrond7
)g>eV$Dj_l;YXv%sP{?)91|fT`LxYt{JW`=Lv%cj{ZXLI@t==TVcG<X3UvN*{(96u01f@cc@;f4Rg9XZN;r<*=kjNs-
#=3^27`JU4Y*p2&<LXUFw?;qINU3(@o!sQdK*V0W*8G_OU=72t^C71ZyfMcA$$%3;y=v#J)4aT5$V}NoUz@)%F7Eb=6^j8VIb@ps
g%{uWwyhu2wA7hTVu-
@4&&J#Y;kWba1kDuWAe<Xf@tel9}a$AN>FK?8+R#I&_IYaIh5ueG1yw(m?Ey(U}8zkUoT91>zzHuUX+;kcETPqI2xsLAh#wZj3e$
w!PI#kQ0><jV(Q<VBM2JDbg97tWt;cxK~<0wyRVvQsrZoqV_Y4$;=yahEiUJL;ot)@v1h_*L&%<S#}h>22F}G$Mbxu+K(xkLM$0s
D%Zf|VuQzH0S)={8{Hhh=q9%HNLZXcU6K*!5bA8)jSoe;7{%nB?$Rvx>l4nA1EZ{(bV9|4&S~XFJ*0UFmDvbqiv=>i1(>F?DfkF0
K4Z1p7f5~QAQ{svTh1Pp<gF|G??Z+x`SKUaUdw&ClVGRXl&!9*;zWMOC*YRQNxqyh{!8cUUg<(vE5%;a&%tbtFFYGwk^u1ckPwtT
1hgSBer8o`HR~!@Z+*_iX+l9)4P+_gUU4jGIjwoX=a3slLYzP&vh!?`fCXD~(&)=n35cjaJ}b*Kn_sKDLH7N%;>i%%NlpbhBy=!3
2Fc>5<$%qB{3r$|#4qA-
z~F@YQ5;S=9>d|+F!=xA?~B+Q(Ubj0gQ=pYB>A6>d!wrcY<o=Kzrpu6V;c_x*iJ@hZ6V$u0t}nS{Sl&UHg?V$Sv%hq0j(5nU*HS;
PLU;tc%&Q`Q4!CwJm5O6e7?bsnOR9I*q`VsU*l;z7H_fZ+#zHFG)`!81-dNv?}I=hgi`-CsY;L2OW35KM`2&2L-
K4$^GhSvkagI=u(RKw&8@^OG=;!A_2wrZg;CJa^=)963R<6Fu!FoqyU6VD0XD~9*1N>_Dba$--
n2j^88D=k5(~$OGw^cdz~!D9936PT=O}3CHu$^qg#cSyFa{%30vL&G0lvPz5DO_s4kDz%C7qF2VCJlq)-7-Zf-
Q?B5q(JtvqkAS(;qzY0WiZTV@2mjD%i%MxFLk5@d_G-
i~|1rgO(~qV9~JQyK9(bLS?mCuurI4X|%#Yh(HQ@?vAoKot)2u3&t$x6hEXuNa!P?Qji0cJ|e1j77!^2k+u+w`4GBTB1+rEQpnM;
N-q(`y95YR-
$o2!fCiTE7Sm`JMjE|EG@P`7fPc}dLDNiZTIokms8n+>hKh**O@Iv;ia9afC&w}n&#j2Mahe_nA0ic@294pz&*|_Rg*5KsSUW*>M
5U4w)zwfiAep{hen^LrXTis=%a=o5=-
zcb@^fgt1lR!NW5Ej|qdcEXdn92x!Ud^6lGx<o@|u&>IlH5m@60`qTR~ujgy9#j8BDohCBtfe`R0$`UcCjQqdO6m77Ta6AL|<-
+KsR^lyhuA#aNB_IdJq&gj?iimq!`h8ZF&Ra&~rG$+o(ItJ9{{H!wT_#6HhgmJY>tyq0<bw60Kh(+j8;{usjwg%_LK=V=U6K6LI|
!Nxs-aNI*}A+39Z*SArvU!TexQX32Gal>G*zYZRyh8lb1qVK6VO6_AFACs1n6vCQAJ09+j1Wxd4xLrcoWLMC9B6<FD7+(YfECUW^
2#u4A*C!~2FoQzQ_tg$=yVRg#ao2p(LhuC8L#(YfA`J~|@W;tko@CcNr`;Lh2BuJemJ`MnQCY^@Jk}QS6rYqn4dbel!UFwnk{mQ#
!0K^3P8e!~^F{<uB*bupkzEi<bACT+x}Oxlzj_JRW7xVNEz7u|HjPBVReKp5_Y$xhYG#l{Ba|uVpVpk*3GjUJ^x03d1Zv0C#l;&)
K+44AZ%|7E1QY-O00;m803iSo?nGE40ssJa1ONah0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WVPs!sX>4UKaCwcBO>5gg5Qgvi6~mrnPz1ReTqva}g^-
w%_L2rMkw)^S>s@trRXc?I_s(h+MfNEIf9<^U?99C5mfaqzsvW|>R8^q&z2g9AtqT~mvp&n(s42_ZF}=k<cVxrX44t+G+&O2``xj
>e9m8A3!SNs8V?C!ChfURLLs^!gf3`I=)WQyJV<@lca9l4j1t52R4UMkD3NAi@54_Gmo~i(gdn%xgN*iDUctE|lV5B8L*-
^+<k71_@P-
?Xr5xSj|wTByLDWT)Ts6D|iGy{EQcAU2=GC^hnts88!hL?E%t4b`REqSS70+zlvI*f<;DjO9(Ajc~Ac+9m8`FmYsq>5s-
0>^N<D&#dLk!>X9R4!)=u_2p}_e@POiH#Q2Z>!2Dr>Ee3y8Qw!VI83lQdG9R{`u|ujqn#%<|8C_woy#eBvmn<Hsov8eO!r+`XNC;
h$cbQ6yU}P8uKjYjJ6|iZ5m8D5qe}H2V%c@nMbX{b5Cjw$~`_&9VY1*>Dl$fL6evGdq#>yH_uN`c(N<nb_?FDSacGFTS3W?A?ygS
4*DOBKBAP)GUEacJF>Ea9v=-
g(rJ?JoDbz0{`K_d(p#x@E=?SzjyP`PSuIzZeHf=EOK|aso|;mfQ|A@<81ouuq_(vgymWX1U3?YS{|=g|k;MBn<cCERn?@&_w@Yu
X(0EF+iIx7*yh)!$CJT3WdwVV0mewx&4^T@31QY-O00;m803iTp<&KKn1ONb{3;+Nm0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WV_|G;E^v9BR#9);HV}T-
ui*G3VY1+~1BQB2fndmnY>AUK=`bJ&1V%c`Y$(ztsW?WE|GpzB*^=F)!SrBD<neg--F+WPDLqrNo><TgX`oShLkuuoE>m*H%6q8D
-G<mD5VK?&zj_<1G-
Q<0C|YRMkfK<$w$)G+gf}atEn!kB%Pd#YbT(Pm&jlxicS4xyzI&_EjdqsDHAs6Y+M3IhTq`AhQ_{ktjiU48e~Xj(^{3O5E0U9==`
@NWW;U`U6)eb-$x1+6+Q-
>&SxT6$&5TsMv<aDf#60vYBKUl50n^IeK<sR?8f;AcC`}2aNs{3dU&V<xx2!g3ed9me<JRHe)+!Tf4LVN9LTP7BxFiF|Zaqy1&fV
N5gf9-(d&jr_SMY{g+^k`b@li?|E@Lk3z?nA)-j1e8N(Rs*!4VUpKp-^-
7xf(iGFXn2w6nuNuxcZ71k#TMfch^N|7@GQX50Yzhlv(Wv{pK%E3F=Q1z}a{%~Ka&i+1Qex4H$IMBam1OV9<cT#CLCvM_QF8&|+C
gEixQ<76uhE9}NXK+Vcc(ePUPPIKnz)?Zk-OS@Yf+Plv$-X_s6OUFTbaMK|q`QY8J9%0u_48Q>-
1{Qxi;2wG&c*G5XW@R@SnJeqi#@6?=sK}bzrDvW7jQkF;jj(PR9r?jc_oL|_5QufWpmWuewuho&wp^0fr<p(bzaR8-
NH~9Tzt2fVldZS#*5%Qmh;5B-
3Js<e*2JA_tY}mUW(@fRB?cCl8xL5V1YmYdRkAP}W1%UqXAp|mfLNqtpSj5nP*k1cs={~#JTPgA*cY(Ya9IyUE0o-
6ia;!7kR`8Pz0a_B$A8=#X~--DeuTNeFFJq)`*W>y<yuQ{W5)${3X?fOLn||$^7^6fK?ZH`Z+r`^FGt}=O&qrN0wF-gel#H;bMn*
3<9?|I?bru78!hN+Iad-6`u|lL`r7?pD*CQ`D;<X+rDN_8ntf5&R()>Cc-
}KMf1mDU{I%s6rxTyw8B$|BjiOq3S|GjOr7y#I!0wmObUnLE@+G$Hd3d7Q(}vE%`o8S0|H-
d8c|V;_1FzlC&FtNW4?o|M9}$l%qtD2_%d^jaoX&CI5&ir&k~NU`{zHZpm=X^gSFU^qJiQ8RL8;agQ>qmb=zwCKMq%4t{e8xfDde
-ksxDd~CO-5XwWwzD-VxHB9d@%)6RQMh$6Sv%PW|FUtUF-
>rJB}s)7j9~3B$m!4uA(diY2kU0c2{kN&{ei3)C+k&i0@|j(LW9Nf>x*6pkSxSdPB1898}GOBe2+R~Pd$zgdvwa3jH_SDHVdIEYQ
B#a;U$4G>}k2{m-L2PO<yPO9#{Kxyf&wVbT1KwI1t=by$M9_}6c!y||8o*-+Q9$E~_>J0ztWeQQ~gb>>?Kz<1Jg<r?;oEdw5-
s7OZz`PnD)0%C*6(6=s<Ja!z^8Ec|E~MC<V@vkn`wA0L3s+o63}5}XW)ZmdN)qm>1WdjG=F?ibd+UM=*8;v1w>|f*M*B`=;ZFBzY
<LNT8uS}tJ7<qu(69^o8_CfGug%F0t<)XJ3>6Bmk*~xzc%_}JR=CT}?O>c$6%S4?hiyJk-
p)(7sOvoZrxD&Dt}iamP{M+iMgIX%O9KQH000080000X06SWoyQTvG05b>x044wc08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrca
%F90ZDM6|E^v8;Rc&wEHW2=<Uvc1<Nr0jO+m|AR3m8Gx4ak~cb%z3mA+XX}W=fG7NyQNi|MwnA*_J&o^A}n7^4#5XFJg>6Xw}>}G
%d8)YBRvr2#3&Hp&D=-
1iRq|>x0%hZLnaBCCS?87RqwnyWU_~f@nK!9B`$y<4$O0lVp@VTdhWiqBs~v#4;cPx8wW4s`Ap&a^9eFPqJ@>%3-
0kywl3zt4oqU=U>ak{Nrbs!MnptdH4JLFE9D^mn2EJ9aIH1u3^JfEitX!>+KXI2W}dB3$>_R1~(t5M01+}{k)c77_j153zd>0^|n
QWE@fWJGSCJX%L>~`;nFM%j$#eOLGX`A{%5$b2!C_g<GnH3L<A5Pu<hKyj;<0_>Qxzh7&$3IW%pkfv9vcZj~f45Gs*&e1gAAfYBZ
#~Bl@1;cUSTE*?a0b5swOlV@J#^iL`J}mlW15iIEjCv|I(nnz%503qrw!CbEt+Emx<+NqWgFd7fx2q~4-Qv*qnsQ&&d-
;>lxBOT*LCO<_Z7XB>D*!MhGsoznm8SOJCik7EGB4m!P6Xi8C&ek3PKzT@CWCj#&-7l#2ZI)fdpNGY-
5)ljygF=70@d49x;j+Vb*okOL2<xUa2w4@O?LwYdJA<m}H@ocC9!ej!FwoioxE9$=O?D+`nnEuXa+)a-
;u;5Ftzj0~(yFpHVBp^+T5T=DolGX#@D>c}%eSU_A%KByJwi03%VJ72oJ)!G4jIX|GftCb;lYM?A1kGLY^zh~5AD@V_$t{SbDoTA
ur4X0j(6E?KjkYqP^KF=&7-63&I6Qv3kK-
K+b~>E7ic5*+Crg(P&5f;eM@LUy9LEAq+raL~gZ2Zok^}HHnFS#454<r*{)Fx8C94AFF`VUth3$sBDU|o?jDE(-
{p@rnDq7l{tdMS?*BO-
f!f9mILZYSZBI^9;*H{VbFYOeJR;|+Ng=h*I=VP_pQGQszrzF5)MO~r*YP<?k(~?AlEb>PKO|+7Wo$V%R4juYw(cgTg?9_Tj$#-
a6?BwojWa6Q`l%C<y`qS5j<^Q&r^pOnLY_W-BnnT}tcK_pmK}8=eD(M{YVwU4+dNVO@3?HuLMW4tv_+Hkq|KB3$i%X}i;&iy_rfj
vTsS{W<#n|aihmkJeOQ`VO8&ypH(gOU`3lmmr87W^)w7jl`kI&`Pv{RD}9<ky_(#+yBPiXfRkB<+ucyR-hA5cpJ1QY-
O00;m803iUE^hZa60{{RN2mk;m0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3mZeMVDbZBpGE^v93RZ(l)I1qmKubAq|2Co|^9LK^QlwMjwL$Z{lFG*Mwdv>ElmRw10cUc1c5%&x4m)uCQ
*V;BM+&-*rY39?+H{XmHV^>;Ba1Y#p>6L}$&OK-awQdlE0uHvn?~Ja|TF8}#E0nk~yd?|eaO;YSF_vX(qgz<5*1hWuu2vx0P8$bY
DebruTG=cc*X&N!LXV%1R;%&d?(6_nRkb!a!o1y}a!c87get)Y9RJ_N5V9-_n9$%F9=K{G=BwIm=c!Q%+-
&R|8d19fW`BWoW}X54LaGb@oqLmNgDz)&k(Iz$QB<@ey1WR+Vhxm0@QL33XSlEkpSkSu)EI4|I|vKdc5cUtZ1nYERh~I66q*VZzn
9odNS4UzZ3((}UGFF={*4RwliL>SoOPj6Z(w!?GYZwZMyQ29m|*=QXT4j`{-g{J@SX?)jp#>t4e`bEr+7kkNHtZkW_$1ce5-
D7D+UT+A3dJ$*iUeSUpP}6V3!|*fa2i=i=23A9nu_>QPl>y!_}m`RmgZ^X=eimz4P>yhjlhPW9e6&eED$8glA9Ic;0kS_4n!Li|h
0ABTI_-CDY~E^7P0KjrqM@<i?rZL@;5OK#m6vycd<aZF?nZVqqW@w>5SS@)7?XS2aq~P7oZmgJ_Yk!dEd*OBw)UEk;#dXobf$4n|
Kx%Cvr7)v-#GZmI@TZH3siu?uFfle|WD+%934Jn8vAJv(lkCC{6?v3GnBQ`BL<;$4TT$-^KT?E>yE4A<-
?7V7R+?StVnJ2?Kx)T;%Y{2C{1f*(Ao8zSh?0_;|?>QM`o2aw|BcF30J*B{O<DCcC{MbRtXA`#WARc!h}*A3d581v(GF?9#~)T<Z
9IMUgqr=xi;td_Lal#ot#HbK==P$<B^av^=M6*SSCF)cv_itX__l3Kwv&A~Ng*U>F-
gri%^GF${DG~96*Vi0Om2Fx$LsGlI_V=J26-Av+FltWu2SYE)FSCmKR?*?q(-
|zpxH^aL)Kc<|ARw3GQx}{<VmZP|cQHLbI{RHfG9kMwvegBBHOD72h+o5p+E$#1*Iw#%~w0dy&DpnhRc_j7m8);3PhB(2nV$ah_$
t(2*abmC`*PD3CU9!uYMtEQ@muYbCxwONa8?fSqXcqAq*Ib+yi$6}vj4r3E%gb|;UDRLpA5cpJ1QY-
O00;m803iV4`PS=g0{{RT2mk;h0000_aAj^mXJu}5Ole{-RBvx=b1y=5X>4?9ZZC6aWo&FNaCwbY+iv4F5PjEI4A>V7(5l-$6-
HH{*i9Efjl^i2?L%7#v@}xKP^3yywT&SE-
l3>#l3i4QZJ9H3X6DR=mC+64dDXejV4j0$T5TL~rL^NtXl0{lJhK;72tEGQc6_s<R$N9=<+0MV&<01GpKDZZFS}Z(1P)ru@clt6h
i4Z>Q4b0wR`9@8DRGk*?z~+pCBRK>w@`}0#qjPYu+D5Fpr_DHLq?GKqm9=}YjhhnoU;TNi{q4pqTR&3iKu`Q8!ZEje+(BE;WL*VU
Kyj!1OmbWHm$p`IO?^XXi#^KoK{kEw{Sa1SPa_0ci+FCJdP$mX7K)NE=Rqlvks03t+v96e{pn8P@WwkSUD~fniLg3N?hiFR7aH;y
2J!LdlV->aWPdd^?&k;+)XzAd5L?*Vlyz1KyfOw1-
qv*q<Eth#>tpnHvCSo@r$6KVt5vw`x3YCw21WiPxa(ueP$ug*689@+=W5zFt^>&i_zNLKA@Cy8e_QAfpw)&*=Ro-rXR09-
`wwZD@~ul8>;*3{nbhjjd@G&?(p&U{xEBPg|a0aH!fFr$}M5gtYrt&4f4RAGncux6k^-
aIOJchsShXhM083NMAznZeFAVLXkz68{2Mq7-A7>-
Toov{@F=7N_keJE&=O%t7HXrrHt7dRD|zWP`eICI)Tw<ap~$|*evW+h+g01G@|*IssdwDgA)QuG3x*Yw-
d%tC^?J99S2lPquywEx(e1Q;?Am^!UPHIs+SOs;vG?QOHsg?o$q9_7CHf3DtaH`7A84zf2e%nB*h*gb@%&<!zhGh6>Ct|7|LOXM+
$@%4XlKP6%vet;3++&%Eoh7Rg`CYT&wlF^@WB1F4gF_`ML1esV>G>hl#VpvC9oMJbpN-Zxl{NMa4eOTJ22$IX$?}VnietkJ%ME!?
Bft!%MC^BkVtu&aowdwwgsk-e`Dd;-
1m%FY0)@=mgG;Xf=tVs1QUYa;Hvife8Gbk+^sTq+J~F6=i~+C>3_oguFWG!=&CUku{M_!ZhIlM-Ye8`-
7k?<*BsHjfxOcNm(xWc6j<shB6)U@_)Cy?()p`n<!$jwE%#4H!TEgtn5g<|p}@;h1i<~0<X^b7!)6)a!gXu1@S8-
``G?!v9kpZV%jiE)O9KQH000080000X00a&^e2W7B0PY6>044wc08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcbY*gFX>MU`E^v9
3RoiacMi71HR}2<KK(!>}1VNArP=FwD3j={IL{1*+xWtMaN!yZ3W-
qZ+RsY`E<*qKN93XnI$+?_4bLB#HEtKWL8mq7@L9~6R3~(ts!;R>qPLd!~7@zd2!F7DGR@6zda5zO#bqXWKn<Yv!ZR}FW3~sxwdD
}^YYm+49>~c1{y16btT*8EK$*t{0gQ;SF-o45H;Q2on`LAV>-*2B~FJJ6_VxuHUYFvOut%+1Ad5h^+-
dG%iHVXcQ>rP?@KW7B@#R`S>80Hj{@PFft#u4PNo#i+I`Z;&f(E9)aodU*21qno-
j=YUn0M%eH<+AoKdu(svehR5@5?IG`2EX`X6z<Q9bX2TxeK&sg{Qem3DD`4to2KQaTBR<?=m?Yxjqu4ayHu)EDT{fF8d|=AiYm#4
gibaaXwVo`Is<9jxqm1#C^AnvXG1c9ri(+B<a#43aP?GHrj=QbkNcAmeA|+@FRd?}v3-
MgLXwU|_v4rmxfX#7ssbgSH)o2&AGk2z+ODxmL!40WFnNxf=)9;`T}6pgrv`|iD=LNDV5#jqSd@B&O%w4P$-
1*<673I$#q?@=>Gi18IsNSR-Ob0_fe}IUmQpVF1frD-WTmKxMS4=;XfV81UF}EfA`4hWjZT&_YZmz{mI1o<>IqZWH@reW=ZEgBC>
h#{|2K%Mr5-
~qDswv5p#WjDomH_!ld>SEfHdW2$2_+DJ2M!;g$8VUvk9XWM$^SSUd}`C!|YP*f#$;*iVvhdw}&BY+0fjO*Me0wZ2bi)zSxc$K%S
!=Jb41!V7g;|HYo_w=0|`5%ukMoF|A#L#D_d4kkh*8Q|O=~_|u3-lt}md_0t-
^K9#i2EKsg7wtPQ3Vb!w0VPAb`d?@?(T?1>4vd;g;jfUL(2w@Vx&D+p7IuaG{-
PwOMPSEE)r_$&Bqp|WC<gYGHPt79sJr{IHw&7*>S>oCq1DCXGSdApwMk3VyA@v>G&p?t)-+%o5>Y7*{eNp_$oG?0kt&qH-
$*xgX<l(+q6ZXMM2j=dLkaXWU^mG}8HUt1Zx9AzCwjhX}D?)Y0bh2e;(<2+xWuO0rm2s;>%S|XopeFftzf|ry8avW*$#!IYH1>~J
xRF1na=Q4XA^F`t(mg47T?>~ZZ>Gm|{6~%)hm)Zu!~aoodvo)iDmRoc`43P_0|XQR000O8001EX%vmN<T>$_9YXSfOD*ylhPjF>!
L1$%dbWCYtFH~=DY;!L{b!lvLX>KocWpZt4ZeeU+YiVq3E^v8OQNd1xFc7`-6=P43uzbKK9K2|ZM)$Cu)Q}1TR-wh|H11}@zdK#P
tXxXpy!U42wIw$|RkeWwVO4<{Mn??VTF07=vpz}M$SI225w7*?4lVEc&>6dw8EG(9_bY>f&B3Gh;!#;WV3H)-
A8ic{w(y~C(_>omAqP#J&$bE3xA39-
r%WTG=#W#j!lqGK4us#q5H{tW0%m82+BKMi3p@rE8~vlrd6v0Vt9S?p_%eOJS$l05PRsulO=`9wlsv5Pm&(R8+dta$YVjbpv6rCn
5a={FomAnO%$R1f@b2OH_U=*UxX3GwE0t=^tBS*@TvGA1$YSKBx)%&Ij7Z*i7AgG2dtP7}q!8VxN&KYj%ah{ch-wSUy?<iOQdJ{4
abbgA@Y7{}@w)Qk#I{q@B#Jdu!Cx-<Z&K4uW8#Fm-(C9N=-
#7f=U1h2KC@*1^z<Oh&nYCoP)h>@6aWAK2mk;8Apo6R*PA*4000OA001ih002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLY&cZE
0>{Y+r0?b963nc}-
ElZo)7Oz2_^e>;RQYk#?NaNxLvjLcn1=S6SmirZlM%XMlizpG)Z=7t4P3^LtJcd<#|8BuW9R3QXJiK%kuSq{w&|g=qSoqNshq5r5
mFqm4~l<8ClvXpK{L><GyTAyhoN8Z<VrQ%+l))^x~0g>B4U1n{eJ@QJ!aP=eYka~&MIB(>=P)<l{`jIq}Ovjt3^PPepjs>KW3b48
@;9qPy0-Z<^|@iKwu*SW^uxl7i<`3w{i%Iqp4AiH-rAw{HMx@iVJfLwX_H#UkWBpcf-zurGqEc)RR(_T+0$APMsE^~GtYi8_^S;{
5Xpu-
S3^5C8QYWBV&hfW2iV?358NyiT53rPR{gLO|TyWp9I3`VY>E?iMsn|_J1n@4P+Y(&O~4+!NDGx51zFIoR!MEn6zO9KQH00008000
0X0A88DA!Y;s05}T(04)Fj08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcbZ1{@WprO{Wpi_3XJvCPaCwbZZExE)5dN-Tao`YC+GH
U?(JwAsVCcGTK$`?ZHeg5sgOMnktwahWo!ChI-*-n+mJ|oc{J|2*dwK4;<DD2|S6VmV*4%*+yt4RT3gzHRG-
73V3$3u0uY`qr$x%+g#tL(%gM?da1!W^qqhO3BNo{ls%VoWB8zYuWkZq@p1Fn>I+)1r$lqrf*8_}Qtx<U(=&1NN44umNDf7Hr}tx
J-
G+np+*5;d&3sv41&ZaW{#<iO3!&Y_Z}%V72atTXcj@E7300#Kz03%@Vx{zzIl*GdF&`WY^*fPZ+i5uc3FCS^(wjPzOx=|I&o0AN|
-^?!ojM9nvi1E)P-<;ED2FOlQ-Ahum2OBt3+S%JP6#>ff@mH`(XAX*BiSP7T1D9JL=#s?wpiSM|5h=tVtUnC?thmKo2pfHqI;K7V
{&<E7WRuUkoTsnaAy8+VKX*LmT`8GYvp_MB2TRFTt&4LJ}e%T5Xy2I3s%*6wiMW;qsq|l<^^=)89Z+sF@{VJ40jm~3vQZ`~8N+-
;+uiBL2$pf@S0QfV!%?5&yxgHc2R&TD*8&Br%ys;xT0}$n;+K6P>AY{KR;B0I(?0yKIrxxz;qJ2N?RNN6Cy<=JySi7~8tw`C)zq6
Bec2dE~AM=y1EIX)Kp(>11anB}Rz5c+N-P9f3R}@Jno1Vl6PIVYq!z?WEDcvsZp+pz5%8pbqz$2+6A%Wcaa-
5t@jiDir54pw;@uYa4j}?(}=S)g^IWUCW2$p+QUyjFt(ywNZq)^n-Sm#acA?!4~-
(W<%?9$_SBh)pwW7mT%_PmN`0BxpEFw?`U(YyMt^n+sAv58?vY)jEO_~akhMW-
B1`5}Kt$suCc2qkqaDvDmPzeYjqhzE?F(nDHP*U?VRu3J$_K8MG_BCg5an;7An{q0bt@qQP)>kwjEv)OD0tz8ZJvf9HBc%=K_Uq(
UhZ`30>-uEpk!iz>n-
A~{cQozpjFve=Um{q}&@%fFqQLOl;v13IWXgIn2^7rRI&oR2ubPB~qAQsH6mUL@+%PjY2*vU&IkFvBFN|AjQ&QF5|<FRf8hlU{^4
HxRasctHg@&%R^F!07Myk*|Z53M_`;=EZ*MopF<8e6JWvm0EFta<OFp`OK73F+DF-DwWJX>9QY{N>rQAb7bx^xcuM2kF)ztK7G=J
XWRes+6qv;45M_#bVd`0mJVaUWzqEZDMM&z-
Gsh6oDPxE*=L@Zr2Gm2d3}7iPA;l{YhtZCybMr4y?sVsUGI&(}S_eYldS^tc0PfNw+|)*lm6+KFTry`RIplMI)cSqCE2j^tn3lXh
~q4q=HRt@2AVdSbPaGqfsijVz0xzm~u}j?sk)pI_a!v>epa};r}A21C6hO`pUNhCQqQhl)eJ9XGp|id;#C+mGP>QLHTlA7JjG)u_
ztBDa|50!ye6F{0dmSJ<SvB23HpsU+{*7o{;<pP)h>@6aWAK2mk;8Api%o^QZCz008w3001xm002*LWo|)dWo~p#X<{!_Z*OdKFG
6)`Y;<XEFLY;Lb7f(2V`yJ(Wpi_3XJvCPaCx;?TW{Mo6n^)wAUFh-
09i;d^u>dR4PCnpXp^AJ1`J7H&=O^{lSq}M5*wcX`_3ULi;BG@dzc;~>+oE@b7v@}H%isSu9+o<GhM8?Ave6{E6p0xaAVjCC=Y@G
4=0`Bda11AuxlkrQ420@PAQ#CDy<r_SX7<uG+!);Xj-
K$VNxo~tWeSfo;)v<=KcAPE6{LVcPk+?f@u8TcS>5mv6IP!nXN2H$t$vEvaESh*v%~F$q3UcGb5!aY)Yoz6JzykLg4w@alIvTBqY
d_ueeR9qtc8}nx;7%i8e_cyQm0Y^-^8|KAH)`$serl_<OCD4ho1cgg33-(sbf@eJsEl;LH6-
uQeQj#HEt_In`1P;qRp+#2!Qo?`?1H8}bvcSXWzOl}k?1X^s2^B=bAMH*GBn;XfCmB<g`{ElS9y@VM{*&<=44oHQj$dnY{M-
~|f2&Ie?jk(L=V*w<J-gn2dm0igD-fbIbWmdK*vG#yOzX{_Agtl?zmNPGG(;)ctTYj6b6Vn)Y^{b_Lhb|i6sU;?GW2x%;n1yB5O2
DyL=gDP}dPn<8IDkI=0!0$Zke(VB1yf*wliaPFEGy)R|*rFnLRG-
R=^K``6uuXE2kw(bGkuvi3JPoPP+(1bg;JWp(@ZDE|nlKHp9z)v;%k`ok63GENCOC_tjbml*AP-
b$c<#+RVidKKS&lHh;v7G*O)D!Jp3t*Dr)SOdtR!c@%+5a1^hsJ5k~JtzhrrsnoAJRh1}w>l=$w6I*fHKa2;&0Y!fuluN-
!bH^hgxy<%sKu2~+Hfada|P28tZMlcjswS3t@vj5w5ou?CQ94)YB~T>%_Bicdv%D3Dh|8|zd-
WjRXCdIBBI#}huUnTbsgy69;U7Xci{PcY-liQ#YgmsF1urt^`Cfx<ThZ!LN6Ua(xoF&f7Q?Hwft14AQ}I9stOdd9xoJ=;+n!mdE6
vFV_vqPGn%1)GuGpb@@N-
<#m!oBjPzrJ?h3*0umKspxb%C5>4P@}k_6zsU~!!TpGw+~3I^8s0}E72yS?(X{5Uoh6{VRKt3&R0kssdVDsXN`aZ)$va8&FA4@mP
zY8g*B^iX`PWNuHQM05(h$*{+SS7M{$WH=-|Db~3J4}<Z9bGH{mn6-
xP8FD30tFsiMtwZA5~Y^Qx|V<C?`WWhb67~*G_0&=H$xRWcBQ@l#(*+(D`V6rdg~hY$TE>S#P7L;aw)W6@gH+N=V|n*w@*htS@xj
+Lfqbf|BJHME!71E~anKGt#4i$(@tWE(?ZqEy_fyyvPC1qp)kRm$~_w^;-^?6^1DHf~ikI%OJuWjGOsxP-wR;r!zv;@(V949i}yH
wQ9Mx0&)m7GOG7*oq9?hDa7WHt4QI2BdP^tyuoCGmp-
3v?LhYXR$QtQ5adtv?8l#nYs_<qZYgX_zJiUP9njss4DX%00hJL#A&0U$<jo*MTu(1S?(aO$1`+QToXJ;2@e1oS06dh3K`_hh=pH
Yu;dS*Ybm4;ZKLqtd-vyy$XC&&JANqb7!u%3kfAe`Zln0zIg8RfaLkJ<OVI;afO;4mATJ{-
y(NEfsB^Nl~Ls76OD@);ZU&p=ofx!axY(bg-r%2EJ+tcu-q&hqQ_B@-
wsJ^+n`Un%w5A4Z5P)h>@6aWAK2mk;8ApoiXcgu|g001Zo001Tc002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLY>WZfj|7XD)D
gjaE%>+c*%t>sJiaL!`pd9`@$O0g52)7TYF4>n?WD1`aKaZ8kKil2lzIoBzHuBqhsDQLGWfGC$rt&b)b4p6Bz8)b~=a!5gEdAlep
n18!riht`_4Mdv^pkB(M=-yqmdYu>P>8L`GH&+{x>S+j-
3V%7Q1;$i`E+cJXCv{iU%w9B$Iw((mP*ZY0TKxusb&&}oH;*ZOVKi^!vPKZ@i8;kvlmuuAiMs;hcCom_z@&AR<9>04EusQ~rW<Z|
+bWO(!+usSPd%R)ru&%1ASH^CIujT~#o^pY<UmkxA(cZoMd-3+o)#V46!S4Xiz-YA(8Pd2z=Tp`M@uzg|h_X?PW^@|$R&KZ0WLeh
W3Kn7cVr!aCVIi2-
6!L*$K7rbQr;#HTc?qZI;Jk%@;fjFciE}P1f)Yf+_w`L|=#S3tg_1Qam8tK)b~FJy={F#tmOd7gVU%R1Gbku<<*1AZ#=^s6S*_6*
d5^pZ>+&+}p%PG_xHXdDk42J&4h+NC(lmPl&OhtVI<LMMsf$&9CeI&O8x^`*v{=xo3dSkR$Ftw$c@8Uz&I3Rd3;|-
uXYheosF3zBEmoe=%!T0Nyr5$(mC*NbZz$69CHftrejdxknW?f7(PCguv<_K1KV!gSmZ4CT9ZMWsaWW*uORw-Ga1Wd4pd-
)+&Hzn~u;X+|Y7lO(YhX=mgl<R-q3|Q6Pe?v%H-$#lz8AnW<>Fdn>Rvw93s@=PJ!-
1@zE6+?XGj9HOYBJw;9~lCDu8eZt`4Nqa3MHgDm%+=LK-W}%C$=RqC6@+&yOlEq(k^is17f!H8$=C=>WH_-;-+ky-PaZC=B@ylDx
|UR4>OtjX#$mYxL9Y@vf>?C~OgVqH_2vREkTv7oB<vJ|X1t&>K~B%Yu&-
hZ|IJ>eKXe@P}Kj%ROTI)EroiS*qOpskeeq76tW+4NdRh?(Ue;-
5p_C)2%m*oq(2|RQ{BjWT2lzw3P{0UNlYc`(F9{L~bP3?2J3psbK%R1jfsPO2O}BjTH$jx!g)>p$4WJu?gNnxv(O|i%rF;rJ%jFa
cL>JtfApBfe4KpncyUL@+{|O>6MZ?G#`v3IYE})y#4t4%@vh$bWOxY)?$mZLoz0*RIawN<-
2Ki==c0(({M`+9n{}?C;dfvlF|`8y`SwIInHh)sg3rggF~z5J7e#mAgxw3FMOD0^KXdznobBCS=U|5Pc6ArS;5#RhGYjXe;6e7IJ
#WENhg<_t)E{nW5E1ED8;Rx{4ZSkP}88R;3G9^=(?G=T{t)O1K;6vGostXV^_(hVh&qjDYaB1H+wh)p=%v;x~a_a3)ViRJIv4vMT
^!;s`V5OJK`?(l^;is@S@3%@P-wmTJpkql6G{m!VH$^NEoPVEUO<-
9*=(}_xU9o_A3<nf6%#L^P!h1{3cD;zf7&9b)LE@tP=DllRO7jg8b<h{6>#N^J^z9HWcMkOyKQkmK!~y-;DGAiUY)D2`gSRb{4-
U8FkbA`uZ)kQtYYhKTt~p1QY-O00;m803iSvD-2pM0RRB~0RR9d0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9cZDn6>Z+9+mc}<W(Yr`-Mh420qBBvCxuwBLoWH1UFg|e2dJqOQLT93pIvclSx{r5R>TH=F^txtN-uO`<*
Rn<NBgjEHm?Hn;kYaL5A&Uzv0fzgtYO^a9Jde30kf1Sk%%yZ@FhP@on^0w&@#%8c{u8I57S;i9!A*4TB1sZEON~;@8E5)Z`4rNeD
I`{&#QM`b=XYfpgfUpRIZF}>QTlbS*?c_bHMQ*&S9kr6vMG)Jr_iw9rDCf4)agvoSmdVgtg&|2cK5F!eOgF?(CLd9Yj|i$K3jMI(
El2GTmxdUQh1KT<o*wTXAnNARtWHvpU?g8&#)n}geC{wQAaP&csCYuhN=L3kVuL=^FMqR&)Y=S|WV4+!ud?wNv5Ag>QW?)ogame*
%{qKP<{<t7P)h>@6aWAK2mk;8ApodOk^PYb003|d001HY002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLZBYZ!U0otyXPs+cpsX
?q6}>K12po0mZ&~Z~-Gtw*qMs)Xp}*2n<F#$4n$rBdI2a;s4${Qi>%nN!wup5=-
Rqx#!*~gjkrufH$U`fZrg<Th#u<!B^$fO^HyKQp4I<kWe+HS8trh8oYG(nGj+$T3b`WYPD{BV{x?tRn^9NkXjory)xR3M(x_2GrB
!6NAH!sb)ER);{C<y<Kpbo>hzD<mw6f&KF$6Pi}UtWmgUA`cV@;+FU#guX_6-
c;{Q{lJwE!;Xug;&uI6WRm_j0I)CDONDF~%kwKcaEo#W5kRCS3S3o#yzM$&C{4h61ZBXv<?lKaO=A2$VQZ`}k6mHRQgc?Zth$q4A
N@_|(GZgz`45uP0D2$c8K8pt0&KGn`konu1MDU{0jaXcLnltcJamJOa+Yix@_j&~kzC^nklt=t|!OVo@shIdCEdj)hYq=(87<ZgI
o56WZ3lp{QUOajLxTe~DnQ#SYdn(SO&2O-W3r3-
vafudoz^g%C8g;x63$hSQUiE_^e;Y5J!iSQGlrm&;vkk_>rleo6;BOQ6PMGJu$!ad^xHV$@y`F_%Ou(`Rz+_xU)r)5BF1c>a;D4h
`Ds4WJ%<2VL#h7jY-)ur;uczjH@75qtZ9RcM4tJ-gS+{kj@IHGpMD6Y4Jy3{9L-
l{qoXQg>Sn+)i+NWrBVy3+X$)4^`Yh9l}NYUf^~>2D3YlN3&(Cp$&sy%>P?xN#O{vSuriem=Bs%gIsixTczJ?e7Te+l>ANz7PspE
Z}Avx?LzR0bJNr5=BD|kId&C+h|Q*qm(GZ_gZOLLPbr3I%Ghj&X6%aF56P)vIumew!E=6CXOcfBvG+gSV52q#jxzS(&6c_H;q&HO
dcB_fpu?$_2altInc+nNIhGJwwx7BRl7q#cY|mMb5Fip*ap+#dO=w1<)%vB{s4<!t33kpG%QL&;(iv69}BcrbKK+G@+lRrSyks1E
Gb3V#KZah;T5&xDJ5O5)bxWS*|^7@|ML9m_m7{+!M(W>9inB0)0inyyg-
*zCGm8d9(*SLvP7NZ($oc|1#C@Y`}32BCg=aJEK~6$<5}u{3;ESJq*^_IIYjay4N^xZ^9|<r+=w%nl@D_3pq9>sb04nG&qI%%u(U
<emt)-Oq16_@Dnq46p2=Vyf`ZiC+q_7jmw1qL^MNxZ?ZZ3;FoRQBmaNem>Np$X{-
FFOsO79AB2+DWtALyYQ(F8wv`?0S%1p<m7EFM=L}?>=_FER^+gzxnr9gPJZhA;h;kPxXplJJc+PB%%XuU#i1iRyW<AOb29stHkoB
ms%7k!pn5ZQ-~X|GCY7=VwMH@r`QrgoD(hZ0Baa|~WLYasQCi37Pq*L+!Mpq3{E-
<DpNKJvr`wRgASs~P9@b5?iH{^hMh@BUw@@|{G)%gkZu{G563aV_Zv+||r~u<wOsVey|v(NrQWy|(s(uq+D2lw^6?kAAP4y`pmeY
+D=>Xop#E`}-<euy|*-)A*Z?sIM+AF3zc`#_l@$22e`_1QY-O00;m803iU|D{PCW1poje4FCWq0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZCIbVqa!ubYo~PaCv=J+j84B5Pj!YY|)31u|(U=G!JUzOyWA1)`>l~+&<Wj2BIJdF$FLHXj`>B)351=^-
H=7kQ61k(St|=XU|@+7cj>D6eB43RKP^IYz9v2ya!`_r*h557C2m-
9RpWmFv68aS$y&_ALRm^xOXXIEQ%&Z&tW*6l!y?+A;@{5jYBD=9d}YI8%5Qc5dl4O^Ss8DO4y7Sq5*NKXU-KBahhh@h#LH6DwI3T
%c)cy7@)P`|4=KkCyIt2j^6xwbaoDXcwiS+n68&#Jz$>>FWz=JeeLe2dl27=(QxH;!XBgH;N#%<Xn1yn(ng@(c_DKV8}`acmy63U
2iMOJ;`I6J<khZUIba<Ep2LzJACqYK_W0!R_u=5p`}1{<2=IqQyRYM7IhMD}ky++)>CAF=x!-
+xy|f~uP%XJ}GRwtshH(~VInmnTW0dRc=39yHNw9)-
0wZeeM5y=Ivy;=O43BMQWZ{<9Eh^Hb(qXM)LU&&6UhQwYf=)ceNK!ioEQz9MEG96dqZ~Rtr1;15*8}TJ0^I|8_Pm+2j6}7SsVzq_
1Jp<xNgIN?XcP7P(CwmW-7Xo{U^_6$`PBBw(lxnO-~;=WdWybs>N^J1*%+^OeuP7v=e)22Oo=6+CtwSn34BxFW&$jq3&^Ds9r{!-
%DKAn3tr$!|1Q5=onNWzowj#RN8(Cd+2{U`u=uj>St!g<ju>!R#B?;=E>s3|Kr^gfJh{x>_u8e>0dA%iYh7k;{jf@tqk8;|36V~P
iy5wwa+V~G4uZ-FV2zUmE@S4}JLzU|%&2^OySpSpua@4EB+z@Cxx`@p!Shla8KaF?0Q1s1@H{{~P_ckEuwwBXxtvRikyNf_<ec9R
vl%y*B_#9H9{$$xh=_mQ+v~tws@N}f;H8IEp_g-^OF~Yt|FyZRoxuEJuW`SYc-4o!@A+5bypJORg|^bkTS0YHQQ--t<R?fApS2R-
qw_c`ti_f=csd1s%Vkcjx#kQx;6qt+duJM640@;e2o1;f>khiwsci38eK|eMB{tDPSdASv`Mh6Yk|33!ZcI#DVDE4Fkx}X?H*||a
_zVw#v{D@+eHcL90fIu#HS!ds7DYSfn4Dv4$NX4nYZb?YUHbhVJhTZOuUVVh2T?8JHHI6B!%wPp+b5U=^#-
0TmXpu*uU1oSvirHOmaljsq1Cp0*f4OU#|sPvzvI%a0zyMJPX5P}kyP9)YJ)ahqV#-LsvCtP{Mq9#@Q@1?lak~SMhhow%Vj_Jw{-
hHE-1}xpBYi)*y-ww@<R_rSRk2mnx52EtGSt4!A&-ciMc5ekLtCuDR4B6cB?0QfpltgS;YHEtL4;;jAjnoJe8G-
DyZwDX=Rhh?KYUUH+x$XJ2(g}WJ`)3mp#9CotjD<c7Xl+_dhJy8<Lw^3cGx0qKv8QO8a;X4?Z4`*wjNiq2Q2#Ps0(`Zu%AXj<*B5
{^{|>`;VVdSL>P-(plk%>a*s`Q(Yg%BIGA_k^U;}**kwL+PwRLbhZw7sPEQI5LRi$;tzvQ$JCV&d@GC-
W4vJjCX!Uu5dZD`<n!)ofv`abLXlb8ByAJEUCVevYn3lhgsy}rGFpJoeX`ZczeE~jt7cSigU&nZZ4WC>5};e59(~1|7h82ZRv2BN
)lyj8e^@I*KL>HKk){(@Q!4gWC~1QlWo#24LUi5-J!Oxbb-LBW+SIgWBaS&S6^3=TAscEx@p~Xbo{_(FQ)%MrF9@xuHWVjbn&V9x
uM51)U6`CyhxcJRrW=|!-Kd9SJ2I-
AkI3XL6OVPq^JZ>h2H?$CtFcXC+mIJ~YcXrRVrTkRN+ZTddFhYky0yv2V;Q(k+lTp%V_^kYMHMbbrXQYkla2-
_C&ySpp_HQk08mQ<1QY-O00;m803iVK-e%HJ2LJ%k5dZ)v0000_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZCIbVqbG*VRB<=E^v8`SnF=%wi5pDryzKMM%q>6q{aR*EEhRRy1QsLn<h?+!s{BeMce91q?V$Z1U?4(5a$Wc
lXQj`UA%5_0wlJ`;WxK$hNDnQf8k3~ai&&VqNU77<f>kM#^1M+1n;IFZU`4?DKnuXA|$!Edrv;|7a}-Mc^bx)(!pS@WI+~-
b**c~7YmXVrBs?QA*5zHlcE|7+}c(bx&O{Gxz)P#kBVC$6!8$X;MIziZb!eAnb`Qf>92R!i_3S{mp{J0ed~;f<CRq0OI&QY(06&g
$wWk^;GO+@DTU_G8f;qkK}G`tKL+Sy$%Q%ofn~zuHH)oW9LGOMRWKb-0rDPV#g!MgPmQ+4!}Z1e<-
5h>{S8S7Mc1p*aER{4DFhsUHxe8u%-WC+7VoYvuCDJNKzv6ZE3QtBb~+;T!{y_@PZ>T9&*L)^Jn`kClg5zlLE-
)N!{f~qJ^(;*L@u+O2kK;%v#Ls{;#HmN#e&h<Z<G0}t>Wv12D9Jj{B>xTCPDn_`*1vDlamM`9zt;A_Wj-
6_5T4|iL5NS{(Ge9#oMn@=osZ+PbdgHUR@oNn0^1vyiU_i0=9mGwuXbjAmwYaSmm6F0OLI(l~y4+o#3ZUtm42=(Qqno`s1oz29(f
<;JGl2;Xqaf4dyy~UeqcNFg!<4A@>mUgm`0Pn+78u8VR785wh|PbpSKZmT}2c#aq6Asio$FMzXQltOo`s-
Y8j@!Fkxgqb@L;DP28fdK=K;kcOi}5Jx#mUYi5mn3!khuQ4bnfn3Jhh~!z3K|G-a7|-*p(lcF`IiHzr|7Sk88g-
^~USUKU{>AG|q%6-
3s<qmY1LbBeZEh(fYpMJ`XeAxS^?~Nj1*BUw`Uk^Mi50Fm7vL7xD1z(oHLw<;RzT;^5i!Y&tS2Fwz(rkf#UKOLyH0Q+jp%EaC1JA
(xq%*tGQIR*B4|iJA)W?&V^(tte^$^oGEwtp5k+E_rU4uYJE=9!#|(lc(x3+s_;N6AM5rrj;yyF3&e1~ijf_don;cXj;W^Nf(pFW
^E0lG*Lo!JmM|$d)inGsMk~w+LGxxYCWLiU6n`Q=`t!c7QkSqNRE4@BSef5$5kXtFZ)d|<o71u1wE3(Yx>NCMO6TRjBZga}O|E+u
y7;@aStC)H0;CPoISjsemlm?(3v!*#FYPS#L4RD3Foz{Cmn>xf?<LR$T4=puoUuv#i0Niwa*N4EF08d$bBVow_(YMe_K6!pS+B!N
TXH9zh*+u_a#7y&|vWT;JYg*2h9I0z4Xfuk`BIAU7duG!Q&$H3DXLINn6mB}&oL$yhOMyY^rF>1tdUNVF;kM?<2|%16PI9vA`fRK
<JuR84nuq(72|a-
7$s1$C{dm~mcjQ}UrXUW@8)ptM4lqn`_T+zm{+H}raP}14^^r1u8mTsC5bdJ{1@4uTomCH}l#@?lZ0Kejne+_qSb}DE#18FtyfHc
cTi&?m)*i4WwTz#PtGXzddYSx$)ESYTp%5tb>s=#1iB>;k6&~Z?VY&-
Yec0dWSv?+lb@n`7kF0tTD}u$mWg>+dHuc&Wu_D6M2AG>>E8V{}eH|e8QKrlN$PmA|hC4Ab`<)=M43hUV%WHnElvECYWEJ5>sb5@
Su4FAV=z<HZqsy$?s(90vE7)^z9+3i~VwNIue&z~MX9brv3axX=x^QmC0)BVanC(wMRh|8l<zB9+D@~T1l(Ncn_6Nt=#zA2}!kYv
AYg^xOI3ri_s=`VDd5j+W1M<g~d4p;5XIiDlHqJD-osl&nFc+|*N_O-
M44{@`5!rGEy}3&Ks2VkAokNM6^5e@qgQh;UtAU0$gFJCEHdrCpgB`hq_l1scc+*3?*%QljvmGP50_TQn!*~m~vrA;t*)K6SDI8Y
Wn%>F=1zKuTLewhw7kPkNqjO_a{sMt<gyp1wIHQ#TTWc8qabqdd7h-
R=u$w=7pSXndlh|y}j@>bH^AcbS#DyQ~#J2X4H*4PmgJHp6u5KpB(mH}29bU#zx9CYi(GAa*JQHTD>s&p4Tsm?E9gI!Q{d?XSoeZ
Myw9u>#+&(6*Ykv|uK-|;b;Njr=qs9RcthCKO?Do&L-<c!W#O`h$-@d;EzdCP=wgLnzc+!a%wdC$}_M|Np`rzKaAo*|vUVc-
r)Q*f1fhwxZI?Nz2>-
$kFCT&Niowx5Lt9aUb=~nzpohhEWi#W9Qn7ZT|t8mu>;q8krigNioUuoLbB`uXKxzZU&;_P~HZ1}Zn&SMuA8zfH0Z`^SHniDbIM|
~jMT@UelmO(q_8?I>dwa9_0+qzgnUCDJ*e!=-E^yC=c$Wev??cf$-
ILp0>4*(A>^NqUeq%aDOIC&#iP~W~cn?W50^Rzmq`Ma}T7&>36PaHtbT#V<PZ79^tqTO|K^8<s~#ELmEd(EoEentb}@ATtG{C9$7
@!&5|O9KQH000080000X0AKZ7^NRui0DA=h03!eZ08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrccXDZTWiD`eZB)T(<1i4t`zr>W
9B};sfh>eVOQD;FC3{*Hqgdluts;3Pxv44r_Z>-g;<WW4!K0ZsZ=T+`vE~R>)%3o%SXCg8ov|Lc*2Z%$jdoc!#-
5$gS=NMtvaDOIU)+@bxZd1X+x4&Y&jNVYsiCsydgTjvMJt=(TxBdyHR}Uvzg7J~>H>DgsPublw8u9;Rh*1{aUHMEWy)|-
HBw;#770&Ob<6dEUQbqftYUGNaX0811U5jYLSbI}x8=M65w!=m1R-
m`fSVuSyj^BMPse>*faXWSG)lk<_=(F|=YW;U%LDqHg#uOpV~a%us6z+ssgN-9OWqitQpaXPz@^-
GW?mRkv_17rn9Gp`t1WVmf&zh%bg(fRKO(?f?mVeIYpF;YwwO&*OzbE)_D-
bJj28{lkV%WFBqm;|p0d6{A5+OyIvS@G{jqcT*s=iBE*OrxTFTWOR}M*#Z2S28{$WF6%*>HTsL*1?B0W~bh(K3c*#(cTQcif-
ZIlW)gqs3m!H_7i4#IrWx8PfZgM39ju`OXoq3PO4UUtDFA9?<E6a9_?_5%b>VUJDlvg5Ck-tunntsx(WQ41LOk=*RfQ7veb#2n7z
GuCvKAe+EP7<53ZMnYSMWlCHWqctoI?a{i``vt%c9g+{2*$1Fei+Ivm)1mbe9i3k)(pj?8b@U34tV)y2@Xi@Cp+n-
9pg`)VBCkE^7?tBvBZ+Nk4_i`JNXPdI>84FeZH@EgC-
{%+*Yko9(J#Ed@VM)h0*$A1(bG+`&zNxomh&%E_Dy@bmw&yqamD_e7kc9Jcb3S7kbweM+qvG+!YOTpP2U~6O8-
Sh{@y)3J(9VT%d`JbO9KQH000080000X0Okhw{v`ka03!eZ03`qb08embZb4^dZgfm(VlPy0Z)|ffLv?d>Z*4DMUukY>bYEXCaCu
8B%Fk7Zk54NtDJ@Ekk5|adEyyn_QAo_o%P&bR$;{6y<^ljvO9KQH000080000X08Ly`05bsq02KlN03`qb08embZb4^dZgfm(VlP
y0Z)|ffLv?d>Z*4DMWq4t2aBO8RaCuEo&2ED*48HRemQNrt9sr45D(y6>)70BEL7Etvi6&WMrlM)@z698c4@vCr$953$VBHLS(E)
lr60n7?BYClvo4YQhWW+fF0^}6fUSr9Q6(VL??_=7w{lt@}wgr84)-woWEDP4wgpE^G(t7&CPtl-
U&Vw~fH_oz5gxN??)Wby>HB#P6zSVnD3BnJd2Bjqz@bCzMeVsuJPqDvAd7dcMK%8TeU<rst5$#XM<1;jiUA}0HxKe{@Pb`;$q9DC
?Y3c@FS4X}OIB&nSA_d71CL`l~1F340IpL!dlMl`JQb>V3JHi^!o<B(PMqQ9-
=g70B5b?WWRi%+*^<N%0(q_P)yMFgXPoI<aq$2Ze)xPggp_ER`i1B6L@=1(=R@&yZ{<m+|yUdF07f?$B1QY-
O00;m803iT>MEK0J0001q0RR9V0000_aAj^mXJu}5Ole{-RBvx=b1z?CX>MtBUtcb8d3BD#4#FS|hVMKD*+~=Q8+b6jfCq2JG-Sd
?gm!_F=-UgMOb*Ja{r=K^CXkl^CUFWHKw3XhV5ty^6<fk6gef!oo`SCNM#%h*gGN5PG+5lt;6miS)rpYxlNZn{=YZGTk-
E=qT>6j@j78-j=s4x88b+c=lg3wM?P1C;6Sra60<j;pSD9>u04TRW9^`c%=o-&%`O_7@w*I(QwAxni^{wQeahv~eu5oLf*-
g9wP)h>@6aWAK2mk;8ApiuGNKeWJ004p!000~S002*LWo|)dWo~p#X<{!_Z*OdKFJowBV{3CRaCxOzTW{Mo6n@vQVA&TLQw0=z^W
b7emTp<oq=?gDLl)SyMA>X)QV=OSUY7s9a}KGCb7`|J53zl8c&^{MP@MDGUOREivbD@^EGtaS+*-
0im6ADQN}I4sWj8Ws%RMWFUNvGR(<oXjWUky|!GzA)VzH~0lkm%l8wn(4DyNJVB|O4I$XBnLjnt0CxhzCex-
l{9sHn}R*C}tE)E3T;Qg#VMEq5$4+TlrMy_sl?1WP4TM6_Zn^MqLw319$qVES4(wydQ9pE}vVTFWmob07fC?jBet_Leo;nFbW(X*
A7&qjMKsM+cQ&F%e9tNkXYCQPB<!z8?K@eDvY?VzyYM5$8Pe&dujV<C<E|=S*!XQ#&}TjT0Cm8$~V6y7ucAYeHOd;Y3ynYo%?^cB
BxweMJ`dhex6;#j=!9^qNgOQ)>z8wPj~UOSW4}O|CnLHO8b+S|&`E7Ba`|8pX)E1|V#twcvhq6vRwA@mE*Y)ev!4Unh*i2m70Z^J
`Rm+Qw}w%0^nB47*b<Ta#iki<zQ`W*<&If!I5awr~(tl|pI!qEQ-
r)?&x+qiA}1GMydIh_~AFF>vnP+7PS%_WdDozbTQh7w~x>%|5?>fAYIOA2Imj>7kU4sGgu=I*?4CEs-R*8am<=G-
o`KK9dNXiJ$`5+$)LE^D(1vYO#^@b;RDhV|`S|UJ~b@L=8z&fK#lo>FhGWcxot+O+^5Q>dFL!8G<g;RT>h{OyjJ|F}+2jGe^~h@I
<k$-
h27}hm;T_fMQyqF0wA6B0=LO_;1v42emPt^43G(<*m#h0Xfv{T<Nuhx|v+oO*kfRGg&$2o6a$zOjxA$HUK_rG@{@o0F&Lp!xX=1b
Dx09(o+CER=Ru6RKa=<k7C~F8*O%)A(3~2N!*0R$WGV?<(!XF2(+r=-
mMU{g5QxT_hYYdV^^T=I~EuGPyLSFp*XLf1bfZ=z|HtKEC6ydVHYxMYV2(Ed(`^P*lVVnvV<n%By?M7x-
6Hng3d?1<)K+%EqdVf1R8>*g%yJI<)AvqJ|0a=BXUau4qTyUzs}Cjev+BV<<qI_BKNh-
!51J5gZi8+SVsTRmCz1R!qAHoB9rlttfuCO$uNwt5AJP+qINe1I0GFfN@<{TVGqOU_gL*~stIG|92#XiQ;{8vZ8Dqz4BFrt>X9uQ
Rp!{a%@RkFrTI0G(^!YyU92pNUtP!|VXwA0HUT&w1&wKES$7JD_Z$Zix}6Rz@#*Z%#J>tB$RIRy=8x&e)32tMV>>iT$1My~Tb0Vi
qi6AmZSVgj5havr`ET<0L}&9to`ZM$`11VY=?f74l_G3c0KkmOoS&0nfL{0GCrp@eI|jnA2$P12IFQ1ep<)Q6Fi|M9{XnUuHRV>$
achb3-
#9?)1%u^Cz`Ru%>}%c5gE;NCodla@zdiu`)`(r$7Me0=b)&m^awGTPCI$#aJ?OCz{++BtuZ7Nu%z#&11D?+#@FCoRx971<QK(x`#
8d3a=wMoVC;}y6Z%0>e-d?xrPy{l9D&%Z?btlc++%5^}O1ju9NV<;hS;87Z96(8sd;kJ+sPn7Ef>#&-
@?*Ea#jwErB{hvlDF4zp8%8BP_OQ8-
7MEpG;<MW44=ifCR+l$gwsxXhm6Mhe`kG(7YN0*!seGOm=fdhub22xuPhbkVo>9TXzxBKCm@VO&07u^obTXVZfC_(B<=s&x0aLOL
c-_KkQ0$*WYJwt$#wBP^58_9$K@^jFiv=()7C+#M<o8$#$zlNl@g7pbtsvjCwa9zN`o8Y(4-e4%sI<JHhcLE-k{TdlU}(U-
H)_(M;|h*n$6)jWsh;m8a?zwo2gPM=;9fNkSELE$LU}(ay?Ajs)D0X#_mDCAhPK38IFWw88DL^^V8SRQTvS!LpVwXpL2*2k3lhX0
+q3VSl;wjabs>};TwlUXZv%r8u7lk)Y;Q8Tzu&>Ag+YjSSwKKg0JpO?zYu1!B=y0@(4hOCHbi+JezKxp?Bau|3QMCui$S^%1y{ft
frfSWO)Sr|^UL4@ID9uS;=b=oqbF?aEeYOS@tvqO*vN6dywDt2H<qx399Yy=hELu%jFM$%7FF<Lt3v-
Ft9nMj!s+zv=lQ4U#q?u858)Oo@sfmd0z3(WE|)fgxq%lJc-XtfyBnq{dLP<%7k2PQqkU0e#g=-
NpSG;`hR3w*!3+tvnNdQ!ZbA!DLW@Dl&co}B@XmrAzOxue>t0`^?6VD5Y=EA<QB{BSP5prp&hCEzP)h>@6aWAK2mk;8Apl-
L<xJ=h005Xf000^Q002*LWo|)dWo~p#X<{!_Z*OdKFJo_VWiD`ey&KzZ<Hq$}Uoqh#2-
(WqB<(|?RzaN2CRucE*mZ&wjzQ7X$YM;9Du=W!xCZ(){jh#X&zUoKlD4x=;s;wI&zw2;+l)7DvtwDd>ASw=S;orUzG*v_*LBn7UD
?!PHdD`vW`EG1=}%Rj>jyuJrq-XU=HjBPFZ9>_<wf6>mHyiI<$AWkZTES%1r&PExA2u-
6irp}LhhdC=Y<A1zRt@oKd<<lJ<F?#KE2BKd)!PdtUG?wUFEINi=NS=AM%z!)_Io~RW1ZKAm-
7WZAxA#>be8s)i5Xjc>6qi_TBSme}D1%+c`U~4|8^M*mJ~7@b7uo!2*Nz)$xzn$(uJXvp3(Ly#4+J79YQRuVB*@$;!)``-
I9TbM|#9kh!&a1UlIGBrIkOeiSmrcEIxcu4z$JO??I1NM+7uPuSb42ki)!x15PB{9e!5dEYUf7h4oy(YGzHJJ#}l_FQyqn*)iRV9
j;S_zf?5M8vwhz2IFs%M^H4Xj&JJ$WILiXKd*_k0td{v*&ew;jND5Y|S@$Uv<lY6yju-%(8b}z*|74#2-
iMQIyPPvs@hN0#UH6tgo6&9v9usf}J!?rM90l*tV78SXh%fRY=YfcJu{PUr5LuV5wohA*-
q29pX>TlY~~Z2U?0hEeF@CS&lo|tx0`l4R-
9nj%?9#+(goV{2?RX<@LJaElO0m!Rcw_aELN2i|$l(t+dp$v$?}4JUu%DOw!`nF^Zo|g2;%X=&M|CMz1$b%l6t}>NUusslXg+_6A
fZ*QPVM>{x-
ZBCk>WKs(DNIP11~$6mgCCFHvTNM`Z*feG>#R_8m8N*6_2?ol*ziEy8{@S;Np!HvPRE51X!Bpc)jK7NYiwarzz=Bz3=yf_pUXWOQ
^l%x|!N9=9OkF4pIAf&e7axeB2d;omrs3_Z_2L;7Vot<-7%QK`j(HI)hO`$;Y-t%g6^eRVdUTZs-
xbh7^dZ@lZrGr(7J%l$7wvyKZ_S;FbkZYt_WEw)Rdw&oe-yyrZeaCjqy00LFA-
s@pGJ2C}Es|bPx(fz62Wx?6_{b4;@W#q~5m*qw+(r-)d9(nxJ^vY^Ggw&!TY^D%B^U7g_U?|XzufVr?-
p!RHK6%_vDXb4!&3esqP|q?4vL-
)Gxi<}kfiiM<Msnr8u1c{MGzefx(uAZ?6NF2OA+nde6v#VsIveA8BM_5Be97UTXJ3sN!pVqVDFP8K}kvBS1TmQ6v!Sc1%n(Oywsv
dCCE}jx+@*NA3)$jF5Pu5I>(9c$L0VoomDO_C5#6UX{e=!cTp(WKY$|Jn)s?d85mxP2Ub`kS9=<1`|IFM>^<-
`^U>0NNvq~sCch9If*-PB0U=?EqAVW++VXvs7aWo&`f-
%t+N$n%<7>^j(@)O;a$R1OT>zOZ1`FG~gaG$LUiJKW+cs^yi6AHERY`e7dEu=={!x1uC83lI*^Y^&;AQ1Le%zK8|J@?AZ>(`jsDQ
?|Ed`{#F0VmMfss;z{eb-)JKyzCT%BW<L|j7(f-Pl;qY#{+dFUwo>(Ed$LdQh0<-2@>nh_V2+0T3Vw<Y`ZmlLH|Yl`-
bD7*5CM=Gk@x=!VPsggMxR(DXC4uY`^lkm;b1qt#wA%gmZlRf6L<wzry4PDN&2SbNf=6P$dLL{=RR7o7Ko9>0KYxtVv;vwBcRGK+
Xg6@b`K#4NVGJKe2cWm8oqHRzr#ffETAWpyD2@<AFl;d(8%HL+CK{~W))KkNEP_4<T5Gp641Z?U+8Zi}DYGdj%Fjf+_MRP=GWf@V
{JqI~JLFKKtph(z)sQ?HC;I4;Gmm_~YN=<-+KzE2S%9w_`9L*>w8f{^S-
k>a@+sXhVo0W36<LeT3sSc^jdsx}n?BOZM7LgAYH1^S`zMKtZgX1q5IFos^<3d1f3ka)Hbf;l^VYMDQnX6sN#{J4Yt{~Zo(Q<kLR
kzqfjCu;SZ@D?Jl_qM%VxC^4P#X6TkeX`EK=jc39vse~GzOLh?F@lt-
*>{a5E>x~Wp%HL2xde{e$_suDA}slzq8=6Uk6K;6avwr#H`lY9z?kv81*%FWMKHcfTDVYdqw^T`(6_ghLPzgp~g4FllR3&jkB?^@
s0>;WG)A`R;yF$iOyClc3w3FwSbawJ<<?v3*}m!ZeDl!f$<WSw3^}7>NX<0*x^K%{D2+M73Q(%?hdwsEkIZX)oO+FfPB671(FetI
8D<87CB*JwL;cbtCSsgGG^G`qJcJ3Aru&*V4>=GgvXYi)JUK?xJgm<YpKYsB@77QmE0J0Yh-YbrBg7PJz-zv#pQM0uB8`2n|fYWW
p`ju$mK!~B%tnf<_NInOEXf7Mb&g-
dD8aK$kI%~u>;a5&I_?4Qgg%frTi{mZM$y2KvU4AH9q85(u0Dh#WwG<a*bi4^RkTxRF%P6#-
2!toI~cMw=`8l0h7{Lj9C@Gmvx164FIJ~e#zUKS0Oet8d2|6X*E+?0F2=ZEIh8bvruj9ER=&66$BhvpN;US<~5H4mNqle?aM)EtV
VI!1}KDhx|CI~L$POhgm1*^H7Q-
cr}@*gr`xTaR@|onQBnMmzey(<=)_U}KqNFHYKKNcc9>zh;0teZI%Yl2D0SftR>y$Vkb*>U|9HUA;!IHG$4N~LhNC2noy?gT`ohA
Q4$5s&zJo#F*mwpbIz})RvnDbb&8)JK%0nBu_i$4?1VI>_J03bYEct^|&S3E{Ig1&YgFr+(UaxToiL*H6QIOhJD~ECjsbP}PHr>=
%tT};wQv)>AbUNiM*fpdI*$;JYxB!qY$C0s&BPY*)Jjq_Y`TF~p&)?f{d*Xr1N>tZJtCjq_TFo)H<b;|-+-
^3M#U=IQksIi5OO7)X*)K@9#38k^o;d1DX!mdL68E7ajyXF$vrP&#KTxd2B{=lyXW*GjO)`oMpW+}`ZJCU9Lm^!$cs+0u$CAUjLN
^E7ND|-lMw92`YhRh4A?!?qnNb5%4Z#A!yUb|c<dt~Py3h`x@<0+y-
9e3mnl6APeIh0ckJXAOg{4?}$Z5ciXol4_L@YE50dP=wEQl?D#fT@Qb=YE|<)lYwB#}kTqwH%4xMhLO4H8I4KIH}UMgY^-
71qP6mEwD~vU&#thI~D4Vrp;*Tg3P=(X$wD{s{R}_o~rPb%b_ezqjUlU^C%}AQB@ZZ$e~;CjvOFxD-h=Ai|m8kf7%*cJogXnyn-
O50>tufKWL!XqDllOp4y8WP}R6zrVdgyp*{@!6w#Pq}zc}+yEE+2GSs4P;Q%<?`jpfCN#7ysNWwdP-
qy-({@TQ7*=}wVJH~tPeE!w8oaxI?^DSc=Kq*j((H#Qg3vOJ(L@^$A0DD%l&PA0oyn>y9<M+BG$TX6prA5GW-sXE^{c+DKuS-afo
VYO*M~G%b*nRN4B;gP`L{2>|MtaeY9LlCJSfJ`vfvY@^8$)sf1(coHH8<vBO+rx|4AMy{gx2gsY2r%&osC!M$TlaFlQ%po~+N26*
qH6>?jaCa)X8d$_%uzH~?}iM{^H505-
n%tx(+xNJ|`TD9~6TPO}W}1^`!csG*_c%XjDNT&A3b{GEE|7D?bCn+7S<wP$F__?~9q;FE19Fp1+Bd}Nxd$4N8q4Ix&Jz&6pXrCQ
D6(p$61UF5CxPKJGifXm#fNa>SKe9n%(Kkyqogk;Ze%vq$sXTvSPa8hXDYA~KS(#<Yy`!S@a%Mx4#s^^bIG<W%%BetOnj>|=%T{5
sv$U|+c(|bg=4yehKKuH4-bN~$yYAlH4w9njaIY)GNKgW2fp>7xvh6JhoCnfE%9neSEX*!Fp?tX_|rNiAz-
)N|e)+T!^@;{a*?^a(xud|g$`~c%)mFTlGBpaE*@kZ=GB_n2FqAz__@kLD*6o_|SqwRwkQYMe_;|Jo}T(@xkd?~2dAf7%`@t5{E3
Xaib;KQ2<s<G8f=s;}mL7)mWIfn0nTie)22Lk3Yiaw=K;u{Rk6hJa?0*w)hv*F=`r_W$v;5`b@R0$%r6jnhYl~nrZ6A!oiLDGW5B
NUyRft}cl!G9;l&heBOrUz-J{u~wxj|z%<1In$_o;c(k&5~{M5(lf&9aY%$ToLy3Q0b}z3yzG=*hD-v)3LQiFzzK5)N-
5AWe1B*3y?!N!#Y@=VGJF5U^4P(5HZIA-
2RZRIp5<4Nw#w^Ik42=y`Qk4r+WNN5|W&Qn&|V6LYGrVp@`AkCJ<g1>})2x;gEv}+PC@=>v-
~>S|QUnpv)P)1ss~NTykn5<Q<yvNUz1Anuqx~lyi2C!0+)03JeXZ?V4s#&4yiX5A4wNveU!iKTUy4b?y;kJu8o{Adcf8zW`Iksei
2xyKoYkq$3nqg(&mW@!f+Q@@IJ4^tC)*9l>qiEv6)d0*ALo_>U5igdSWh8!WP>8mYr^F~Yz9D6~%%3zck?vu8yGoiQaRP_2JV17=
q7TE0#2%zX5^=-}#;IXrQ`pDsq%o~5m7&DkGW^xuE~C-U+wT8Hd^NP|<ch}aHBEas?m{CsgNBhwo-Zn^(ZE1d87a&r#u)%`*&;Dc
jq>8akqDP0OQ`Ml_%=}=U_M&=_XTJzbt<sjo0gj>1z3HvM!H<Vc+FWN?kkvd|eh6n=npn^bzc$zpUA*OPrTT{3v`jn82%1pr&T;C
bANw#Frq{xx&NV0yy-cKBdA7NP+C;~FqHLt3XzFuT>8<G4*?>ekpr65OS=>Cj0TEnd#5bc<l?*-bY{&D?4_-
gC9)tYOH$u#z%81U!O4Pd~<gLRMl6Ae9Sv;dl@eeUPN-
04J}E9pGW7$>e^*?SyI<3zt*Z8(SlA5a<MpN@vkHS8P9iMuysSJ$pLcKD%3aEaS9tKw_eBPb!`KWU`vezzAv+K!q_$bB^NW)a7#A
HHv*zP_xfI%q1$%{0)s114&L|1KhL8!qLtS-
{T|_IU~|M(O;|0P*QvjnA*MR$u3zXq03U*B6=0Q=??nC_Sjx37tk#UeHpL+LXdZMjsxjjvOaMhwTZjAC;A9h7p|#L=Jx6-
t7wtzm$p)zkOr0j}?VQo3Jk)Dl6zFjGVRs5%?cCag>^W%YgFwDU%{PQdedoc(94c5RPu~UwKme_2)QAxBTXG@!98RcWHOi*{Rnc5
YvqDx@j-P9xq_2VdHfRww;;!#(1-
|3j5NUfJ6G+k)<Cy=%i%nyidixDm(c+xWT&R`5N!S|MXKGr9U@i9ZM+5ln>c~v5Y|;{bd2oo6>`Pgev&_Q_@-Fj{-
gQ4};4lI{l`HpyFIuVj{nydug{0^Jy+Jye)YXCwDBq4NTw;??ph9ma=GMi+9NK4iCF!5!J%iYy*z)S5O<zJBFY2ogaZdC8@#79qA
b|KZ5e;=!l(jh<E5;488%}EsFLIK0p-;zYzovG}TL#W-
uoGb(;C;S<_c*x<L$*V^t$BH(7atB#j*^*B{I~JvEsuWsFS)yFaBP<>quf$l|dZZpr^uno9Biq7u_%?U6<1u+23^=L2Pr+UjwY&u
=)*c}ykqh=d*1E!HA}p{9Q?@R3tZ+edkK1*bc!hwcduny9yU70cWO{6whRf%gBBwr$g2Y=<`+gHGy~PDT||AJo<aS1c7O$D)ii{a
(g2BAO2{D94`k1<U^dP)h>@6aWAK2mk;8AppWF4vaSq002=d001HY002*LWo|)dWo~p#X<{!_Z*OdKFKuOQZ*qBGb98TVWiD`er5
bBf+eq@ef5n`ta!4DYm?Z3_eCyrvf|Ga;aL$-
bQmjuk$Yan(mK<peI2`xeuX`TSj3fi8b)|weGyRx;cgv3BoL<qK&3&>iSiW0C*^13clBJisoaIZhWXmkykb-
A9y<~)@bCNTj$LyLWf#W!x&LYp2Bn%g8zRp<~l6bkwat<fcj8h(GY0>GZwRyZ)B=LoQ{IkeX{e4OKmHwVH{jK<##GJj7H0G2u9xs
`upr3t$|9{I;CeN(^6;RQ~J|JeX!8fZoz0~W2bkpe^50A%_&*6u`^gZc|qptJ67Xb(%h3lsLg}i^D7;(IS-
L60gC@k0O91Y(M4xRvxH%;om$AeGdbogl+9=sn+P67U9x7+Q6AIFo!a59AFoCQ&~T*V1<bLad&e|!vQ&mA9^&rU`M<HMoX>2&67L
Bce<aXqs8Gw3PrbqIVwN$Wf<Wfb5EEv8`2BQJ=HY?0+4cd=fqSk!k47G>$Ya5UntYnE?9o_%3y;ey83tcN57sU$A=IXuiPf|~tc5
vOySBoZo!Xu%d)GIu?LXCMwpSRHZw4i0gGKeIS(pbCl=XvIJY%%?2kQWSi>O4zwlTyP+_z#M&Yk!6YE+R%Tn0zXK3u>3NQb5}kT{
b{}i17o*v*)aPe9z6jWl?Xvonu=z?Kr5{?Tl4;Y9WcnVn{YuRjviJanPfNhgY1??YtCHf!({O8ct9@J1*k>h1;~9c9H)W34)kXR(
xgea%;pS$J`Rqy!W2;+uegi;P1NULG8{~YWIFiuXh=qH$;o(1hMz{K(^CS1f`CvEw>*rWcuqzq)8V_}gnXEcjt7&^<X^+jzI7(MN
m(AkN%RAO^5pF3$Uei12Y1;me{i2(J_xU@@Ed!O2k^IlpAB8ju5W;O<w5VCbzzN84u_xGg%wI%aJlh`UNi9XqKU0d^h?Gm_&BY}{
tMg4>ui<0@Fn}oZ5IIxkQe0nrdO`E7@39KQ5^q1noQ3IM_V|@$QUj_0%xbAlXnEZ?YpQ>UntG1Os^6#oC)bQjT3s2pbeuticNMKu
~nHbg7J#wBKOc_nCDsE+lt{WO$ug4o5%<h)?poF;uOL+cWa*0BQ23eoY6`Z0ZuOAEzL)`Zm)``YOyd*Sd8>U0P{N{%HdaeJHwLuW
^_ejQiAaU4sqjPB^Gu0N*d8RFR~mkJ)~=AbaFbJOv!jcM(<9>6SVm0xYe9}QmNK*A5!Vr`F(J7HasQnFFvXMc}``ywwaaq>+u2@m
npFsE9@1_%fWoTTotZl4DuXSF|>%{xG$vPZHpJxx;jz{S;`Khdz7tH2+)1feL&OzVe9wlex~Fvq+U6c3zUV_D`z4#(V9XPf>k^x6
l~6fE|af7V+g}DoksYf^p9nHDP1pwB4`fvmRqw^)4@VC)iP^01C2s&-
}*7B2+5odkA??RvPa%d#>Z8d{P=zdR*K=VPj(V^Nuy0DinH)~Z^yCFc)^14=nCp3*RwX_f}CKnX-fj?9VmC&gJhIs1!B<=L=>Q*B
=1`BLC7jjdCzoMqsoM;EnHwh=v9Oy9u+|5aU`OMkM-?r2G=~F$p{JNR)?u}#SOr1k~oF>I<-
jVjLt)}2A8E#hAQnlYrfch<ERP@feMqOh8|1Nakd1a!tIib&I=b|ZSks5?*5J$N<?p;OgAg})obDeIrBJOGh0UsP!mLIPSc3FNY*
DPnihB|ih!=rUd2&Rl&wI&kv1MO+O`tx*WtU-2^k$94-
ZF>8J+6N7%v`k^S@@yrXlyXc~YJw$pwwR)NEZjV7Fpd*sjPiUCVNWYQb`pH8zX1eici=K82uzO9n+I?m}Awm4;E#TTIZKP}FgKVn
D%y<6)>bOjr<;C(#KoXaP>hMl0wRlI#ZiF2OBqAhRWA&_ezEtZq;uYd1|=3*>p<t_|v+s8$!$KkeDf6ybT#ZW(7=j>3h`dvCVv)?
}|_DAT3a4q_R9^N9D5<v*0Kq#3(lz`m?Ut2EUx=eC@sa(p8x)mVWZdKq)Wu$573&6x${Q2fDqt_@R*ljJm3Y5ZvkfEJrHBA5nNIm
0GXrGc=_n{LE!dl<ca(o7AQcq9d=%tvyN!LJyBewbV)*#%7qrUwF2+YmYQfL$8NLPX%(DS&i*O*tdc73G0$@>H^E$=~&SECqJWu(
Tn-
Z6LnOn3=@YvV73UC4fqvXmjeUT4^Ox01L7~>=Uq8%E5RA9taoZ9>fkrpn6%jQu}$eW1U8~FG(~QS+b(Qp;r@^+OcqL<5!*C%CXJ0
{s!`CBG`5XI8@^H$lv-^Ukzw*R{>gktpeAU(kJwW#$4$LV@0^sb&#T{js}Rf--
dQeoukVj`3%lq8oWLI!6})N3D^>3a?WJTQX3GsFn8)bQQ%aC8Ek0;+T?I{Sz0TuqPg1|uV`xFmjDmyuSv~L6irJq@ouxGc8(sir-
yhE(TY@+mFq-eP747Er@dJGVZ2a7U!ftHF0TMp&c3c$!5ypeM@vxTv|<Z-%|h$}YqhO!^u6_-*O=Ie<`!$<S+igGo-
*tv=2vEeZiy9n6n(PF*d`I9Z8cg}m27MlY+Y&B`JM*lV0?Bmb${?=X{RS?va&0^xKDlo6<7VVP1daM&bzakTg$5ofx3dh?`~IwDn
*&(LcO$g0Bi|g6=6o951^izX&<fc75l2XQ`yNV>ZMwciLF5TNtbqJ>4)GmZLy5z(N(DD7Td-
)Vj3=<v6yvQhd1QEGT8LRA9*B+q5kNh24H!wD;Ix|e?SSEuAJ-WnUt??@O2&IKq5)XZ84G-yWp_ll7j9LSfN*Qp|)nQS8)R;m-
N=%^AU%Owjq|mzW2Ia&nszzzq7e6zVG0#F@86tDYPMraS@jBq^hIu|B@F2E>lEyUy$7t-
|22YJmzO)JUJXr$giJqj&wLYJs?M;<Ixlyuz}PVa4G4v`6a#tX>F>6dT>_bfzjN_hNfq`TXu6U*Js|n5I3xdz6EYR>r~z*UeEyhs
C5_723Y$+ZY^Bv6^?lDJS%abTPXyXA@R}He6N*xgFNapr|B0kLSb<+W;G1pXfyXFErZUMkr#g0E!4(EAz!UHI9*hIV?zUr9p_Hq4
4{}!C`5(mDtBMK20K<?K;tjHduK-)D;^cjFZi&v_4xDx?<lgyQ!EZY+Uly&Tp)&Px{og>;7&XEZ{tz<a=>^`5C~IkAl-sQ+PFdNc
rZP950*YSIV>?+F0chr=@}Qxm-}vo5MoBq^+`AQvEHHSk6UT9O0O-
==2nlvPibXnRjp(&j0u+!@&KQ~pg3o@az26IeC<FiT`%z!0du8No8<0mCi%qo3$5JVSHAMZnDyj%wWTg-
m1LPJL~@YT)&jD#^j2RMX0@DQOc3z{MG!1(f2(Ybgp6QSbMP|6Vf5b;@ajXIuweY*Bvc`?l?Q>Rmdn}$9r>xR2|aPlc$4LGyn_{F
7tS5tV+X6po!LFP+aWtLepL)YNb(w()D7W(S0Jv>MQJ3q*GsnyWF=Tjc(cJ5>u=vS*3?d`sRq_E;#!a<K^zvdRC3~xpUCSb+*YwE
q%_^M$4x|xggo+dpS*58f*MpmCkakbi%=3C3;WJpQF%$0eZjC72yb--zHac3H|=9CxDuW=uh|Sy?bnpjeGc`P-S-KO&{3uKp38%c
$zqijn*wo-8c-
b3NPnsnP<YJ%2Dfpwjkkjv<zua*c>0w6JF5o^mF?m9BNR@TD>QMa*JUVZ27<Q49OaD4nRFSMu>Pt2!Ud5x#e_2i2_Eooak|LbJNP
Ck4W%m&3EgiGhx!AJdpM_?Le<}0Oq?zT)m@Fx3wXw95~`o#fX%)jZ+?6YRe4)Ns+y=Ky9TXSKkfr5+w&nIU!{<gF(w3ikZJHISoj
MicejLmAt0Nf_##W!67bbNK%yPiLh0XiB&|guNQ)Kl-ab%p_s}hLx)dXxGLefc?o0fTMZB7s7g3h8(z&403%c6H;Au}hRqQ@D?)<
#sq?wt}j&y0>+|>yR>6Y=l#p?_GN~!75f^YxHm-
Z{?@FmTfyH=j0Nf%kpaj@P`=<;Gt#e0(;ad+|Wd3WZEh4VfA<s}l#*)_`xre1qDT556d)y#U?qsX22ME^6JedlOFdS?h)Stq=3%R
acRdBuPZej)o@tI4*<hI$Bt;!_A^M~cwpEKm#!#ggiY!78xQSvYS2eopQLntNS%L2YyeHD!89?o7P*Jx5&`WFk#Rl_6HIS`TgFWc
mKZC(bX9Vc3lbXM#T(-
>~am;G^q2`@H*Xx%+HRp1toqJ2vW#M`Fi{7L`3)rJBij+v_*<wH3`#{I=CE9CCiQ<Lf%8Z60IRMl(meFsMiibvbRn2vV;W>tZ!uD
atWK<K<b2LMUH5>%!TE5>t!w{!U-%z6Z;I_1+$TI)9|9Hx*dC&i?^WO9KQH000080000X0Q--
M)E)%@0JRMO03QGV08embZb4^dZgfm(VlPy0Z)|ffcW-iQb8ul}WiD`etyfKN<2Dez>sJu$AyT0zhh7Q;E>L8%+o0WakuC}p*+8J
Bk<AT73M7@p$mYLyhLjXJvC}M2A8d)7&-Z4AH0S)Ujj&L&4X6&RV~w%QZ-
6yY0rSQvw_u&{8<(?cBlH><t*CCKUgxZqP2&pAd6G2Nw5%+f-uD*DlF7C+)-$2C@xn`^U6KrIq^0C)eEsT-9-
rMt!F{wvK2d5k^a)?%hTnGRd|dzh&!@BU^tZFq-_I{Tpo?aAWsxxa1ihj%7A7@J?9^xv_dZFI8X9K78FdRK`Az9-
!JM}lJN||FzEf~T5#+RX9gSkzmw?&o0GC*ydha2`jcM0RdWWgHPKhnkq6L;(Pzc2>!OE&TlxUdLPS%hG49Tb$b`72_L%u0G3!!8M
KFKc4vI6cqG~PR~X;us|r&-js+ZY*r>=0V8mk+<i7(wYxN*)RfgRBZycE-
v3!4lk8(0TT^P(7SkYwUm7o#`jZ59~6=73&6b3<x>GfPiqFs31Tj+|v%FL<<fJQ5Ec+HL?zp4h<^V5}cK3ThddY*MST(xS+*QuoZ
EtQPgO)rAoa8g+8q5*Bj)nmbysF_ve3Lh5Y&P<F6O*5b98L#aAPBdd0h~-
x&Q9&lx{H58oAibN*#sujqQ~4%ca7u$4m9=V2dl!a_q=q+2K>>J;^h5Koruavu3UK=VX#D5&Lk(0YK<T{|=R0Z81tFdC?@rkvPv$
&M_D`Y7N&=t@@-18EiwKj}{~in=5iQqYyb#MjHC-
Z#fTA7OCnh5b7#Jsd4&O;L0>r?fBHn_5y^(2HAswmsxnu+sU`+=SO`t`zJ<zx0KoZ}DD(0(AdMe#2_7mDD$gS7)X6Y2df++s>s|)
VxtD%LC5&2+DPqC0J3{)GWenb;W1^m9#6Q1{)nk82$ZXKCJSmK*M~B^))<_KzL-|0&63A`-
WIPlN$zFExZ_ObjV?E9bXfOj>f!jm6Xf(LOC2^0a!?RfR#rQ9M1k8PY%=juBT!UcS3r~s+h9HT8Ap#Y05md>XIUghLE9XYc`35bi
giq?PVKFI&JvrXq7!ou|Kj#AfPo%u}si8M#&zcwa09Mf+4tZ#6I$Q{XAoC-oh@8icx%+i=l=0v%W(%8F-
cE8LdC&jGAY`Rw#fGP>sKpQ!KL&I9q7SRze#sE1?D|cg`j%bkh-
9xIYb1oZM7KsH3J63YmCDpB5`b_r(zrseWG7sEgy2^5JBP9vEQ#&{~*sJY@0g*n7bU!tmn2&fYwD#u}X>*w^PVtk6Jv4!*<G&L++
wT0c#_^mNG}M~gQi{2H{u{T#&TD0@avc%}XC9IHX)@KBw)e~w6;rc;myA^Bf%h)(A~9EM<;;^S2iuZndUue*C9ChmvcG^(CYT-
<}ZeVm5NVhimG#@n@Zo*66Gk~%KbA1>oD4$e<CY#JuQy=LmZ7?Z>5CTM7gLE*q-)S_2D<-<Ov{qQ(V&d@N}%fsdqe#62Q30z-
sjGbSjY5a}XKx}{m!YK8?F?qfq2oP@4U6AJEIM51F*JW$!9x0*b#`x$a75+2egJ?Y1C106(%SYf_aRVg@q;G~8e`AQqV8CVgcY&P
BMnWCUO-ZC^4Pi$<aJY0z`k<C(`6PkX5A4u&kH}c^lNxSMbgxvHVPsOec;bec(Qt9{Kp8ypCv9(nZo^kE_sA8Z(JuM0xO1lPFPg{
eX$UDx{smA=0|XQR000O8001EXI4OL@i3|V$4KDxy7XSbNPjF>!L1$%dbWCYtFJW?HXlZt3E^v9(TI+Y4$QA$YzhYMT063VH^V(L
ex>aO3tJaoNTizx|>!X8UWU)q|G7ww4&Hvte=OG3L*;108o|2Pe0W<eC_wl<kv|6pJf1E`*B|(~eq8an^C`|~<)6Bo6#7{zek<%n
U^20ErjM0$HqnI+U)oL9aM9Wp0<-}*}B#2UVyYSf}j%MoiSC%H~cbwkdM#-
(ZW&etS`OAZOmM(!)9Mb>=V4gn<h#WJ_Y374KY7mI?kOO)3K8RBWBwh7t=_eq&93G`=*xPkZ+3-
R<UitY#Bk>+?#fyBs0$S>MFIgWP90ak?82KqetE_uju!ug<&H;fdq;oQzMoE-Ur#7SU+$HIKLbDEulH4WBG%RA;0dr;!Ir<A3rHP
z~7moL)C<*Cu3A{zRq_#u8CzhA4C~A@97TzudZ!er#wdpK?kucxpd=*RQfDij?%_19-
;dug<<|1>+l#M5HLA<^g0c&y7B(b;hGZ4;O-i1+S15?^<r$4mYE)g$ScbpZ}CG-
I#pQd;G*4Yrck3ea;Znk2n3njQX4tN#`XD<9NrQll3Jo-
R`0+uw$qE&8NmQ@*m*Za%fyYn8Irx}fIlj$8@v+l*{PsX_Z<)Aknka6$r*?<gB$>?HC1|No3<13OES;B~IOu;J($#66tyc=8sr{Q
_;@+0~C;3Mf>k1vKJpm{zRjorqXe62Q<k=^L}>`W~l84o^;wWq<t&uh;bsjk3(SM`w)!t5TH?Jz&csGrkts<@pDPJ7p9W75CAyaZ
LI<Kg+>YTP@2?`$>UaC9>G&}72tY(3?AT#Up6>90a#7hkzixSep*+Tf%q%R%NX3sf<4#kwv5XOO=>`EgOVc_TS(k*m@JEoVQ`{XF
-B#S#N$i|lBmspesqgVO=5LVq9)YJ;`Vm?wj?0Wj(JuKK-
`L9^hAzf@|6(Jf`UykXIAR593ZO<^@9B@jVV#uiWaCWb22Nl6RTXhEDil?UsH#v$Z`gEG6_(p)BESeY{WLNf1EGmywMD(}c-
Q%y8kdJoyPOgFZ51s3m*rQ4idUYzTW_|KnUm4xGUe<Z!piS#;o1M+l#w3=6GbJ>SlYUesQjyI=yuz>PmSGCV5Hyu`3FHZfC*&y(w
edCa5&Sj@DqrC12`|v`|t+b1gBz6DZk2W>l%hPGTfK(C6L=A+5klG5Y3Pl|3Nz9s3GL`YyLB<U=QaAi?bTzmflM4)n_h-
F6deitqxBkz)vug+t`$w1mbDAw}+Se5Z42$K8*<2o|TnQ^OI`vr)Mcq>$%;-
3}ip>8+YX*Emmt9>>);};IRz5Bsr|Z<0aDNdVUrD6bzz|t2qg%iSiW`5+I*?6*e8RZ`yPF1n&&YT|!HsSK1!QXyro{}PBPyN4^A*
jG{2)k+B$o^jdoKO#j%ME8X475e?cm*TM26?*gOeeoom$F((9j0AWI!K(NiZv9#)})XT91Xc=5=~JcZ?|_>?)4|!)OZw=u)nM2Z6
O@O+>bPQGFzsBS~`{;(^{-&d}nv732?7tAQ|Hh%2L{pe9!ZM~xVpyz1PTyrubI1{ZFk>}lN?Lsx#3F&H?pi-
{$h66*#4j&|p8Lly84P4ru|vL(Gqr}F~Fs=H&nbxa;9l#<45FR+y>!4!8C0S%w<5p)aqX<}33vMw%9pw7Sjh`91(aMdSg!}H;oK)
FC`3OmL$vAG=_RTBI-wjI#!=-AZe85tn_#(u^ZT?=Hjkco)G0AvUZG8%yG0I3791gf`3-
WNGqLN*LlieeRJ6hSos=41sRK1b5S6G1tJ*_;&erAh#J>zU?;jx+XGVDh%{4i^%cxk~m>EonxvQKg}@giAILKxk)+$AXjNaPnPuL
$7%tUNcCFcg>JeO8mS_j*S7!h+#tm>Tt;>opQOzk(z2Q(;Nom&2G1h61(jNsSjB*pf=tDB68c%7?nO~>DdHoKk!1vQW`VnN<PpRt
~Yg+7gL2TT@#*HLcpol+DGcGe%ZFr_Bn}MqP+SLZ6rcBa>X*iQq!bZQeJeFCXVx!Iq`o0=D5;(06M&6LPlvp#RhEmolKX_9-
R3RV7{Mmz#z-g%(nX2d6g9w95I?lfw-CbQA|Tihc>e~ohkUn@q7snahsy#3WB1iNzjjCy?KQqqgw@B2UrxVef;9(tJiOS_`@IlSp
W<yzH$M+lQV0O+mL^lfVz+t%l1Id)C#-
As>T)tZl7pv1#YK^xf3V>o10R5f3<=nDb+`3khn^?zq}DaAaA&{)WMM97JSpJLt@B>le}2Pbb_{Y1&JuhZ<_GamqA8Rx*^7R+zR=
sUdBz;Z9>;t7T7-pJe>e)p&$g5WTjOhHew&FlHNz55$`N5vVbbTlr1bclCZA99N-MJC!nd|${kz!oH;gIH^-
A8@|8PY`X%FA(&ZBx)0Mh}(q2Yau@6;1%ri+t1*a?M$gg<RG?SCtubvnS@o!tFJOPkA-GGELT&!jVw!*({4yEsRm`xhty}qmT#O;
de3hRv*eZZaBDWgymK>S*q@))W{;{MU3HwV0vXjRQ1szW7w3`?}Wy0SF%61C`QVVt*QoIBOwTMLYUt-
A^Tm8e%kv`;IuT?Y<vn|3{ZZ*gf_9U&DOMC^CN6Rm1;ldC-uVSm0W^1G?G><?i61iFP5E0)lW;%%!{-
cC8BgNN;^xSv0lUMkKHws|S$j5P|kLks=IPFuFWHTN}8(EpF~21UkediSXvuW!D#)eVFsNS6xf^M#yjT(64ntA)9uv-
`M^Qq{@k(G7xT$yj@88d_KFm*khE<^7sM;{YWxr<sl31sQikUJbr+HR_v(fVsCb*cfZe`ACv0HXiOa)~30n?KGE{=X|P?X7{-
@Q9nCd0))3crdHns0W~>(Bk0kZ9@X(|d`YCWn|f5}8?62<HM5Fn%jMx?94(`q|K?dm1D^b~gs$1m7ZgaDe;XPp=p6scTO}5bg<jy
#q*7oSwoFW$3;RgZRCZA6TdOtuPNR@plKflP?XY5Nc#2U4*?<RElLF;pz^LQ)&MUIh4m=9WXWCL$M~R0yQT<{ZbaFv?ihOZ+_~s=
!BF8&)u;Rk)ho%2ub7fp|3~XMvE1TjRhEIXtRBb1fakg_u#b?wlq>LkbrTu-
@Y<Uc|ODFyoZp$52=qQH@9lKlo_PC*a+NELIv3P<na3g>xR3V1Cq_a(`B@AlnQ+QDsjw5#o+<9ll&8UNaVN7|nr(1%zdrkV|SSau
Ap4f0=V?3ZhjtC9e_HqBQMN`3(ui0&2Dn_Mm>PcZY@2=;HZ{y}qB!ULeVM<%i5mh(ZkkA6UTspp`veTweWh182ahG|5pZPTQZlLx
T*CSlnUEH*PaXlK_htA$nzFT}g5|4;e>t0p2Mb&>yqwG`?IMM2QYxWOf>Sz4O%ES<d?&iF%-
kntI+*kA}h}6}Y;MQ#P=$@7do%sT*(<6cLEeRUo*0Rc5fgvpe<Ky+&M3pr;3I^3ylcZgpfu+^d<rz7lF@@d<PhI$TF!*KNie?N1C
J`h?xw*slHi4r!CdW*K2G27HQJ+6D4^e9JRSzV~#eD1>z_#RPB>T5|0GB!ZePZjc7ACdTtQoZi?YEpM@{yH+_}L+4%{%-
j!>jRd1V7|=D@JAd+r?0Rnxwu_!U_ci`suSfYsch4^s`^Ha&23Wy%Ln<u_647^wTB4HHdp~K>V~)oHx1XiV5x+#zn}#{#3nnlrWl
sLBb-
#7PtH;vvfVVfhp|Wl!`Zxj7`;DQ$*b$kDut{g~eQ!8rQ+dX%erdL4%_lZv!oYG`I1F&Ex0zTa8e^%v$LcNgO42>gen7{bam$+5A=
4qnp4PU8bKXDUt#|^=;e=mb}zwJq;WiIPfzlUU+B-?MadAr#bjMDOTEH)B*p%CC9XYK*kn(!yS$_pbp88c@c|b;6o`ED{-
C@B_Vw%+up{b79s5Ba9~4&e9tQ;CxM^gY8%qpjBO_Y!a(3z5iA*qo&-v4SIO(tYo%ZSL}$f(PBR$`e(u-
KcMz6#761DT>^_|#NgKyD0$?%LRo`NJY~jCn{YH%U7W6?ln(YY8E1-c$jotbjL0=abzfQKTY-VwJSr)iTHu2^`z6qI*<`%G!kf@5
}j&!;>%j1aUxc%Z4IVAX}7DPfIuULh649sWNQYMqu&|lUJAc<5|mcn9@vmN*|<u>>aP)h>@6aWAK2mk;8Apj5t_mE2x002uu000*
N002*LWo|)dWo~p#X<{#9Z*FvDcyumsdDT1ZlH0hE|Me6Ix2{ICC3$A=@*_ISi8JfXy5iW0Kd!DytKvW;G~${f6@v13cA{rU<xTP
^$s47+0gwO)YG$3QOGV}KNI;{}X!JLLD2gt(ykTioHsW(LXW#sKy5{Lek+E$qo2tHL_`hJh%-FuJKINIH*-
l8wuLWBl@*>O2>)B{@b#<vwyhHG-EA~-
{y=2W+u<=2PdcwGrfRUF?%=SF5C95{9Dg{pcNz{@zc~!E!9KHL)tGp5a&91HpeWE9mfU`N&rDPn3Z1QXNxTWzi(ze?-
FutiqIH@7A00^R@CB7D^$Ug}=W3NRHJvES1H|%3s-
2m=&bs+drBMNa{^Bw!}l2tXK*z&prw5+JA{cIFP(P*@RX<3qN4nUen5|;1w6(HkfSv9mGIU1QZ*>qoT%QUad&mUw}n(wtxIQP8S7
WvvB{5||s9cfh*A|=$OGZPzrD4Hx!n;y)JuTul}JHFq;ZYh|IH#{w1Q$&ZyG)>qh7e%H3n_C=YV4jz^de!el(?CZ%dOTwAxqS2b{
fqy7pS*wb=2i0c#pRo~-z1mcJ%9UdLfvnE|Kj!Y-
@JGY0MCDuy#4U%h3<I!^76anyZ66)Wj87$>UXSWo$)%|!uFY2zf%(MT(xSLZ>xI8o7p9Z1V~ufv^1usC8-
aEkQ)4bRTV7={uqr$ziOE=qW{^YC8l$tP7B|hWNeAtU&;mq9aywlv4!H{SZ_|U;VD8d5ICms^03=+91o)a9K^|LO-
M)PDA3S%KB7Lr)%F{;7)w!XVm5u|lL7y&R*F*me8t|;$Q<^2$8Xsm4^<-=swT{_KQuG;ThLgP^Bn^nkf19}-
pU4k<|W`dXnAT8<{Jh=&T#sfSxVc9pIV^4vgK;zx7<Z_RfuTLqSh!x6BdyXg0FM7iIy*TUF1NVV;=N8tMAJ@d){MoT*02T8`at&M
G$D}8_&?3Nwa+uW#BS)DA77xU8T+E<SqrHnB>{<>S{)MZn&Q$d6_p!LR_D)Y(2;Ao`7``oBT6v<pk`*wQhbiVbx73YT8HIq}L#R9
h+zoMxqy<Fpp`d!5zDUl57nFvbEQ$V4+8S@p^$U=z{-y?deC5HOr1D5z=;Q_6qt@qAh^2-
4|O@_OhIAiu`(urtFUgAwl_4UZO}9xJV923ef<+k;OCi68b-Uc=-*>B`d`zvd<ut+00+A8U-8{L>!U>U&pbvHy_2V-
WR=nN`3x>yF$!|zjI$0H<7d9_Ff-
Q!M+r$8tmgGt`T;WqnsD{kHW~3V(z@f>sl0hiffP)@OlfzZ+PA~QZ%~;rkrWnPH=X47TY@8jz)%q{<;EbEx`bG8^J%pwmFl66wb1
Bf^*vPH({qJ$R!#SUZ${eL`kM9c4;tkp=+EK70;xCjeFFnzu=+oj%^=J3VnAiPxTkj$VW6lu}Kj(fuV6X80@stMhj52S<Cpu3y^J
`!dvMaTFf{43%t;y=LR+Kz<et;t)h^^5P9rq*}%FGpapcf1fof5fSgA$MUdFtOMdgf9fR@iP{;5tS~X0oOpF07?HWkv;(dJ(?nuR
)C16A?y>t5TV_1ePvL=}si`*Ze?YuugHxCa`UUXoX>U0MmonNHG?b<tY(C4#WGJ)Wtcl`7Ce1e8z{1E2TxEQ7QJnj&yk;c$ARnly
0!LzZW@4FnL)J9A+39)a99%>>y^MpF5R(#s{!LOe2^Hyz78{#BjjrH1nD)i7Ktqx`L(+LR>p)i?g{rPI}GM^wCNi_J_@j?^Fz_>J
YeJT@~yNycUlanE12mPq~TI9RDF=60;cI^_JYT|TWoS&bo{!lbXGjt4spysXS5!;9xRuvfhm`FtBSq&N<2}zFtGg1qaVl|@PNs5X
(-r&Flqb`a(5Nsy*Mc#~~?@Ng6F5>0%q6-5dEC9hHJlc!bVz$Z4j2FeYj+T7-<KO-
|{rjK){+ILVFOt>We@%{n#F}N6aw#@I^Ei$j*Mbhs!afv_`rD%NQQuTi-bzy2My9cq#(F)jJwU_lrM+mwf6Vt|R}_}>`PZw7Cm+i
TY;`fZj#J^r?Tsllx4PO1b$^THXmjdb)nHE{QWWLbW>I`ELu*K)wRAU!eIb@P($VE3z+@{QNDsBFYNJIMi9kR8X(4X5c_D}n#0*5
)g6|Ns<_$;(b)fyt%kj^_0C&)A+M$X2Bg4Ve9_^pz$b_vy=4!D}R8N#@F06Tb8;0UY{Vu6ADOmE4E;oU)83?y1voQ_w+%e4xWKtj
M)AD@fPlzj2V}Vl^Wkd6~%~_Qmc9bc@2Dw^*drZp*eM^*bgS?jV1|`r_-rh8W+PsPGI($dS=M=_cWa+kpEe>ed3DQv8kfT0_#(mJ
3_6gu^QE$hseEZU}>Rx3qkjaKpp)$Sg*%&lab4+W;_zj6rW)WAHO!Pn11byw)0aobYmh}rLe$C5|6g68)cn>2((|fUciUq<2t)eF
Y7qfHrB*2L!VqNvX2bMAe3jyJqs%a6cJQnm+PZ9NO!OmwFed$+xnDPA{wQWqmlT%!<gintJWo*U}!Ym5DTW6f*jewmT;~!AW3H@G
PtiWT`nAS?+1<FQV9NPM^a-
@lh<}G=B7)2|9bc8SGzc@c%1z^>B09Jho!5w?jm7HV_=^AlmImf{FVnX(pEYF1fJdRhEHu(`=c3+qYQ&%5FDZ3hq6Y42cH+i$Qiy
2EdDME*~n)hU+sXKQEYj7(KeW6i1cJ3;0)$qb~9#-hwVt-5-
0S3luF(4M_uFM9!4<?|45%WY%9fyn%^@JjNFP;r@`;qo+2}OZj1rkR+AhOgX*a?6v`Ce|Trt_rM1PkkX9Ge`_C%#4T<qI$g>zu8t
3b*WA4oP>ntbT!)_P1Bn^fT&ydgCNE?O^da6%anZpg)*XbBS%9Ej4wznW*ck9!GD$LOs6*(`k-
qXdl^zLtF&Q{tpSh6tMK|pIU3c^5s&5WX4{;sj6AsgXzEeGrXl%Jxz~RI|n$rBB{MI;oUp2MOf5=P08hOEo*3TZcuHO<=3KMe(0J
Zk^6Bl$diNC!kgKK=!urvpBu02<qpzP^go#Fzd#Y`qX^>daC6zrAT<*;FA_+03x5V{mT@=DguS~h8~&Mo#9{oWgtz(34&|N$C)R}
kxve7-f#v*ba6f$l@N+_nyA^>nTg>RkAND7Drz-
t@odVhEsEY=X#EcG%oD9Vw=d`qa#a@YP4pATmrZhJPuk*t}HjstWL1nd}tno>gG*U2X6~k5Osyi;S8rwAX{FHoCPUs1EixkD2(pu
ewr!r9-
0&XYshp3LI=iij@wb0tmM^5_gZXZSE9`)VnnfX9;;sKhfAgQts+uZJ32%XfLN;p^=AKG2)Q;V~4D4H0yxVDT&FH2CnJTnJRjySf0
69ql{kZ4thX7C)+iuEzv&CBbAj{Uq;8{@oO9ruxO4%s=2%Lp2jCj6jm=jFk3G*y9V0uEF%K!<?6qBE9L9I&>;;!{Kjf!c9|>p@xV
juU%j5sgJj1$F9{KK0OuH9D7*n7Wx`OZ?-
USL$!a9x7J>yEQd<<c#Gc66mmjBQlm6bfsC+{tiv0I1ILd_z}kHi2zN~=Rg729LT}bBJ%+WG}Vi-
J#wO^h{HDilt8vRMZ1Ni4VWWlKT~xn5K+Gz<ty6R%MuU#F`OSzGWTH0iaXddcJ5-
wdm#(_e>we{J#t{@y&6IAJbc(phm;#;ny}84ITp*0j*~W12uH+pG%$DY2M(jZVt7gpzR9|~V_X9%QzL=W9r!G~52BV1%tVa?zIHx
p&u=M4^=loiQ<*D*!pAqBAMs#AXEv=bF|fUJB<pbRWR~UTS9%?RLxO$5Q~zur$awL2FH$<Tws}8chkeF-
&0Q+u?n@L!m(>nSm{nQaqKM(nAZg${Zt^mN9g|I76p&*!=~m#*<<cC#JC*wX$7Gq5@$CWpz|N>6-
88#_w8vZl$PP7$l1=Veuk2YXhj22X96XDxHXA8$INA)2%m_%VYr<xi+V)=2u(v#o_NiA5psv~wZG;w0Ry&7oJ2lLl0;oymD`&h(k
nOPn2NK|aWD6ULYk57e2kfoD8v-
OJn_9@Nxhyk_28$NT2DKaF*s^|n;H`A7mbzk(jcN=Z1{;9E!(R^|WHREOQmflvi4+h)0L7k4lQL_2;0Fc)jr}LoO!s`5hDE-H1-
I*-
17(*JEfa?Ap_+>hk~QC8iJE8T63PDs)9{9Z$FK)2C@lo9i9DjLBWhv3co~k(_ZiPJn%Q49Vf_h5(*NQ*<v(jj!SPq>!cEYSKBm&m
*fV@zAbs{`+3OBwLz<{wO<9%oUH{zv`sru)ROI#=DGE<&kydrq%e>T4r*on?e7NtIDZ7L$FNAxTinoCEX(~X6r}%f3yn*`R36V6H
zZbqcaixxSFS$3T8@h_B&n11%IQ!pYggvR9!P%oiYiTp6jx3Yfb`<F|(}^=n+zVPxW-
~7Tj2k|c+0e2EG`NS_QE8=)t~yVccgom9(LV~qk9BoyFhC$U>&BRClTO2T7slLCp&$Z3$9@y3ErxST?^rEp!qA$wR`kge_Vs8qLK
|kTX91Jjo8BjH58ZP#LrDaNWQ{31nc63c4_*pys@?++Ia8(;@5D1DwNhWW<V96p(<O0Unqxq`B$Ss$UW$w!VlWaG#t8>z;v91MrU
vM=&T;Q$MXAiL0*j)P&K;O^kjZL;S3lCN(il8lR5l*c&>M_#VA!o@p}8w;@|*{h!t7F)VXB|PKcv*vD|6jf;(Azlt5?bS!de!VWV
A0lWlv1;$~vklY!W)dc#;lxZY@DyVsV4Tw3HWxbohpnkx+BLGHBC?5W3E$ScMIJYp4lc+IW#%`sP3@k@QJ9O$9;NR8T{o3RIr{9U
Sx7M9aJUxMFu`N<kmhP0o_<#2H<nJp1KYd<4c040eZsbnFj}9(Wcn=YvmoR>uL1s74r0r>IDxJnRHsMKz1P7(CXotNJ4K@2Qzju*
69W3RfUI%K{7>J_(AxFP|cXQ^f%J?E5l;_!Vy|&VH!q-
U3V!tEQ(<9MCWy!s~1W%1HL=Bw5BZJhs<?388MM8{%D8@H8?^kYxrmO{!meAn4XUC)v=usYE^d(U&|Du+I2aN>Q$VI8iAnw|-
k@Y5Jd37(5xdk0j{kX{jFKQMF+z(`pYMV_zJuL5%ba=s2#fmMGh+t1Gsqn6<5Ct@Vo)qC&q0v1~hzG8dv*hqDu#R?SeO5c;@^oFc
9zp$bjALeI_-CKI-Sia|UL8hA&8juBBqIVUwBEehQXjfWiD*8^aGUDWzMEh??P+dXsyO;0z&w#4i_f^_3FJ9VEg`i^)&XWOlY#ad
k4=b1`A9MQ2-CNiqE5*<3^Z(GeSVvL~!rU%@T?oAMs*`FY$p;Ss|YQ1-
Qs=2$HuAj~ZV~zk?O`~zy2p9qbzf;{LylHs4Rk!Y(iz`~MPDXssr4+k0xN+wJtn)M$1r%rYtHt{1pAtWZxvms`#olk#L*QnL2Zu^
`iyM9`F%K_5^u;GpLevKTAsKYiV_xe@Cg871*woMk_^GG#_1T^GCiM99iRw@kHvAgFy(gVx#WoOBUMzYnB-cxo3KG3IoD3NK;XmF
kczH{(Gqe&E4s{c5MX^^Zju3Qtld#6tdLH9~z>k25D><G&O_A<rcY%kn$2;sgqSNu9)q-
`_nP?vOg9zMEtmQ5&XSRu^?5<q^nkM>@3FSuesyv34&_%S)D##h?-RU0Z&XnI!JY8ri;-mJR_MTx$fn;gkp8)WGK-tier!^cVMTw
cJpU==!YXI=iPoFq_?i9W)XlFDYW^s?h3${8@dJna~AS71<jSO|Z-
RSBxx&vPxn>#?+VYdgFc8B1Rs>Ju^T&8)xAafAdF*nx0?E{kzsUD<nQ;l(|F=7nlLZeo1D%2m8C=H&O7x<9q(fi>H?8ZhwqMQnPJ
wDMFDXjOxUNjngkU~E)#=|T!3+B}grl4pdOvT99B%e5Nvo^0tV}_U3jny?=<FSUb#4bfqGT`PX#Ngw~!DS)<=h&lrVXVucZ8f2Fn
%Y+QXijAR{s@!cwX5_py{_G_AQ=yYLg}}3r~NAM)YTe7c68zcL&)eKP)h>@6aWAK2mk;8ApoHRTsK1s006cn000#L002*LWo|)dW
o~p#X<{#BZEtF6E^v9Z8fkOmw)MMz1<Gk=$dsnN=`pFg+En!_iITl$?d|1NIS>h1h<Swo*Q+@G?|l#84M=7-
EkD>2@bK{Ni*g+24J!o~l4X)am5_N#SepO9NkOAqK`Oywve}c@1<MvU2vo8n;Y<XM<D8sqOMnl<Z6&Lcg(2Z-
k(ZLtEXyU8JkP|*NwX&QS;X`1t8700Ao8sFTr!PQ?hBsXH24<T{^aCj`SSI5tMJX@;`{LX<-
f?BIEvCxQR?)!UoQTsK3oFOm*b7q)$%27{PFyJytR076<&P1c#GS=|DwP9_44ZC+wf}ja{2n*748nszFopn$$}_P3!X6dguqie|J
g}dh}qeh`_)Xo4^sBCWC^<|X^LOGGaAQ=gERMfar$q1`qTO8pTqV26aP<tc<|1?`mN(@L@Zc+^Xm26<;CK1Nq)xfi_44E%0Kb?M7
&zOTpE-B5hiXx+#>Nnuu(#VAWJ0W4ajm?mU-
#^ohB7iAHA6(0~EeMdnix0G(zPV=0X^PYs<hBG24Q1@QlkabOlScK8f;}&4`et54)1`M14VBIvzQFMqcF^)7Rl6s)CiS7qm$98Iq
R@k=FqN@&K0r6aE`+)Tie4l_tlRGA~)n<@3LtZeS4%-
{KH7i;3JZUXlXrv{3#~G69~U?ENV7@n(jm?88yE<sWM~B>9b6w(*bDhw%nU-;7o@4%pEjM!SF%w&3sh6f!X*33&W<%p-
ZNNPyedYk<FA8)!hQ^Tv0B7x2~fG=F~;$Z?c1xy$2@V@b;!Cc})T%>95Sq_|YP!T*jmwFjtSQNy89!3Y9a;Dy_%Hl;G!0pP&hf^C
%~YDXXL!0}>$R(rusnOBAT#3OuL<6((l`tJ4w>_N05rYH3-
L9AX!yz)xQ0oBN99G(Gk9)p98=qee6$V`z}%TL+hSbSMtrhwolrZnY7i2zrncb$O@l?KsZXfZW2T<{F^lSL2#=$)@ljp^3};qi7|
mir-)*g^OWYncKu!9c&LJ3t@6g6njk;K^E-
9rx^G#K2dE(mG5}$Bty_L~~^sSQ?YpvMLg$;dmw$94z+?Y74{x)gj^r5Ylp>F4M$cuZP50#i}q^Ws6UgXOd?<JHv-
2vbOo=yuKRN^~J+w6?j^48m?hgnG(0ki#&$AKnAV_DQx!j)6<cAwJ&ts_lc1M9%Zng9HY4l4EZe?o=ui03g9bY83KFc89A7Y0j%Z
d>71P7g1QK_rxZVpHUteI=el@yL=&n$paoPpv3sx7F(ZnHPF%B=hzElq<U-
*9KIUUaRKa1=xG5RE9mj|J0a)LuW<6*0hftEsL;>{uQ7<an=?=CwbUl0W#h2^h<_N2HhnbemXfNT}Eo^O_roxd>&~)|8eTVeH>5e
{3k9@)s`fO2P5c#G=J$i=)QX?c?I{M)6-
Z4a&!Df%Uokou3Y>?zM7I@g|W1U}_NUWGU>`*rc38<u`Nys3_n0NH<=@oH4x!gmI^6`*2cQ^E+>U6nIm#r;5xu{y7sL<`%^Au3kF
8_ierpXEbaX1sG+Er(Q*(jQ+@<%1UQD$z=8KFQU6DpDEKo#9y_Z@j1L{zYCp2V*A=@IM*QqSO_4Q*D6F?cB`TkukC)WqPWkZ3iji
cvc@x`HZzCpfWT{I${FQ7+qRIEXhPT3Ejh_Q|k2G)oWl4=QvZ4cA6>PE#}oOxJN;zuRkXkQ1_n4uZuq@)_DTAo31a>u5#aFb;Ccd
B*}1^aJYzHmvUq0hyvf8#nYdkd?7Jl%2V+LRws<g@EL!{d(4KC>}r(nZOYM6%pt2uPKz--Vo3KMI$Jx$24NC)A1lAM>T7JBV!$ao
S>=O9nyjZyyJ4$>yvEs>z;9Fz{(%Iu1VCEFwsF8`x@MJ|M};L#P4#pLZB)VPer+=*41%CL#@{j11#G*Sm~J5Qs2U?$3ntDRCo0W2
gTIQt?m%Iwr|Kw$4VVs`=Z%0Y_>Euzh3J%9Qt!Fz)es@RFx%K&AiXl^=z2rZrL6?>0?pVkQL8j_7M#Z6sBfX88|_eLS~lCt#7qtN
eH;jk;7?WK1Y)5S-M7jt?pmfWLqJJK^h-
yf2|~84rpkeo(1r+`&YtK4lRwD*7O~R^U=_6>`}8J^k5)V5!C3tl~3p!?e4BKyTznCH9c<Db+c?5Z?6iU?gK;c3FiK&W%dO8E36Y
2drNlH=sVow)_O#N{l`>hyJNM)lnbafZybx#)4Wc!b`5XxJo#mMwS|ibI=jVm2!*S%h67=^DJ>6c<u_U@M)i)ajW;O0;g{nUP|H`
P@FSjy7^nJQ5A9W1v9ThegwgVUmTE`si-oLly`??wSGv7XnCaITEWtK63uF>(t1MElM4(j`g5EIEyx#bR$xF$jTUK5&`Ih}yF(Hr
RlKY}NZdQBG^9bBMlM4ym{-%=bLJhK&YnavDDl4iU0hh@2D`Otuos9G;DmBc~0&XV6_$34rHfhq5HP`X63BV4CkI<k{=gtq2-gC-
%&p%Dxn`cMGZhmgxH{*~6k>n}MD>*;(&ghY1xRKulHpK~)v$hE-#<x$cqVH&#K^QzxM=KYo3uzUBJ`;64-
5U>0t*sR@M@>y!JTfk`@xfcMQvm~lKuRS}u9QVV5ev(38pFU~aL^v9o9ij#cuk7;2?J#mLR`BMhGK)tW>Yk@+UCZ3-
kY(H7IU^6I0~(~i#F~H*WpOgS8vIV41@c`w}<=GH$)@CW`D$h72$9Q)T8TIq?zP5j&sN}@aYY*Ei9<_EJHh~iAA~No4V$_rO=r)@
x|$RJH>wRhW2})J{{`y-
sE`FP**`VgWZPr#s&OltF?%uXpT&ByB5&!wf+zbhjxSBaf<V?w2*tpD8p3&*mb|^Eo!*IwBFSKgI9(1(6Ijk(^gtEFJ2q<OmcIXO
NwuX&j*fgslP_=gQkX&2BWnBx0c_UqRDR&@G<+mmd3`yyLo`=mHNit&B>Fo8)-
I;1A~#`{m`Dx8r2^ep!xRX7qYC`9h=8d!{{jAt0CUpKGHfo%))6zL7{=lOEGsHA3bl@e}h)vHFSRGA3K(j3i}TTM|HyGnf?{U2Z*
SfgrNr@{%DuOe?sA+lx9%U&?MOt5OSFpC5O(9I78eJ1Iv9~8txeR?(+335>rXZh9&u(3V%?LKz#&ahvZ8miTK1A%~N@EstHqnPkB
6l@2sA`cb+X?Ts=K&cAo|09gvr2fCR5Y(}!AN^<4iX0$|68)eCU(7s!4e81|$eFq48Sq<PG@dz8oOc|aEAUB=ZfH#89`RZK%ipzk
sX#@q2aNJkuw$sLtM(wl&+&=5#17A}QP@)TG{c!fKFY^7g47KP%18@S6VVGUwM6wv!)l_RI9Gc}dR@ddeRBn~)G=)Qih0U5Ha>MH
+zHblO4p6cI|guS0Fg=mM*?rXbzczSjS#OVd<{{m1;0|XQR000O8001EXl!3>V_Za{H%wPZj7XSbNPjF>!L1$%dbWCYtFKA(MZe?
?GE^v9(JZp2?wwB-ZE3oYB4AsbL(!IO0qgLI`P27(6rb)+f+B>6qWLku5))J{DsW`5$|NEW?-T-
B%w_lbsZ7dQvI5;?O93acGvui1eD_Qqq(=@x8*tN~as+6r*6`M^bo{7F`HbQ=qt9@TJ^>j44xM=tF#f7Lk)A&dfbtyia92Hk})Ai
MACaPZC7Mq(+^f18cy6DBXN8d59u9v$`H0x1QOVP^z-OH{g0CHRPow&HbR?Dt0+8&1aO1~(fIsBF%0a@r?10qemq@NcTQ-Krta3X
R!y_(XXz1+yFw%CeoQ|>o%3`3P|af@Byd(%k;YJ@|#a^1@AS~9+JQ|vlf9`)5$ifdUQJ)jq2*WA|P_PW|gm|oRa_0@EgW!Y%7Zkw
%GF4y~h-
^%4uRNGzC;<W0fFOYKGXr$kDclD}j^v~Zqn2Y)w2V_uX(HE;t(RF~5`e<Hpi~ep0!|RVP>${0~i8vLP8#xiLVEOPbh1q-
ABeDioJ`(V}diVD1`0r=Svv=>_EKiSLy*quqd~@>S$=QTHzdru!hadRQA7B2RTb-O8pT0ahdH41`fB5P2-
4Cb7@82&!{Pg<e+41rOAfEpG@(q7IJ^uOR_?P9`$&bhHJ^<7)V>3O21r2a{iA?y@W`9-
H+!x!}zg{(UFF*DC0(o=UoA1Dn%XL*3n<cE_4oEGR*G+TN@mJ=i)wSFfoyB0q@H7qp{-bO=S}E0{l^-j4>mzwe?-
=ec?@s^r{hN2cEKfhYIabu*KFgx+Ze{De+RCm2Ia4@w*Uf%YE?Wg|JQ|%IzkL7h?aA98mfxQozj^&$%tfBHvH<3Qb;~Bg{#X+3b?
?6{WnWaAE*p=QK=jwgZ(kkLiXkMJ(C-
q+(&zWsqXcSgBz7;W^&0<0zFXGKZT8@HKYjP%En)KYXo(D9KD>JQhT#5XG#Zt1Ei4x6wz%4&ROM>IGf`Hne$n;q1bOs)EI<uxs*Y
Zr&xjfzK*yi@wpjHDsYJH5ASa@#SDSr_yl#|Jx8H7ywvycxg%4qvfdQ=ry}{>WvDr)WYu&VBUCB)eAVo;<#q8^I)3REFdaG*CLG?
=J1Vzl|Ld|J<1(YN};|XZ9c1+sKj>T{;H_hq>(Q$hv7c3r;`%Z{Z<C!-
B`h*kUHuj@}0{SL`G@(Tp`)x^(fRn1)A(0^(;7wf_YZR4iEcEdFQnO+Bo)_m%P3!<kL*m8wnN^(@yPd2{?l)F~1**2TO@J3kJF+G
@Zri5Kk3X&C4rO|5IPE9RLx42QU|n79TM~OAv5UB^`fE`TBi@O92gYq(tdRMT24MaW%*6#S9+;z5(IOv`*#PTeS(KrXj=^Okv+`*
NbCo5*;O}NN@w;XejVcd@0=8UMb=5DIc_%mP2|=9+k|{=neu#gFw`fx5^pCUJ-F_$Ad^|N!u)kd$ggIq6(3k%JV*a<aH%!;lef{c
Mu5NZsRriLTubSN*m^2{S9)OFkK@x0t@K;}LHi8<1s;~P-
&kx$Jd!P^!xo_{LW~Tc4j1`2hI9R9{cBoWFikFQFpLq&h5yp~pwE^?LM1~@Dik=QpmXs4VwX_4|-
qo8sS|6YSTJNqxCho;$(XXz70YDUC?J9VWT!J1Bn4$fqx5|mu8@PNfHnOIXrh2Y+8Q819W+)I|qXoV_5--k`4rxGpkHvfriW`Q@e
7T{vbMeAeW~db4z2A@p$h=wsWjC^yh~|CO%dHZ9G@oQ}s}cr9UdE5evk{K7^9N5?VYg&MXEFwU$BJZe9;r0^%8dyH(r~rKH&z?oc
v^MbN6lz`iI_7*$w|76M}t{_&!Ikbu|?py?Xlk1E96O@?ES--UsJ;&P+HN>$XA?}`|Yk9m=3jXZlLM+#io;KfYgZe4^I39fVb^_h
bw<6VcDeOU+{1{_;b~?ptGieWM9bjTCPB#O-
qnq^nwRS_mG$q_!w#Ja#HX1R<Rs|{NDA~C{#M+sHH4B;w&e0c&h#o;tSE;b;!HV#5FW%+B^7*HOfR>?kkw`B}+Q4mu!vus3AH&>b
dnTl`A=O{Z#hy!1IqBAVdS=6#6D|0&rQtH=OAWP8Qf3+(a>*PRCm1kwuwdckDgIa4I(rC1W@Nl7LIG=?hX~`ZEna0XqhN|AWi|!Q
3=gR|=xSw8iLPX2OOAxo2dcd8Rtl3YtuU*_}H<$O6Y>y4#2j;yDw|X~27S6fNK<!33LjgrOwByOA|dksy8{-
c%nUswF3!EpRR^GXY0S_+Fx^S{Lp38@8Hd)!_ggPFWUPXsOZT7cp%jq&)kpP&w89p5vhwAUGK7qQrG_SAhQ^!NgG5@e!OP^nV@fr
y3FCJN_YDtmg><v1E^7jv)XLq-
Q%tiGU>r0}TkGSZ^AL+kHr*5rwbpl@vHCv|ruGGOz00%t$eCWzpTtbgVl)gI^P&IEcJHU{Y9IBkjKcB$8~1_Mz>?#e_-
3;;*87LCZK8a~gZgru3|JT}seXzM()4oQNe%jHY2w#UJ@SBJnU0iWc*sA+7nA<Z2oyuh7i}B~p?j>W_@Drz>iZ`%bct$yEWmsLgw
#9b4<A)E;d&$NBl)+oI~MFAtWp^n4lS0`i&(1y=J83Oqb4<W!4$PXC{vp)&sU@;wQ}52)Pq^1YTT&{0TuaEW#(=gk@%JQf{^`IQ}
Tc-3L#ds~Ax{V0_${Zf7FF-JryqGKOCyU(yg!7dfK61Oc1O^xp6|3L6YjuJGfku7vweOrG6@9#u|w6o*xFqKkb76&>bjlpgI2-
2RTy1%^!CxA5tD}{*?ImK|h3UtQ!alafn_Ho%vc$ws|EU`PVBmNV7A=E%vv*10_aV9R2K%SVQ=AjYDSt@C9N^vK9M%{|=8Z4?po{
WbT&J==##<Mv$b@|L<gS37daUJH+05uC`x<Qk(%cB?(@x|7$Qx~|aJ`n)8?m1;9LLSP2hsJ3<X9>BptB_kv$05l;YGi*PTzK6!I}
R5RFE&5;lWdj5_>bZ}&D0(Gf$V9aw2r-
?;d4;Vvaw3XEYVF|TE{xq@lj9emr{kUTZ4WJ*?I{Y93r)mP0|FG*vR{tMZdrVt3=@h$Au$763*uGH!v(ZwpBuIW9Sb+i53H?5>vk
SnR1oE?U{(IXs`BUE8)#Oyn1*5<)4E`+dx}1m|JlC+YYP*3u+5GphI)IN2t(7yV(~PoL|5ZoJeCP76A490Tag*-
r?w!lSXhiHR>p$5KwK8`VR&!w9a9}40FQl08AK+A6YJ#%pJ_WR!ywBa9G<(fvELRNf4X@d{-}xc!bPsc|a-
hg>pn)>xQm12m}QSV8Y8zkHxZ}EY;7LN(ro!1?mt2!a=0P6luh{3|xH0!yQL_7!qQx3x`g`b$;>(8>y6(kPxL<A0?&|0ge)3dbkC
GQpnO+1FrvE)5#5A3CPTqwZz!T)LE1^)9eNV*~r<3dI!ePjgsR8V9hsLiMjdghL8t_!UhhvAq*8t(>gygMI(~Yz*bl%!51s38MzR
Lurp8?#X#9PgF7*>(?`}FZoCxTs;cG```W>XGjtljgBu6Y8AbT(jG}$gqxYy6AC~u+x*<s8heWWO^>;hUBbZfBv@zd6t7(PDtKw-
q^Y?=f!zNd}3@9O`ReuRSAcQRY-EJejMErngOwv(mVA?>7{n&stgMfRFTDGGcycvVjd#Do2s({#XPj-M>nJkP}gevQX-
T)4)Q^p3C&4(j{sMeu|vf=f@>l;Wq@9@+ylqff3(m;qb?ugi&3j%o<t8ngbQnGP(XRl*6W$IM^lTy1bqWqq4%zmx2>2FO{=ScG0p
@eEgA_^9LBED3}pQ9~cmq{%({Ms&?O{o(Q`4f^L6S3O2Ek=3iOsaAtQQ?v=YrFxE7s$ndk#XZzr{M%9RDd^dc}#k!u=#Mk(TfWUP
NyuVj%lRP#J6+tJX&evYeVO13v|i}ACrQ{r*HZKbJx$k?4#E6h9Z%I!)<R@W1Ag~&?_A>+p(9*sDO{WEk5NhCY12i)>nM>mH3Mfn
_Vau2iI;MLIYbwcF~=_PQJ2TOlIdC`!bxNO!iDo6FE6$k`ybarvG{1td1OlsiRv2H`2)<S%Bthn`TR7F*OSv2CS4js($Bf0xksL9
b^IOuBC8-{VNz-BC{w2f&Fr3+AqcP>3{yaGHoh{Z#nfl)zi|S<qqP;Qhvgy#R#r`@`|~4Vi;J~Fl|f{8C}jE6@Bgki4GF3NJ-Pne
zGJ(1%gV?-#8_PV>}Rpwy3Wp&fCSFkT6;OD&CwRU1~sjyQ`?%&B#7;UbeEhv4UJdkU-
4<KhtCJ+(JVN#tmMalU{+@n|HVxFWBL9r{SSxV1X{OLmxsALmxu~r;7ol+|z3P|BEkD8g$_zIg2-
HtQHHms8p)PbFBlNJET#u>B2Na>zOBYNJeq2X!iYX56q?VtKgTcK}sp9uXcOkt*-
vKg_$(B)AKBX80#s20f9fl6?7lVBjLKUVYM0yQ+Do_wFfSH#cQa23Jl$F3*_K*zQHtDi+M7bIId#7!rZS^NeLK!ngt84^k$slRn;
rtRjw5~`e|Oa&iIx0qZKqV_0Ai$-
7?^l*z^R549|f)j|saTTy!&2pb4J}2M10Fifb(K6bci@ZK4sFP;%38xAguCxO|IqU_l>?k)@E*S?>5z*vyFL*}g7578T_HGljue(
{8GqK?MkZ?b&b5R=B~2#Xg*HigU556US0<*w4$x^$RM4tkT!HUxyV4nWCQBB{KPN99kPo-
g0s$PxNxr3AyFri8$kN=~tYyc$`jag$pKkf$Dya&7%yp%jy3fD|?k#xtXFGM0wC=FJE(z=R$|R@#Ij7fmzjmsacjbQ|H148D?BR(
(np}yy}`Pd(eal+&PB6aNWjp<<51kWebXs*vaYamQoflg@&7IdTxuF1{#<MY_QyFHiR74Ri#(nL5!NYi0})a1+b;3&)R+M?^DsL!
Gf94=C92jEEQ_X^&b3Z=-?KhaZa$H8jU+aHHQNH#A;ow$b~d9O$nakrlNd&D2vFr-
bUMDQPz->+c+!=OEoP|9!=>JhT`zf_FwhrU?3Xq_O-hn&|>O)55w!RG9^I()GHC9nc8jY7^r&ZRO*ZeKu=Q@J3)A4b*t^ivS5C?b
99^$piZE&Xo)rDr}ERT0yCS3A`+TzMuB$HbF8meddrN_3T^S4Y^MPd*xbWRYO1Js4fRi(X;2^NZ=-
>>oO20R{lGH&W=}yty4W%<=f~nGQJq8qfFtRT3_kauX=c90*uyq?1jr~kkYbDig2|84xC^c#>k>`~jn=!_8UH)$<`@6*{P}a{MO9
@C{oJDCT%)6ky(F4c;JYPj69~H~q3&kZO%GfEn|y~aL2>W7578oELpgrOI~4pUR%EG$xWPn!E^OR?zTm+9JTV?Y4F=uUJyi}GrZH
bgPL~_G#)V6i5W6m&*Y;~p6{7di0ZLTaP1V?Qk2S5o=Q63)q8M`kCH=|=@h?HugKp|^LiiFQ&WOFanuvioy20s!R^QVZUw-
L)^&_&_5x_QX<ns*khQHPs{E;d?$LC>WOfT&>n%F&2zz<+vj6FL%l#vYz3<nopKZh62FeZ(*Yj%0y4NruvRKn*#Qd_03owiX{)HV
&2N$BlcAgnvCn`&j$tdYiG_G-JE(+a+1hrx&=osRfD37%^2uN5pWaA9g;VfFJvOBQN*m*H~){M|h412B_vJr~a{;UXt8ocO}#ZN3
mM#cL^d@1?vs>iRn_eq~Pri)y)k*!Xg$j0*ic+;PyAA^3gjK-DSwE&ESYS7M8HbzK}zwZWZVE>ST#e7yl{0A8_0_37!9z~m|rVK{
Nh*8R$-oRSOfFPFC|N`y^EKPoQNVH%g%VSJcz?GQTSvjeOD;HFNslGLSXbFLvB1zsuT;-QK4_j6s^HdH-
=PYu*=fN|o1LXv4{Mt^&yZ&A7>g*cW*MGZa5#mJBCM59`<Cx^(<p#HfZA8$`M;s&~)bB-
)H#Y!Ed4)LR5kYq12x4FMg4nNv=1E7W&*>=R$VY3_1KVBjbbu8UjVNSg>Qr;=yMqpH0Q9>wL(M}Qy%e;q0oJO!Hs?;1(Ihr9pdz4
5f;=^k<z`{{MpY`vfbZ5fMY4y$JAWtx+#0g&69zGGj-
8<evJnWRy91jy;X&g?YSW*n7Qt;6mR9^lduGu&3AttW6Yem?wpZC$PRS5dcjXQ*A)p{?CP(7|p{b4*Kk{B-
3N>oT5jM;cNiHGxco4YKoSx{9^v{&StH+<*M16|FHtgrg(0Dn!^s8lPR1Dbd)372X`5<0Nar!5{Zk?}sgv{ObW0Nvs!`uAZJ!X7Y
RnzbB_;L&A3m8u=gkYQpK`b6H3`Yq1mcZU?6H%;RP4ft0vzp8Z}|2d3$Bkz*LARZ;w1Wy+tHt1hwX#r9Qv4*F9w8*prkR4F=2W15
CIwTTLQ+nEcO_MjV1vEs&ClK<{8HJP?M}jqwm;DTJ$0w{gNo1dmY%I=WEdCH1MP*zblgA(rfOFS6sHDfFdZ_EuwG<zVO;s*+hnT(
HDnZ`4F-Jt{x2}OXO#H*149>#ABgt;VrajGsL*lBRq}UF&J|xbAovfH&7TS6x8>dS!K11sDqnB||DJQwaTSuQ+y-
ePLt#EukdpkUc{u2k&2KK~bn(105tYK?o)CS7A@-
Ug{9smrsdkze~@4z|HsY5LN&%^yp<(Y*zt2|7CwP8rTC+Ba(>Bq~p>Bo_wSS^uz6eRYNt-Pxc@;F^LiS}|W0emD=wFCdG;fQjR-p
SgCwt7D%+BJ_5t9R)GlRU??gep2DKbn-`i&;vH60Q(FegZ6RldOUmvhm6R0K5L})6BYy_aCx~?lhun3?9KYjm|&gDX0OJ2IO2OZ-
Y4d+(e|bbxDV42D4%LO<|E{JB8a-u}e$D)6!GP=3$C5Z1}h~&@G9Do{1M}Hi~&PO|N7QdVpT|L|N@^RS(;9gX1$1-
j_0Y64r!y^6hYeh|TF8&}WZSjD*jhB7Y%}L9z`WTE{0S!am&A#)QMenZ`dmd-UKoY&Om9(SBzx=IC&9O&=#$2i^N?JgvBsE9?kXV
kd@OFEh@b?|{HNwY0?3O(I8>YG$K-
do63RYdXp|PsJI0@9AnOD&Z<RKECsW!BAFibUk|0R##Mx;9jT&^V=3Mqf@Caqq>97+oGbB+rFk_AKmoV`tiY@c~=hrC+>joR+~H=
K7f&W1};0mCtY&<8LEF!ggo8sb@@WP$1>r9>e=}wBE0wjkFnBaVzhL;m$2&hpv3NQV~x2)`*nV@QUM67YVjGkib9<TL7y_H2X_jo
|7-A?2(EmL00f?8>OzKOk~J#+OuFZ&183(EfP=-LNk1?>V|73Y5AT%?<*C#)37L=dd20QQzfG&B7yuV#F&n)3%m<WGsZ{k-
{m!>?g=*ES%Ne?tED`qV9ma|90;ow;$}owysqt|(FLY|rXFEO(5Z$FhLF4_GU*hYDfA~qCd!luI2<S}=f*&U4oPiC$_>`1sZ%O(&
#)g47`(CKD!SUylnsae~pl-phbqLat50+Gq9FzF`;}Pm$-
XkX=f^6IE@+oKQxbyu(mg4lF`Y)(j3Dfn@$0)WV50GCG<smhA)Fs>{GfNeo*5gB{9?)2u>pIf2yPZ^Jr1psF&{mE!QgRnHkuY<*c
o_Ng;On^(P%(kz9G&#oG9FEX$+)to6HY9^=f&`Dg6pD_S%7=8G{8%>4{gUEz{0In<lXbjeTfHK<frRm-$h9&LSy)#=D@9T{-
iCzw=e?UmE|1}&qC_Tc&`l~Q%37KBF<Gu_DUoA_lYhEiwQ*krCb+y8%9tPe$b^oa0ionx^uV{(56!c+n0_5eUv*hqxl~2k~5|l`D
ysap}U~?zEf!WeENLgBBw`k18HG9$i!)pPH}ZI>7qRWeL0399+wmuM<J{x($5!kWvp$-@_<*2;FYWDs#m&<i4Ti+0-
T9*BinBhpy-
+a?fX|XGPZ;`zmxm2IntQn2;vsgU7{#U6L}=S;jp5=tyYN*@WJ4o)DmXF&6Ea1Y>#$>tsJ5EI<P@_Y9PMa$f91F>#YDkq0YW~K&R
bqQ}y{kgo&Pu2PZuiK3KBbnd8NtWb5&$NoJ2Q41&?p?~gs)2@iu&$HnaE-
_A#AZNui840WAae&Ce$E~*^V&*Pd!Yn3M-lpg?N6%9DDLs#Q*#nFr|N}BFuyIztg;C+)%2{fLneu*YA-BbR#y=#mLp&W80QXs%rb
jxv?oe(fzl{PKq<^GC+v&;Ce-
3<PNA@~6Q0mp_A!V8z2!vJ_9tC#dPEzIVM<KgUv4H^cU95z3eD;^!ggdc+~wQoNku6V*Hp*Dt1y-
KHt*NjapNp<A{e#{a+C9=&zTS5*1=}^c(Lv0ALWrCx{k#5NR7012yv&q_li-K&%iR0!bXAH)6zb;nOp_<TFPKC4{bWZ-
<yDk?P7Y^(oc=uc$&`CC3H{^}@$|1RHJK!2(CFvTRYKeEyi~X*|5;<}<>GrFtTNQ1oQagOZsdGzfY+w^g<-
pYO(xy<+OdRDIa74<FqF0~0^Pn$*@VLqrVB*H0In?x$C#+~h2}n#&P_6=AkT*`nvKJTZQLoW1TwIvrOpjbIq*$6-
JT;6{nG#c}sea>%<pXyGQ5Ar>U<eSUV`9p&|36Sm0|XQR000O8001EX1v)KKB?<rlK_&nI7ytkOPjF>!L1$%dbWCYtFK}{iW@&6?
b1ras)miIL<j4{KK7U2W$?0s#_+~d!q;Me$dkiN|%d!GCA3}(y$J4|3u-
zkfo5vCU_f%E4pKXRmP^9<+c=}QAs{U2m^SrO6T&0;{O3RX83AU0YJK2b0|4I~kmlZr0OSUQHO}Z2%Q$p*sxKiv|Y&1&?rq_ZUe2
ONMlR~gx&Q89trA(?E_OhzL9k?Ku%PPZlL{4pZBG_7HOU1;EDDROx$*{>Pg&QWgjL8*k=7~;k;8!6cW`$Ku-Wt{$QSP|H=`{!T3I
x}3lHqQU^q7SBNfxX0YM1d%8efb1kS(|paaCp^N+~kNizQJ8^+m~bDhsyZCCH;isiMixnOyL!W#y}TrA3Y^<QpBbL>5}y!AmJ_Qg
KT}Ll#9*02b!=AjqUENHp<0Z!%fIZWhO@N>`<bW0vL{S!$4_keXyrlSw_M?u#Uq?N435{;FhAzn8+$)b|?@v!=IS+*@8}wfuI*pD
=h1W{3OVKA*>*_RnVVx6{vIZ}j-&U^W;!pB;alo$jB1JDm+Cj*e$1-_Fh8>1-
bY<LJxJ@$B&M<n;V(IQ;eW<nZY8%o#uXc6_{ldV~|fWKz?%tK%>G$1}Fayro$2D%0MiI}xAaTq&Xi`~o54m)^fF_ILilcYd4h{5g
*Pxx+3WK7@b#`1l78X#bx1t5jsmkXdR0cs(uEj}!~C#PCWL<C&7(5gUXyd?D(qsFC9EX!iNwY?tY3lZgxSSLrfDFI-
YcT!Mtg@V;l`(F>X91)&|RV-rS)u4&d#)OHq-m-@4+PZh#-
gP{$f*4fu_WxF!Xg{*XUmGNt{q7)pW4k9VGMnG1)($X7QB34jbkXqxikwvP?b6%1m<Z9Kf$oXB2zRU#XL#*YsC{VF!K*13oeL1%#
2dh4GM1NxE<76@cF<2qXoM-88qShd$KrrF3%gAFlJgdYmIxb*4f3+TkUm;Fk?vjL%$3IC?LS>uJY5jZ-)raB(l8~y|d`?8?b10V-
=mLCDC>Zx?2YCs$LCH~7k_e@!8o~4zsD2?6WhqO$V8zo692nKS>Ay9r0t+nDMEm_v3}{WdVk8A9P6fQ)W3<4hB(a#`x$>&wy1;U4
c0JI)-<6Nvq)!e=^`h9sWzdqvvIv5K#f-
L)L#S^A1L?*Onsp7uy}g<WnE~ZR8ZAXfShJkvmD03)AsEEEzW0W@nG)>{bwG|y&b>+UT1c4VrB=78Ui-ec)_Sx1!w+Z{d{y`!1lt
s;r7*e>F^0sLC50k1q+X~Uc&L*l9reolz9>bNFQB^Z!47RSZgmuQ37-
7^ImGk~<1u7^#})LxO{JA*Lg&$_1g_x)G7wjyY&FQ_ZOGQ?)f!9VhmiegIt}{%sS}$)T@%cohV0{X8c$)}&<{Y1{bjG#2HueFt0Y
_qeJe!49)Q#%1>pnIcyugocsvnN-Fo{HtFJQ2-_Pz{_O0nHH*aXOX*BKI>|-
>2E%DlFQ?l5{*BQ$_P~Mb>wA5BO7iVnI$nQ<zvvOr>RD~^A*dM+R+4s?}GA(?US<nd=e1caLBj@aVM`Ktl_GViciC$z1%j$hBQ3H
f`G)03mw^j#7gcs@F&<@<P(bv}w4%ILVCP~Ht57-9i44O63;Esb&I}4s%L%Y*-
Yo<%0ehSL0X`yzSHcMjNEhDeyj5sKc(<0Sz>?@J200u7z?}R{1tkOFRgfe;6!XUIuYcSjv#mfa^kHuir(1029GMELTFa>`H;|WjJ
fVvRLw7{ADoA|;8{O3?gu3^TuNYQ8b3GSywe^b~<CD6vL<+4?p;DJx-
^!Ye&=)p5q^mf7I;FH?O@cZHMaVrxGvFhsaB6g$rttIK8*4k}c^VUO8@xYiV<%ZSJ4j`L>nu$TMrYrBlK0vZ5;7UZYQH?fjN>Mhc
v;f_UMEEE{NSp_!5>6mAe{4pr=#Gnfi|{_8-
<o0W4w|eUBa5X8Ed#Bs0N+?Fx)OTW{{=mocIyQ#LJ1pLR+bUL5n?@brQK`1N3m&q2*>=A+_u$M4o)cfEynmQPj!=Y(Q*-
^4&8L?#;AiMX7mp)H@L#FK8q$VBht<HnhT+}wxIOXg$U@9zQaxo$OL2c(@?XSHfdHgp^AMvzwL%pC!Ao0x~xGk*^&>lPL=P3rQ0q
%DOQj8(B!qaz!5K5BGg^^NWH(&8n*>zE}2o<9r|49C`+L_^DGt+P9t18ocxwm$j<Hy&F{tlVg0<suT`<(rQ!?B%kN5XD++M23n2T
_72{cRzM?*CkCs}#*o1$RwPP{vGVSgjWj-
M97Ae)OQvF;VDOh+8+iL@?R$b~5I5$`RfWIrUA>l?oK6uHP7M)5%gPDM%evf!>OA50Ng@hl2E3;@-
Wm(R3vi51&OL^A{UeGQyh;gHPOxd=k*==uk4SH+6YR}qW3zV}vEtqTE)RU{B?n2qI+eBv(uo=B|>@ajwllsyEvc|_eZelN>Mz+Z_
TIP9u7deQygF4JhA9>WTkHf<SPJmLVb$h(@!5SRl{;3G4hBp$K3uC&^$Hv^;U8TiNE^-
NQfZ$l~@Hgz}TB5~YV<!o19UNM8`gI@;t$D$D2sZ2zP1QiPj`7AzQg4!ov_jD5iB^UzRV0H8&lI#iR@%r)9$d7Zx$G!bpUWXpCm=
ndpvASj!@5(a(ijs;70eqX+~kO(DM3lQs~dx8JIo%!(-
e*bsT;vf!1VxT=lXN35Vq3W)2t_YGf7`}Obx%N<NI<%akF5cFX`HihK@FFBn+(RLUHGEg34~sWDams{6;*LS<d<H0yPC%I8~#E+?
?6g2<{vql4X@|R6iU6kQE9)Cvlae>E0m+4+r5B<>uXBA=+jH77k1ZCWwvWM^j@VW!5WJXHaC4b@y|iW%wf_z1Zzq^uNU{r7+Pg?j
VU@Teh}_FFy5Q>tx^X#5D`+yY@jqKZ#9ADMz9<S%5PUelpT1L`Tv1d09EF2)e^GMFVey?AgyC=&SB`klJHH)3u0cA0<?i+BH%4yN
A4PKWn_Zlb)$0TPmk@-
qzAGbQhe=g~Sgx>v~`RwyVKH%NO^igF9d=l^E|V`m)fX?JaC8&>O?3y}D{cX(=+H$Fq8Cyd2QJHcHHg*9_Vr;F$9i@7*Y%68b2Pw
{9>lZ^SZc!Q>#Y61f!kxeSU!Dd-
n^az6LG`8>q`d8z<#UwQaRtu+=*AYTu^({&{LzpEekJ<KXNq?(Ds9})}jy8pwoB*`>=Wku#lW*dPa-(eNAWo*3L?v*?D#Kh-CAl~
wR3dj#dAKg#zsKxY-?cCNlc*mqlO2OTvvh_jLmnc}Go=>!&h*q0ubnln*Ysd|457+-
9qZWJ_qkwKo(K)RCr%Clx^JoL&ZT;^c9U6tl6Zb7iYb`Z${5$#eT%)am5i0KlA}CP*15ir?1QY-
O00;m803iTn22Vav0001G0000Y0000_aAj^mXJu}5Ole{-
aB^>UX=G(`b1z?CX>MtBUtcb8c}pwG&sB(zPb)1cElQ1#SIEpQ$S*2UNX*O2FG(!P%+D+4;z|Rl(aSGL%}dOLDewpK96bYy^2;()
Qj55_;^Px@a)A166{3|;<&<K%08mQ<1QY-O00;m803iVGL`*CP6#xL>PyhfR0000_aAj^mXJu}5Ole{-
aB^>UX=G(`b1!djWo}_<E^v9xJlk^P#+C2<ieAjaf;L6Vj-5);OIOJ=v^|^gXiAiwb#YlxlWa<`K!5?7Bhgw_<!ka``I4M-
`i=`JjVHCig9J3XPoG<#TQ?X*(fL;7XRl9|#b(Q8y2u3Emc{#YCCU+ddBY`p32!nX(;}}1>_SvqxDgfO`HF3dmB^}L6h*z>x-
2#<N!B~LD@Bs9bh9l=3ElESavI(1nYL=5FVn(2{#q5e8on&DOf0GMkS~@7#u@g1Ek(&?QL3JDzfJRN+acc%*x4OVB?kfq>?O}Kb$
7Ynil4b2v@5eLT@1Iptb`c~ZPhkQr9&<)Zlv65f~G=Bn5Z({;~s<S<qv0<$-A@59|rXJYVz$*->cgn&;BQQHMu-
{{U(7<7gN{z<N2$}n`!dq_4IP`$~C{cIRE+etI0(&xwtsL2nMMEZkmh9^xgT}>BO}46^g^*4KH(1Ssc%<MJ^|0S(G5J$=US$?d!M
SC*QrEym>Vpuu^c~H_()<OMbn9u9b#UTG?tqrXkq?bbc)cu4T*jS;1GmUUD(Hy!ZuZeslKAl#N;Z`G9@V*Ue|&zL_LHTwcCQrk7`
zKLP5{119@T01O#Fe0ln(0sHFo6#smIfBt}fzI?>-
qS|E=x@!r>k#36my<TsbaiAAkWVuH{ztbv9RL711{Sk2v6!eTqfmHEwZxx)ad76Q?GKqS=;d@r?mP;X4tjHN>xwr#@|GE>ER4U#h
#bqn8W=V-
tCk9fo1dUU=fp;UTfwS4%)6AKsVLl(|zPSQa8?Y#fY|j3Vy)AM9EWm#tZg%nw(*P7%>!Ji?GQc~{Ss)1Y9xnuLAMk?tb|sL9I1#d
O-
@X_3OR<$*d=25GYll8dD+bG4;fsa=AMD$>AC4p}cv^{|RUxEJ!?4PP*v3ShLaz<&UXMfplO|c3i&%<#Iby})SFj<(txA?w0lv$)l
p<$WSJ>_9iphc@x;T=>$jWV+WhYho8^~WEy`T-74KGts^-
2C78WD?zzZPj8!wfWSe@Ip&?)O7ANx^C*RizND;$@Ko4uB+BEW$7_ZL`H*ifV3A{v{RJiY=A>6>K`45VjS&OXW?mv$pC#D_qqpq6
G1WUYk@}oEN+G8kBv^5IiqSzSkmGcp~Y`n_Yg3TBH#i65c!yWT)T^fm)HTVjAL9=k6v2*Kt|yL?~=nM1<Ga3}2@(coF??9`)<`Wc
vOWJ8f#r0!X|KTKB{r;#sVK&qf-=JcJE;#A-
d*r|k22Pfx7gxjCDVjk1wqBr74oa>R>bwI3<xQ}VkJsvFQ5MGf7X+{=<LCD<9~UA2y(@-
VW$+*((LfQLOA{oi1|@foy`Nq#E`hPKCQ+|?C98tO*S?9WUa-V>CoEBp3qSfG1(gWeN-H^6|kRIvqL-
r|Zt=s=4@1@RlOsvt0Vk)IGk3imAlgg^icD6aRcs3a4hnIL3CIQ=IQkuQebX_e-
c<oQw%3kPhK!h&_|2k59T$b@Tf6A{f84ZIdj4YUEbovcIHFsuRE!v~jcL(5=HI76QmrE67!Z*8nptESRio^8!iQlCy-
;GODCJsUiNE`74Cq;<U-0BkhuMPZOBtaoyj5=7khWrP2QFhjbH19OY*vr$)^GPj;s1(C*ESiS!V6v#!4XlPVNTm);d7nSj^sEsx-
adua^UA2P2m?mkS$|P}8t3<XQ*e5iFBV!YXFS8U3*%ZVG;iUGZt}ocRb$YEAFMGj$ELOWrywt5|O~Hu1hlmHGg5?d*VYNYwQ0{V>
Zk*#nmO*srx$og{NV1x{xw1k}WLpaKj6`@+kvj;yKVsVO{-
jK3SMYHZaA24q!O)Z9*6@v@6W*zt+FOmjQb4?`y$8(U9sI4e*YJlvwH7C|D(BnkrjRj?Bm&xWMeEC-
!ReDz1_!eR_X?JWQVi02&>2}khCq6Rc51aNDY0P18ja^Jw;s>a;BdBZ!8_(DI}!UlLl?NIz@ZO9W(^!~2JP&ybM!skbz!&Gea8^%
De%&7Q6xSxWM~>N(EjnAETX^!8W8_6)^A$_K;6r&9yH%$n-
5WB<D)Q(798RjcpuIC{ULVGxwjNF*oR=Qh;P$j0V3e(5aO6<#3J<+4VwK{ApJ^+Thr4#*ZU%b62c$wGXQAhH+WqiiD!r=FsWFtBV
QVjAPA*ANwKATlW5iIHd4kGM1xu}gNFgG-
+8x`n$q<Q|9Xwd)M0_DPAE^nkE=At0HA0N#>0Aun=m%~K3UonJ(0yNBv;B8ojMqr%2ACXfco(0I<42~GUb^g2i{v!$5wVO_aA1(9
jq#dekCtug>h-
P#Nw#<9H}b)K!3l)zt>xN@|C&yqerN_Gonv0P`Pa)VpW4s(Hus7hX_SP{$fC97^2jqGJIV&XRmjNyO`o((v)K@4ACN)MVOePHbN#
Ep+we@S<Bkm3;MLK_9vjyF@Hk~5eao0MlVm2z>&!eOKFnOSl|^&NcU;+rxiNHRfIH}C1eDwBG(9rr7i)K$Kc5gw%XB5Eq)&-
JnQqJj91Kv^rRyV;?Wl~8G&{<O(vpE(1xI{B2I3KhwbJg0Ex)a^mSXW5%BElwiH{)2edKWa(UxysocRN%JeuRgptxbhyi})S-
Rp<B|18MLAL5SV{kwNb^`&LD62lj0#{c!(bZMp{=uOnw_>kj>u@pYcd(Fxm{)TeEr#w<bDUVS@TzNZ5EoFIlH>(J4s#MONK30)0Q
Y3TLf#c6_(GL?jX{?IE(NzZn}rALX{Fh7-osK+9eoCF;!~1RU9!aFhv;l4Z;CSgjXWjj<vRLSfOt#xpc(WSJ$lkd3KL-
|K<R?T0;fZfTuZjBN+6c*Ko7p%rI3T866`8bo~-$jQdUYlQR+NrSXtC_uy4lf%hS_91yo*!E4ZGt69!I15TBM|ex&*aLd--SQ^!9
0rcve%<!Rv2f0aJ@o##dX$o=RafBSpjuxL<wlGxM=<alKGJXZe(n((p0)-zm{_$Y88<+dsWmfD+v_>2}D3&Fuu9VNxOt=7V{<;-
RQIT%4E%;`@{AfffyVHT@`h9*U;2&faTN<Tu>>n%`calag~3DrnpJ#;E>tqO6!9N4nvB_xmFD*W1X4b!fgc8idt0_Gc=Kmsj{X+b
Rx6J|((bF~GdcM!tY?^NAi5m2K*+s+2<VM0EA(?)#*`C|&x6zmg>CY4$4mwjU}gL*zCaJAY3+X%3LD>7D|Kf_z%LnEFJvUZoW!@I
z^O(DUBob~(3CF<V0^Xa9jgqR|nEfada4@+->h4X!(UC71<BeqU6w6Z|2P##(%V_8U^jq51}#A{l~=AlcYEw7r@Gifm-
a*N${ypA3e_a4~;Ao>`2UaGMxp(KI%gXb-
W4WXDz0Ujs@;QrxQ3&gTxtp5)T<zxMS&;W+DSz$ByrMw@vruE^#KA=oh(xx73BQ~bjL-
o|?^nzVrkqLmP3UCS*b!4SpQQe8>6=YY6E8G@eTR^#T?11zI6^OuYcA!zXC>KK2XN#QJWp=(Au(0+Ewp(qp5dK&Tiy`4(i6vxwak
P``lRshh25Oc8<7#F6R_U6{h5#@JqA^5~RdL{q&87FEAROF@mhC4Wq`%y}p>dnlt=l8r=%yjTqNQ&M(Ue|<t^w_dD#Q~Gfh+ezlW
ur^*rYveOOT>%02O*`#%p=Q>xRod={hz9VOd(qS!k}jBBd;f>}V%g5s>st?iVbn*6D3=QuVU6e5oPWtmng^c)3J~=b+sdhuOtBKt
pyhm-BqBSzDpPR4KYH$?T5z4*&IsPOg8!)p&JfSb-afH^MB{)K;_wt!<9pLhy}B4Bv}#PwUdvky5b~IBE-
1!w@k3v<XUo%QAg0s;||a450`;%+?Q#sbrdEPJomy>8(QK7OM){C`D^>1M_FNuLQVb;ijVQ72gPU$M-
{@Lk_nN7gtZ)BdP>Nqn4yYy_xrG1w5mZFvi?^b-
OwO!`&A1K@Ga4a;N*b=>kus6gxn`4xo3GeA8Wbr(}6kq)SzvQ8iVk5Nfw#f26>tdquVwX@)~~lem)?2MUUf3Xho>D-
8(Kr#gVzO1<_^{%MZbI#CU}wtI#9!I6dPaEvfuw|kP{iL8>^=BgI&y<lgs4#o18%KYT*7Nq563QE4qDe?i$!@XDBVbEL{wu{Ir6w
0Sr4|%v9vG;`7?Er2ZR;I>}9J?hxwo&)k0N6oeSTzY;fiV~UNr?`nR2G9s!R_?65c`01TR@qGqN_}4zRY$jk&tDBC5V%RB#KQc!G
I+?Km3kEn$-
(>INyVP^}!31&^Kwr3&NMI0DBZbZ+iW3>IMU7atcliN7eC*L+CkCJ_%7JEms2Xlvo3waGn}Y!2y=;<3s+H@y%id&Q{wMa9fFzs9U
H=-
=IcizZv2hNJxm!;#y4G^K378igE48S;MfX1l*p6bCnkknm#^6Ye<@j^CQfJB9&;_9IM}mfpngO$M`HRG0xfVz|bGy9KRakS1&_|w
Nwy$Q}FtG!;og4jG*;V1=@drNB`tQtx*Muk#Yza$ct5di|+{q#RXp_7{c$PzAc9Yg)+rZTN*L2yAG7q4-
0DUnqDR*Ka+sOVkd<Ty#Flr`VJ5JwH8L6M@%Ca_eAT-
{$C|rh@jr3%Uc%LB1neGH*Hj79;cSESb1TnI^E(2U@zFT*a$Btyes)u<$6>i<LrymQ+M)1t5#@6+LbIcmJmurD!!>ArI|VLqtPoq
qL}u~Oy{0gdr4Md7S%Gz4^`rNO|MgN70rMQ&Ofs(n9ok<K|kZ^$9hDK*k`EtYlv&^|8?r_X+h1vSY>QE4)xp#y~tH@#VNo}ADIfv
jJ|ava~vRR&JBF>iA6G6r+Hf4XpaUViqH4(UH@@V(|Cndh{4Vyz6FJ5HPH999f@^Edh{X5@`t9!A0r{A+M`KRLxU7grxSJLY+dNB
7&`Qc#s?BrZlma+Bw0&mAl%&UBxMNZ%((4(sCxOl$iv&q5s-
has+Qvtel63pvESidl1bC4aHcDzsY;TwBEQDEYz2N6bP3WFc_&1!Suye;aq4SI0hrRzfz3^!PMG7-
V~yR_74m~hu1_w|21>4~wQqHrzq~~fv1~uq6X;f~-I*p&+s)lm>$s#NRKsPlVpKm0V#QLL(h({u=3vf(Vz_6{ozOmDt-
2H*LGiTT^|O$v^BNE5j$jH(!{`aQS^v^uHu_@j;OaA)?FFt7;lRMuON(Slj#T}hTjkysZ6)r1%hEPzj91idt!!FJevC?TD;NFiIT
dBRo>)~jpzGof32ZIldi)9MxNW?QFbDfgyay5JkkAHT1V#&5Ilh<bX#NQX4(i}@JMJ&orN4iaUguzdR@%aiC7#e{z;8P29|WKOk7
Bgp_s19GM~J8VOMN^xZp}fTm3_8C50eHw^oFBqsg!@|?=_&OamJ)8y17FXVQ{4TdMC`yS1O%6tyN%j|Mtmrd>2yITn+A96c9Qc!k
|+CweM$00nK#n`01}r43q<E+Bp2<Uyyv=rdzhiICyy&HHz4+5Ze=u$HH;t(3f+>t^z-
Kps#bt88!F%G|%ZH2}H>|EE$pJcP(YSklHkFDTC2V`fg`TU}s;A<_Af_FSb;F2+L-
#&fiYvEr;RE)%@PZTt`=OxQJ^X3i;PFmhnM09IU830cID_X1;4aZgX!;+IV1|=VZP9)i7P1J@NXW^tcmZrwSdZJ)4W1T96#l$<A(
K@ua32<CWoujSUnkTMo(Y98g}oTFSBx83jOpvD1x|`e=vH0&C<pKZX!(L0aP@GYGI=gPF_pn**8=;Hix1$HUR=2Cf3!(%iHM&AN_
w1XmSXfKA?{IhOKi)*D{cb{~m31EzKwu!fF%XetvJ9)y3az-
xBZRFhwfIKUNDD7AhM6ZgF3hS%>ds~()8o48}fux1E@;>=O2=$Cb7depq#L~7d?EOToQk;d8lki9m;p<~T_>o>F0`O}SfH-
ffuSJg{<=Bnp>2MSJ%l1{Iw6`<Pe3julS`JuU|=<&rDACCE*j*Px-hKNI@6^*a|)f@+)w-
{0c*RGy6Cm%37Lol(~bM2mwa2+ca66XlsLC@iF3`eV2_V8-
A*bVu1iyt(1)3nHn<!u$9<n8R+&p)5A8Wki}(Ks3~ROVCbgLDu`V!OHnUTb_?rf#eM`&UbvikIGv^~irtf}uYlHrYk^X=?qVVv-S
w+D7f_dVC+)T*w_%JKEWBM5vP;=#`AM>c*?NG!fv@m5J9u3q`PTTL3GT08wE^Er)}pIyN{0UG6b#UV!6KGmi9cT%=eWK(@m(a$}$
}nmhD{aB~EjN+}GDx@OAhsNvzEhU(*P7LVSOnAFaK;}XOxD#hOLd({JdE`4(|KJDfnUI!wFT+(SC6|Pi5YKVvN)ck)yq(%_0L2QM
eN1A(HUhl}-
P(!=*Ka5s`^21^#DrVSmuD=Jt(W>F#B$2=$D@e=&$0dU!pEO%Ibgosp(cTGaz02w7d9W5t<3Z1<kvDzSND_d{*))>WdSIn{^r)_y
e+IT`eyT$XadL{#e~OpVh`3R6_UV{8RJ<1!&cDm?*8`a%7$H0j2@{Fs4l)K#c0Yxb!m0o+KgQRR4uZ)Nnz^)P%wY?5AFzX|i&Dpr
IF?05OW7U}t$&kjbQ@Q<`ehh$Wc8De^^MKox$O+(2ZmF)6ioM~f@!j61elIAYMkwuV2{Y`o%GsZv;;zP3Ki(y2ctHE+JShUxZ?<4
>nc&k);D#?t_T4o4`h)aqvoavjWpkxTI<r$&%PgZ;6S~!sSnIXJ3#90dxMr0jtT!m7v_)c&7XYI?VlcM26)tAuMe8m7QaAH4rJi4
C_Bt`%MrEqQ<mDTDxVBfRz(R`K>2$63k|_YX9o{dp50cz`UyMtV+?k$G1w)?4|V8=cj(tBu#f*;jykff_EgeU6@G;Hp-
16hN(dahAA$3aH6!6c){S@2eKtRO_`*xcQ`#rjEDf00RCN<U*!ZLN(>sCCbf`^eHhP5kc~La6G>mbA!A?UOCjx;I^_^w#D|_?aKL
Jon0|XQR000O8001EXI>CEXS_J?Aff4`!BLDyZPjF>!L1$%dbWCYtFK}{ic4=f~a&s?oWpi+EZgXXGE^v9JSIutYHW0r1DG2VxTD
X1y0V$A6fn2&p(VkR6U@bb~Mxs=a>aOAX-8;j7N^+8-y4WJ;kHc?fK2b`4o0wD`)13Ut^*7EX(J!2+7dG*hoL-nF-
7t)V$(AS$VjWkCd>OfXd?LScH4aj7b)=N;cIRp6Nz<HXJx{!8i0H>*(x55_&=erK+qt!`YLHf5Uq&IHz3ijB>~_1BpULEGH$slH-
uK{^J#$r(PAFZq;-o93rvqx#bwPgkadV^G5qN~={T)s6K&sjZorj4yFGNTZ9GXphrlI2??lvll@3aovr$K5ib(A<hbG@f-
nHB`>LzcX_I6H$6gz91FXmk`pKC%%K-R`g17Cscx#%W3Dd6p+kZF6E>*9^0UWYNP~-
fW8&R6_jdwejoqhK{pV`lIC{w<3E*86jt$9#AMD0W|W&_uhoLgrZ!j+RRm}Ag<x01_zDkA$EEopFfXm(iJuD%{+CqzO9rY1S@51)
F#(af$&c8cO7c}9TEx&$KTT1!<P+*h#{0f0J&3TGWG5q>GES|NK&!Zz-
N^lNG`4&$6?%4Tq)9v+Vq}7(89empoMgJSO;(<aIlJyB2>(Z!56h^CeEM*K;=VjtGbBFm=pwMQiE1Ez*X5=s_HykUkPwhl&V5$&^
+sGdY*d-Sb?Ayu^z$>-
uLxJi~nDdZ<nHt^G@|i)}uXduCfbTk}>WwIbB|VVf_GYd@2m~O&314b3dxMUu;(S#G$84n}cP89@(WESi5(>CCOVXIGp>QO_$Poh
EAOel+J?#1YFCNIu$sO`)6wn&P0P?!_NQ~O%W;HcWl;Ps-jNJmVgnf)<$X<gql0OJOM@&4AXvSd1pF-vt<{Oi?Q{IwUW=UsNrS{t
&?oWn2e_TpX@6=Oo)h|7~Gv*k6G#2_vSS8W5*5l^zh21x|bR}WMx!ri}&JLincA*-
lLO?wFzYzeSC`CfDAw=rf&l9*0Wc9AJHJ|V#P+#_P{e3obz&Ag=>A(t0{3^RUVcvTprwE$QH~C)K8njZPklWBFR{A83gN9P(q%%x
#c#jc!NhSPt#@8yls4=tkXKO>dQiMu-HQe*b;-LZuAVdQ7y}B0oH%W&x7Qys&G&_;sX*1+p%RO0-?%x-
7q(#?LFRPTJlH86*dn{FCMS*<RWR}uL3ycgAsG6!h6l;lof#q=u)+qe(69(GgTN<^~VOQF9$R0HwP<j`5};Ufnp`iyDbkBKhKIS+
1`EYUOsVP42Mi4T_ZCYF4zy^mBTdrRqE^w_%>{2^t}wGmt{h7S~iWDR&L`H`69cE`QCW^<q1Itn$RF{VHnw8GtYo{Ad>&hC$s(g(
{Z;5B}Tn2zG9v3)bjnQj!)<>DQ8J0)SYy#2emP_4z6@q-
RK!>8@GEn$Z5xdU}K5?2kL_7GX%vI(Hq|gL8XL7>?n)Xa&#r9Cw42Y)VEE#aTZdj7vesR9P2Yg75`cCg7a{sejH&_ahCw!nzM3Hg
#K(tSlTM=J%aUp)QW;l%QX|8WnOQEr>>}!w4)fKyRPOeI?X2&r+2ZjYlH8&eAX{EeAmq0rX7xcQ>K(aPG>$!B7`VCejS9|W6c$?W
21948)>9@U$BNa1cIOVbsNBrfzUssa}ab2Z^aIPwT0yBYDdb|@}naRnG6L<5bN&+V=GZLnzQ+Ae@I|pR%i$^p~7azj?E$kg_+FG^
?~GNLdOZ<5r|T09eU^_6lziSbj_eL-JE|dmGz)mx2c!yyz4VS`o8ao`okLs-!_ycV9U-er9L6S$WnIy0#Hi>1QY-
O00;m803iT!6?oEp0ssJ21^@sZ0000_aAj^mXJu}5Ole{-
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
q1fGNZ`@008R>001BW002*LWo|)dWo~p#X<{#PWpi_BZ*E_7a$#<BW@U0NaCx0pQE%He5PsLMxM~<+1*(w*eHetMKsLBTwl(SEw%
BGE1|ywq7BXd!bPzAdf8QNR$)fEP&GaJa?s)gzcgG{sH2s3w$VOq6!(Fpc6;|-u_~sg<vZ%|YPz!{4qru{X1%rl-
%`i>VB$2Ciqb+<jjY{UaS%KZIrCLCcU#e}Ae7O8;HXe<~S2x$Qpa1?e8p8$r1SfEIdj2N7l2-
rm>X+X~x3iCzzm8_(tA9ppn!LZc{c!n-KGSB6N-R*>*8v7WNGhBIs<NqY7Nmo<*w&4x3aDghC&ucWp-eM){SNN77EO@=J(aM6+%o
!MwOOsr;4!5{SHh+R_^3Ig_nsaSo#k+H5_~`96x3`q&V(tYym&8agW1pn8D!4CoI{Ojz+p0Y2M0uW6#Qr*4Z;^uZ*Zh_qX+5Orvm
s;B31_M62WSr%p5h;awTo*gJ`rHtz0gFj0z(%SX2149RV>XMT=B5))PXN{@<vt)V-)>)piLO`7Z{Xfwz`#{x&{Hi(tSIq>;*4p-
OD4m^;K7;|h}D0_~u!R0gjuLa{nv{BXl=*PR!?rmba`Q6QHxHF?kTq_dc^+q3Lj$$qB#uer~0mv9TpE#tzN9Lh$yt#c9MciJ?|V`
(r>vwmHAqy(R}G@cTnwu27i0fAEYOu4Eoa*UlPJ)+pj!CGx|pf+(!S;-
PN2i%8L;C*?C)GTq}oa1j2*LI1Z=_2omy+Fk?DF;e=eQ?~s6KFQ8mC#!zmeIeYTVw8nqZub>sCdVscx9TyX$RglU8LUcwb=1nIDO
HM@{2v?C5`JA?vl#fkYW#L5I;+9(C@WLkY?~BoWBHJ9IdQTsM!wKWa`A+F_Mm%2Ogo8G}Jk$HY?P^c7XbYYii`_FDM41wkhY~JTN
{$n!J#14C=I7b7Y*jSiL54|DGg{;0FnRMPnrFkYm1j8<wjO?-
pk<>9o^cKHo>>ir#eA1u8o_iHJv!w{T$TfNEnD2SJ~@wYF($ZsHzrC+fN9-
gQ=?Td(O#5Q8QQSBqD1F%Ic*ex4gr&kQR~r<QJq{jm}p8B+JmU*Mg)%KdXYd1piSZwA?+KeqNpZf-H&$Y!rx-
&Znr6TJ3`?P@m(oKL9`amZ+=48@x6In}@ky_+B47QbR?p{AnH450W6+AId{kTOB$#xD8drBReil8^uVLs}g6w&CvleeA-
9GpGnB)lS|{!lGyF6zv8tV#s-
H)z09eokf#QG(Bz_25Auw$DQqy|MU&LciW5di!McxCixFgO9KQH000080000X0OuHE)bRoU0LBIY02TlM08embZb4^dZgfm(VlQ@
Sb7^mGE^v8`RZVZ(Fbuu>R}i|?9#XF@iXL3FSc(Nh4q1ye9aaQ^q1bey&6WjAMw(^$?~`QtBSA6D7e_QjKE6jXgpg@L*9eS@TET|
$G-
rGbSy{mxb6i)nfC5uSL4SfrfqXnYPs&12#a1~&vY{#@gm_+7l?B9cR;#+gI0jaTvQqjQFO_yKx%50|TTzKO*X^lb1*)Au*@Q@`qD
fArMA^pZOpS+jHW=N<G2eOKZ2Tjh&c<IR@x$wU@(g!ybpapX^5W{+y}aj_r>Dnn^T}uDIDdVzj(frk10R11T$2&Fli-
8H7FVJ_tyxA6p67k)VEG!>Z{&CLs>Z;xCa|<l4Xcp{`Z3NCtaeJ*Y0jqV*pwZCRFw{wVg@!r+<o#3lu}zFQ)B?=_r?|ez}J$ai&`
difn4c2oNw5g?01&+E=+=!VsQBghK}I3u3>N0eLzSMN|7_=lUvQgWw5wdh8hSHeh}v67ArsK;^~ClW$i>OCAUm%e8(LL`qbvBP<I
ROuMFcDusush*VeTz7E@Do+dQGQ9nltMEXR=3qAf!Me=mC*P3LTXnr3&u-
>m{LmuRW<PJ(qdcOG_^WyfI?n^KiSO$H&GW)Kw$sz=EN@CW@fI%yu;8K?a=6n3D<|LEwrHyI6aIdYplfO|NZvtE^oGL8N_&1;-
gRayD%UXg%>P&*R{-x9=Bg4&=N&l!7woE1#(k1lVI+8|&Y-ksWiq|L|+m$fjP!6<4m%%-
ymG;HmUI{U2Vzj(RjXNMMo6RjuHRz4s+aN<y<XMfXZBYmOQl2BHRQIk|gx;Cj6eWaz8$r@9ZsD<^_bG=+P<p|Sd(Yp>>!o{AL^dt
hJ@J*R*WZw}qxerZeo4w84LT`a|WFb$=)J{#afWy_zbz}3bYiLytQ?w>RWx^QgN817nsnGucslPuOqz+rN!0IX|qhp8ugBF1_?~K
@{-Z#lRiVwF9ywTnPK9EBn?QkTN#pL}3P)h>@6aWAK2mk;8Apq1~`GxQm005>j000XB002{EbaZKMXLBxadA(ZAZX-
!@zVj&(oWn{0MM>0eYt%9*iQUZ|Nz{_m%#LB0n<SHBjfz#Zl~t1H!2mX3-
)yf9FKizStPci!@XaS5{4{<6`w{$oky$_LR<|z;HyUD9WoBe#{Cp7^nayVNJP*RTn#Iu~xL1ofRfEJt-Fp*dCrXE*x)0;24%xwGI
?AjHgGZy5CN=G5v)O1Y(s-
pNlSQ88shLbvuu9@IQ#y*`OlJXxH5y+jH_J+=4<>D^p?OM!EHjasuGMIk21#bO9SbBfW#>tf#)}{{?PQJd8*?+w@71<SO=z?=n{D
-tF^MwIdX|N26-P$de6|F4cnTtwEd#4$eB-ire)nFzRqu3Y4Vk%!qs%;KYPQr_<KjbiJn3Jez3G<PWS2{`(0Q1tM;+$Iid?d#QMo
l~A*+q+c%FymLf$qp%e(H~)p&B=9rY%6!z&V8W?5oSwzqW>v}1@>2klwB+J4+^mff!hmp$owpJZG6@zyGcf~s}gyT0uWyW_iI4}E
spM^#Jzx;MBR<Llv0`Em692qPx9!@>0}n>HE>|C-;&xzeerG}}^I&2*xtp;6k}Ks1X5>P$Vw>4Sv;Z7?@#3}N4=de#1;sOd-zO#*
3)e2ofqbf4>cqvAy=ou65?GS=d2HR#+>X0yPW69w(f)l-lyWkhN$qzrcEb2T@a4nk-W6Fe<p8$qU^!^oJqnODRv<5KBQ!mzej!-
JWBt>&?U(Fw6UO3kmKxy;Pf!f4v2ZDG0vM#iaCo>)w6u2v9<PS@2O{e|aFNRSJ?n!+~YoT7p7p7h#@3nmoZ!$4jv#y*HWdSZ4-e-
KLW28uSL3?Q?6e6vAx-)=T4`?-Vpj0c0O5%f1sb5k~43~t8V{!MQ<>D_eCuX>lINq^d-
d)uc?&C@uT+eFWdZNAd$rh84ZYQEM6Hij?T$kb$bchwu!7<j?qXgut7ul-l0zEW8FlZZw~_6eTzw1h)?y-
p2Qu3(KO)zDInh3nhyg>#HgRtWl|!A<|>ebL<1c@{StFTYcC8_ju;npxIt`9Aoa12LMLjbGgLFTR<KdgCz%eAD~h^-qB-aRjC&t9
WkM-
)8u>;?v9_#sn@5pPBO$jD3>DacDuYnjWtAu7Bk@DCUh93;7WQC>XKEJQQEkIL}P_g3##h`no&pdrF={LC|}XBSo(POZCCMckc$n@
u)(8xr4K2%e_W0&*GVYvjXb**D!u6Tg*JjSH;^hxL+2}&-Is;e#T>Ez}@$~n>s$d+1UYW-
}Zao)jsYYys)|6F9Do)m+yOQ+dZ7@V9Zwv0Ba=j2wFb{(H!PP?1>*t1b3!+MF0piX0g~AV#X@TlnwsG6d)y?K@1p&;I*-
X3Bq6n8_c7J2;(<DVdT61&E?=b;w>Y=Z5lrU3sYsHc@hVRfW(myq3w~x)fCZalBc2C5P0nqP!hDlPBvX|x$TZW&{Ve>Z?@SS8VQW
F+tKadW(1ciI{`%!w9#WFHq@GEm#{Z-
b;Tvv#&!3X@QK^2?<bgPNQLk1L3VJx%tN<A>~RY|QTzK3YGWA8mYXurlfUXCXwa7rAoOy|_r1xe|A%z3-
2>@;*#k0MmGgAi8J}VB-
}WyFO2gq`ST;Mm+XYGD08E5P3EcIOBGpgSl^1N9GQ3iaPNQCPK90b&u;4LWO=c7v>W>)~`;Z+u+}U|kHNn7c@5Uu3$F!vv7*<(fX
Qv@w&b!0Oc+4=ocj!2_24*+6-h$!~YEIQO&oZcnrnFYGFql0M4Jr~MkN%ZF_W`NA7|kexSY+lWFxe-
@l_Us5CMl^!)QCgM0*+}FU^{7ifLaE_?*Y=^et|b+If!R#b*^U*+cy;9XPESg{W3LYVE;EUk8)q2<dZk(Fv`Cuw~x%q+0Ef=W<xp
Z^xh%~1Y9P0hKISal07o8mbT*{(ZX)VgUf+v1?F<?td?|x%&a7kGfHPM(uNRXbiLWLZsecvQH~)MTIR?vdup;LgR~`ugKc@+r5x_
z(Uz$PewWa$3xc|yU8H%$z(cvd2PBLpcej__ac|NGAPv9mQpg?7q*ta@j(5=s`Hc^*w68P`9vN0Q9+(`T!8K0GBu)X&GY18Bv*BX
(D--Ru4`fyObc?Bxj^-}Yp@?kdwBA%Clhca8?blOST6f5tyIEjXVKV-+w~wYnShGT)QDznY5Hv3CVE5OP-
u2+;%wc|XK?do3^w2y}KReCtx1^)%z7@>hHV^g=I>(0x$H#k}H+!AKqt5<8^Xz|q_t*b^x?S`>`<ahc@t3IV92|6ZJNupE-Mz!(!
$VN{uYdZBSBPMjV86)B-
p>Bfo8zOS<NdwEgCjEYmw)pLomr^!InoF&4r=>6$v1oZ`}>`p!=29l@tcFgUE%Dn{`)_E^97>tmkA8(i$ps+$DQMY-
J>@kymv@G|Mj0=A(;g$^I1BbgJb+ZKJM&vI)}TR-
J?A)_nX&bkMJFZv7UdH)IOF6UJiD4kKgPc9_{S!kfp!>&sS)P^?aVr(eCcf@!rAy0sieH3X#s={n;yY$j@Z=^Flg4+&_48gg=Kz$
45}BSk}M%_H&dvpQp4B?R7dkZ}yJg>>YKE_B$f(e|t?%@Yw8&0^i-+IXc|i-
9O%iv3G>0fB4&1DCv70eBJ^;h(@)ye{_8CW*>_bG5z+>UlRJMK__L}0GtYqZ4CPtA0{8h*M2u3yM$(=>rp6DY?2*wi99m++Cidis
~hu(o=Bk8wN4*s74615^p9LpRSpA<mCiB(8avC*5WxkHnZCCtjV*PnQ;n|4(w?Z(<gDFppKd2-
X!w9F7RK@Oa@T#wufhX99QqH3?Aec4GC;rSSxcP;{FC#K<)0bQi@z*f$j5x@eiHsbO32k<h$#tO!HGGaR!e~W+j8@dxteFpZceu~
`<=UJcp~FnXgs^pQxl5V{RcsFMl-
2rFj4UPO?=czVl+2XCKW;YPLe=zScn`RJ7!owHN#dKKb?JP!rHU+b?M49jAsv$fy0id2S&e`=%1P*thd!|h#e-
kb==+}NI;=2#%QS_B&CWJV@V7JzGT_w_m&Lb4X^5QQQ0~%Z=1-
jn+ks_nVM(KELy55%`+z6^|iFson?f4)L}3uO_IKdleJ9v$^<jCP1x3y9&elSe8wR!>6RUtiR7#sI5{!)VY?|p?`ar&P1H)yW+ut
3gzPm#cb26A8ckb`m)@+s(u#T$t2IfAeObD0sX0pwX^W+;hn5J@<{)XUjOR+zn$!4&$yC^?upn|V8o8-
R!84I!J7ZFoPO6Md`F&Qlgz~_ym>nLet2Qk67kQi+8m^edulXjPG(#$M*3B_2J>8a<)9qRpwE>H%jZx+~!74c8*(S(dz{%*oDaO&
^z>v1~ZL=sZZ6#}vj+)ME#U<h8=q*l%tOSGe@a!}UTo3%7ZsP+D^)&vt0Ut2#T?|H23|z>AYxmEPcpym*!6V&f_c56jmlZip;}p$
M7jm#5F>^Ou+Rk7BeW{+I_e@J_Dp;`uBFV!vp0DL0b>HPLNYF+NHw2k}Fr|k8=$wUY)Bvi0C0$~Za(Nn6{9rao>(Uj&m?xhKT2W%
H7rJYS+zK%jMZX!DAcbxQKSzR!q<I#H`3kNMQS=xWoDY2*Pz34z=Xd}3r?mj0HiCs($9Ykl<DOd>Erzv<7M6sGA~cCH5)L;9Qx9y
_gJ(zH$Aq`dr^~T72;a$RHC^Q}9yb*ImS@j@+>tKw(zvWDgs01F6^cNp4+`N|zxoxwwbj6FFR)t!bcvHw1MP;?yT7W+sNRsR4@$1
!gb2pHz#^_YB^r!0$mW;Puqcu?2DiN%Uoz>we-Tl~WvG*?tQy>0eb4w>&7Ybi42;8pwZOp5VEj?oWi-Yt<rrk%#16;Hs^HWD4v6o
yeRmP3-5zUdTz_pFpM+^&U!@Egr==hG^dMbs`pW^`+kU%o3ke%SWhu5=_;6+XB80e@K|!=t&%&upMH~1<)M_^zvqe3znk-
M4n5q7yr5UEygo{#>EGoF9rX^7okT@?&Np@|q!7D0CQjqp3HKzsY`&wX|$&rAm@r7-
GLfe_?3DyBb(V?2AEW)Z)4u66u=W*`FRz+2>bk^#Z`q9-
5oMs(|7={obN+#;eKs=+?%`+g7Ov{#!oJaX;%2L9jA$#UD&S|3<4Cz5eYxhMFx{AfhE{%(_GDpM%A#V3pi1#r3#s%KsUtMJbioM*
sB76oj#ICh~mQ_1jdv2r7kKmqJT^KWbi3ztP*auN=055JID<%L*CveI~9Z^W-*4Xe+fX7X#pe|^^%Hr_Rl&OhH1*q(U<eNc6w-
r@sjGP6Qbph;>$>7{jzXa3rtfH;@3(2y$COHHkT7%$h83)X0Y#G=~e3cWRC9IA(ViQcV2+$m4C5}l|zc|4lu{f8bFBn1~oVYWC+L
3|JSD5b6TAVYS(uB^aAf6|nGf0((2+n6hBnM(~z8>uP_LC>EwX8zAlwq0%W)ad{k`TF^$RGJ+DW&S9MUKa)Be3IyM%WMpaw>b$f#
l@=Pz<D81){~b$N>yQlG_4M;B(*>pJEAzj3Rv(6eOMXX9H#0K?7>N{<&R*HP}S3SYv7)=!j<{g@UH%Yl$#0*>j!EmMp3;#jn;OhN
<pj$~p$5_MGu;Si%P!wX$C1X)u-<j~WGAFqtJ4=5dBuEl|dJQXI*7TA8DZ!tIi-
s(lw%Cy4~fB#Me7mXnpt&sf3{`*z1h?ofhgN@Q%7m4Y(=tc7~dfvI<s8K@{8F%VO!$FBvZ0~glZffk(<lrq>_iwl>)&(*60N=RVv
k^u@}+8F>|yCk*X`yM7sfTSj1LF8m<!bGYNKEqwWw!NH0Z#=aCsLizO?H01YVpU9B1<#v55HZ2x3>-
9});m|V2k56OE0Dw|beGzgo=&kR3dE1`4SB8m4x9V|CdkTt5)(*twDw^I0-2L*@Z=pBt`*-$a#|@O#XEmQg%H|#@7-
Y7BL#~2UYQX5Z@4&0w=&a-#r|xz<N*b8sTSuej{0CsBX4PWeI+NVFhDmOaYKyI*TOB9A(l!ld`CB<$=gh)-
ZjMrBdG`a#X7u9;?|2*h)(@dEM{@?`FIwFRYpr!oK}RS(r-
PXML;yAMPpen!S6)us}h75V1kGj%#?JuEKi8|p9otX;2gHfN&br?Q)nGK%*gG0umdyPM7y+wqv|X|)6ltF3u#D|UCUuJ!7lb07|m
Ru#KBkQ7^oj6%Vd6WuuAdaAZt5=lLOv`+ADX$6d6|SGFT~plV5kr%~COi{;7}&oVK<E2C72T?sh}vh(^lIATcQ_$_N_CT)X)|iRI
Z>)hHPO_jNV$g?EYTdkk9?xfc;-
j3r9mw!77Ft3zg$K_IdoiebcBzTYv(2`|VOiJlYh1;boXGjKH)VukOKk{*kAm~Eq|?D!DmvcHs3a#Iu`m1~HfDr1H#bmW$ZPt$-
G7k!Dfyo`Z2CI_UB$3$ayi+H=zQLunP;M1_zy}a(>fd=C8)=19uF!xGsb<j2PC}borRwO(9DPxf&xB?>n?8==BQeA99n&q<76Bp_
Of!0C_PUu6zTH&Z-
mkxO(+mQ89au*O&+|J@v$mv2jQ{;&8Tz$qyCx!CNh2*H6ZzVj+r5&bHi08b*<L@ezw=e7pj%>v8Li5NgAVBsRR5#4YBZWi8Q!nZl
mom7A&=SI&(9>1@$^_)-
QyVbj!;@GjFI=ShDfAgkEWr*mnluN#Ap@E>eY(vx(RneUK&4}bIRjE?K^orrs9}sO%H?D;F)o2O4zlaj6p_eZz5t@Uqj7+_Ax%lU
&VDaMYoqkB)D2y;MVIu)`Tep;39v}#^IGz$I5dtBdC^Y1Ug{1KNxALzsY)sxF4J~bugDPA3yWjngF<2VZ8yP&tAVuC50-
z|dKD5wX&PVi5|uyTC(nzRwWI=Am|{O?CSsDe>9-
T28Oiq7$a$Z)MC)b_dc|%~%PEqUWT#A5Vcv+Y`k_WzGUOj5xkI#z%LtlNSIK(9!|uSP?wXZA0(`biDMJ?=U0U#@)46roxHCaX58$
7R;F+t$bUsaB^deiS$<p=LBB{6T<oF>-9AnOgA!R`gcJ?~*sY-b%WgaXR#RkZ22PAKi&($p?ml_b5*w>mO=tN8wIdieAR2x*g-
<bMzrwHm~#n#I*so6?vmd9W&na)!hXUMb~*9L)QU61vcF|bP)>>Y0VRHn>rn49{bP3CF|H1k}huOHt;s^8iws%=PD77M_KGeOI(s
3yzCgI~bSCWx(s!?KUmY1~x|Jk=nuc^Ny<J0-(s$bTx5jDQtUPqOtHnt#xASi%6{BW*FHu-h_;&<K&Ni*!W`vQL&zEkCj@4_VuW?
1pM63e#@661&GWkC4ty5$#&#-
iZOk#hynZEkB5}@a%$Bfz9HSlnJ10p20PD=***9tZUqx>P{RT$Fo52DtA1LKysW@1tAycONOi9UvQIJT_kQbDuR?eD5eFwK%Y8WF
A|>A<W{!a%!efGuvXC+3UIhOz63r3=#9@LxOTrwE4Q_-
&24a8iwGvLWk4WZ9^=?r?$4}6tDlbsH!7aW(qvQ}*RpCKQrrgg*=fl^mXmAs<B#shcfosPKm8<-
;uDr)Isp}NUD+CYCHPw@b$BR!H!-@V09juiIh>UB42|4@6`PW+=`71#5h8GzW!b_H)qWN-
?mhzfTrr*npp(Xr^7~U!vXa9!R}i8eS>ij7r|U-d>T2*^?~+BtQFUydl()Bb%coBHv{ydumrn=f(_!&cRg8--tnnAmNm@R-
`guv9e9Ft)WpQ=SENGUeopN2Hc(wV8#~#J2W`<dEQg+HxY*>r8l9VZLtL0@|R8g*t4jxQ3f63G=uI6G{z2d2wIWJ{e9skw7xZ{^k
KJZMfTvDx7s^GPEIccw6S+%ac&f}TbY`M5qDFdC)gSdF%=|x-{H-
qZ{+RHDruX4@qjG}DgIYs%x+Iaaw^_DNynkxo5?x#lM+d;pwLoox#DVol&1{dE*+XS2F^Zw;!?`G1!nOyYTt*IY>?@N760lyco`2
V!~7YeJ1e*QuUKh^HGe{!kuqbs{#0doU)p=pEQ)~fD-Zx#mt$huA9iZ71n*NV3%u`S{qq8C?o-
5mbHAg^wIKt{(a<|oMdI1g{B0gVl-
L?GBKi8Q75tTrysu@QapS2K}_q;q#kv7mk38;!c}d&Sj5U%MytZu{F{EZZQBltU4{W=%G7n-
j^>Hdx0p&km$F8wFWcfA3ukhL@A8{&ipOrt<3Pr&qq>u()^T7vlqNF@u}`Rm#PEvVGn~EIJH(qu!YJp^EFr*2rz;83QgKfbZB9H8
&go3s6e|0u%!j000080000X0JA5w;cg57001HY01p5F00000000000Hgr`0000?Z)0I>WpgiOZZ3IYZER3W0Rj{Q6aWAK2mk;8Ap
ni!6Pvsc002@l000jF0000000000005)`n+yN|OmAahY-MvVa&<0wVQp+sO928D0~7!N00;m803iS#=nELX5C8xIGXMY&0000000
0000001_0fZd@08DRVVQgh{FLi4!d0}mAP)h*<6ay3h000O8001EXiW6b3xd8wGP6Pk|BLDyZ0000000000qyca)002*LWo|)dWo
~p#X<{!!Z*Fv9X>Mh5b1z?CX>MtBUtcb8c~DCM0u%!j000080000X07dj^uD1gK0OSb(044wc00000000000HgtGFaQ8gaAj^mXJ
u}5Ole{-
LvL<$VQFq<a&s?aa&Kv5b8ul}WpgfYc~DCM0u%!j000080000X0Ko!i$VC7E07(D<05Sjo00000000000HgtBGynikaAj^mXJu}5
Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBV7X>MtBUtcb8c~DCM0u%!j000080000X0KiyoKRpBh0Fem*05Sjo00000000000Hgu>
GynikaAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBbSbZKT`V{|TXc~DCM0u%!j000080000X0K5`OfCB;m0Bi&R05kvq00000000000Hgtj
IRF4paAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBbUbYWv?ZDnqBE^v8JO928D0~7!N00;m803iTiMh)O%1ONcM3jhEv00000000000001_
0o*$P08embZb4^dZgfm(VlPH-
a&2LBFGFu_aBps9Zgg`mLUn0ubZKrcW^ZzBE^v8JO928D0~7!N00;m803iSm=27DL0{{Tm2LJ#t00000000000001_0g6BX08emb
Zb4^dZgfm(VlPH-
a&2LBFGFu_aBps9Zgg`mLUn0ubZKrcX>M$3Ze=cTc~DCM0u%!j000080000X0KGkrzgq|Z0OJ_|05t#r00000000000HguYL;wI!
aAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1y=5X>4?9ZZBzWbY*g3V{~bDWiD`eP)h*<6ay3h000O8001EX3s2>)hzI}xY8C(hF#rGn0000000000
qyc|T002*LWo|)dWo~p#X<{!%Z*py6bT311ZE$aHWo~qHFG6)`Y;<XEFKuOVZDDC-E^v8JO928D0~7!N00;m803iUu=3G-
n0RR9J0ssIl00000000000001_0ajK308embZb4^dZgfm(VlPH-
a&2LBFGFu_aBps9Zgg`mLUn0ubZKrcb9QGgaCuNm0Rj{Q6aWAK2mk;8ApmD5DHs?700658001fg0000000000005)`=2rj!PjF>!
L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO9XUukY>bYEXCaCuNm0Rj{Q6aWAK2mk;8Apj+V%O*Vo004Ok001cf0000000000005)`
Mq2;?PjF>!L1$%dbWCYtFGg>2ZDDjTLvL+xZ*FC7baO9bVQ_SHa%C=Xc~DCM0u%!j000080000X0EV&&&Nl-
907eJ^044wc00000000000HguRUH|}3aAj^mXJu}5Ole{-
MsIR$VRSD;Z*6dIZe?zCb1!3Wa%C=Xc~DCM0u%!j000080000X0C{>pwg?UY02D9)03QGV00000000000Hgs$VgLY7aAj^mXJu}5
Ole{-
MsIR$VRSE2X=7+YZ(?~aaCuNm0Rj{Q6aWAK2mk;8ApjO1K4`oF0086y000^Q0000000000005)`if{k`PjF>!L1$%dbWCYtFGg>2
ZDDjTQ+8)AaCuNm0Rj{Q6aWAK2mk;8Apo_MFf;Ke007CT001EX0000000000005)`esTZ+PjF>!L1$%dbWCYtFGg>2ZDDjTRAqQ{
Qe|#rWpXZXc~DCM0u%!j000080000X05(4JP!t6K02mDb03QGV00000000000Hgt~n*ab$aAj^mXJu}5Ole{-
Q)_8#Y;!MPUukY>bYEXCaCuNm0Rj{Q6aWAK2mk;8Apm&RRpkW_00845001EX0000000000005)`|DXT>PjF>!L1$%dbWCYtFH>u2
Y;1EcV`yP?UtwfzX>KlXc~DCM0u%!j000080000X0E`HJ-yjbF039O$04D$d00000000000Hgs!umAv0aAj^mXJu}5Ole{-
Q)_8#Y;!MfaAj^`XJu}5Uu9%zbZ>GlaCuNm0Rj{Q6aWAK2mk;8ApqtE_x>dS001KZ001Tc0000000000005)`sJ{RJPjF>!L1$%d
bWCYtFH~=DY;!L{b!lvLX>KoHUukY>bYEXCaCuNm0Rj{Q6aWAK2mk;8Apmwo{2Yx90037s001cf0000000000005)`5x@WdPjF>!
L1$%dbWCYtFH~=DY;!L{b!lvLX>KoJaBysSUvOb`V`wgLc~DCM0u%!j000080000X0QM0L<ro710MZ5k04e|g00000000000Hgus
%>V#TaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBhKVRT<@VQyh(WpXZXc~DCM0u%!j000080000X0GUpWJsAQ303`$f04x9i00000000000Hgs$(EtEXaAj^m
XJu}5Ole{-
RBvx=b1y=5X>4?9ZZBhRZE$aHWo~p|Xk~10E^v8JO928D0~7!N00;m803iSsiOR>15C8x#H~;`G00000000000001_0jSde08emb
Zb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcV{dMBWq5R7ZDDR<XJv9OaCuNm0Rj{Q6aWAK2mk;8Appyy1W+#m002q^001HY0000000000
005)`g5&@IPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoMX=Y|FaCuNm0Rj{Q6aWAK2mk;8ApnKn0oOGI000gP001HY0000000000
005)`@#X*kPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoNWNCCRaCuNm0Rj{Q6aWAK2mk;8ApmUnN*GWD005H@001Ze0000000000
005)`X6pa|PjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoNWNCC?Y-
w&~b1rasP)h*<6ay3h000O8001EXq>UqGJO%&&)DZvxEdT%j0000000000qyhZ!002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFK
1<RUvgz|Y<XX8Wn^h#E^v8JO928D0~7!N00;m803iUgRgMJt1ONaV4*&o!00000000000001_0fYAd08embZb4^dZgfm(VlPy0Z)
|ffLUn0ubZKrcXJvF>a%FIAd0%a1b8}&5WiD`eP)h*<6ay3h000O8001EXvnj$_!vX*R-
Uk2xCjbBd0000000000qyfqN002*LWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFKA_Ka9?z9Z)`4bc~DCM0u%!j000080000X0GuyNx
!nW+0M85n04)Fj00000000000HguY{{R3_aAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZBwQb98TVd0%02V`yo1WiD`eP)h*<6ay3h000O8001EXp$eJwYy<!RYYG4WC;$Ke0000000000qyhN^0RT^M
Wo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFKlmNWM6Y@X>4pRaCuNm0Rj{Q6aWAK2mk;8Apq-
5%{QV30055>001%o0000000000005)`s|f)BPjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>KoYd30!RZeMg|Y-
MM1VQpV!cx7WQaCuNm0Rj{Q6aWAK2mk;8ApjBXL|7vN004Ic001Wd0000000000005)`oe%*4PjF>!L1$%dbWCYtFH~=DY;!L{b!
lvLX>KoaWnpArW@&6?E^v8JO928D0~7!N00;m803iTp<&KKn1ONb{3;+Nm00000000000001_0R<BQ08embZb4^dZgfm(VlPy0Z)
|ffLUn0ubZKrca%E#-Y-}!Yc~DCM0u%!j000080000X06SWoyQTvG05b>x044wc00000000000HgsU7y$rJaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC3WZDnm@WpXZXc~DCM0u%!j000080000X0GISfM}h+Y02BxS04M+e00000000000Hgs89034NaAj^mXJu}5
Ole{-
RBvx=b1y=5X>4?9ZZC3mZeMVDbZBpGE^v8JO928D0~7!N00;m803iV4`PS=g0{{RT2mk;h00000000000001_0o5M?08embZb4^d
Zgfm(VlPy0Z)|ffLUn0ubZKrcb7*C3Y%XwlP)h*<6ay3h000O8001EX1P(lWivs`v?gsz>CIA2c0000000000qyd8?0RT^MWo|)d
Wo~p#X<{!_Z*OdKFG6)`Y;<XEFLY&cZE0>{Y%XwlP)h*<6ay3h000O8001EX%vmN<T>$_9YXSfOD*ylh0000000000qybVV0RT^M
Wo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLY&cZE0>{Y+q|>Y-
}!Yc~DCM0u%!j000080000X0G(Xdn>qmi00;sA04o3h00000000000Hgu<C;<RZaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9Ya&2jDVQgP)X>)WgaCuNm0Rj{Q6aWAK2mk;8Apl;PzaeG>001}(001oj0000000000005)`dny3{PjF>!
L1$%dbWCYtFH~=DY;!L{b!lvLX>KocXJ2P!bYE>{b8}&5WpgfYc~DCM0u%!j000080000X00*@5r}6{<0QC(305AXm0000000000
0HgsdF985gaAj^mXJu}5Ole{-
RBvx=b1y=5X>4?9ZZC9aUvp()a${&;ZDn(FVP|D?E^v8JO928D0~7!N00;m803iUX0C&rc1ONai3IG5m00000000000001_0c<n@
08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcbZBXAYiVw0E^v8JO928D0~7!N00;m803iSvD-
2pM0RRB~0RR9d00000000000001_0X;bZ08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcbZKp6Uv6)AE^v8JO928D0~7!N00;m803
iUVPLchQ1ONbV3;+Nk00000000000001_0kAp&08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrcbZ=yDE^v8JO928D0~7!N00;m803
iU|D{PCW1poje4FCWq00000000000001_0f9dO08embZb4^dZgfm(VlPy0Z)|ffLUn0ubZKrccV%K<W@U6^XfAMhP)h*<6ay3h00
0O8001EX^4@0BPzL}2(GdUuC;$Ke0000000000qycS30RT^MWo|)dWo~p#X<{!_Z*OdKFG6)`Y;<XEFLz~PUvp()a${&NaCuNm0R
j{Q6aWAK2mk;8Apl?XT=R<p004Uh001KZ0000000000005)`15E({PjF>!L1$%dbWCYtFH~=DY;!L{b!lvLX>Kofa%psBE^v8JO9
28D0~7!N00;m803iV82KW9Y0000Z0000b00000000000001_0nbkX08embZb4^dZgfm(VlPy0Z)|ffLv?d>Z*4DMUukY>bYEXCaC
uNm0Rj{Q6aWAK2mk;8AplKWQ2;Xm000#N001Qb0000000000005)`H&6ipPjF>!L1$%dbWCYtFH~=DY;!L|b#ruYZ7*MCcwudDY-
KKRc~DCM0u%!j000080000X0DnaI%(DOh0Eqzr03HAU00000000000Hgt}Q2_u?aAj^mXJu}5Ole{-
RBvx=b1z?CX>MtBUtcb8c~DCM0u%!j000080000X00fmtPs#=W0D=(!02}}S00000000000Hgt&QUL%@aAj^mXJu}5Ole{-
RBvx=b1!3PWn*h|E^v8JO928D0~7!N00;m803iTgK;=y65C8y}I{*M000000000000001_0iam{08embZb4^dZgfm(VlPy0Z)|ff
V{dY0E^v8JO928D0~7!N00;m803iUvD-Mh|4FCX9D*yl@00000000000001_0l;bj08embZb4^dZgfm(VlPy0Z)|ffZDnn5a(Q2K
bZ>HHE^v8JO928D0~7!N00;m803iVTkBZbD1polG4FCWi00000000000001_0XKL708embZb4^dZgfm(VlPy0Z)|ffcW-iQb8ul}
WiD`eP)h*<6ay3h000O8001EXI4OL@i3|V$4KDxy7XSbN0000000000qydtB0RT^MWo|)dWo~p#X<{#7a${&|c4aPbc~DCM0u%!j
000080000X01yWEkV_H(082su02crN00000000000Hgs>iU9ymaAj^mXJu}5Ole{-
V{dMBWq5QhaCuNm0Rj{Q6aWAK2mk;8ApoHRTsK1s006cn000#L0000000000005)`(3}APPjF>!L1$%dbWCYtFJ*0SYH2QTc~DCM
0u%!j000080000X0F;5pmiHL|0L)+j02crN00000000000Hgs%rvU&@aAj^mXJu}5Ole{-
Xkl`0Wpi^baCuNm0Rj{Q6aWAK2mk;8ApiwBEm9>4002QI000;O0000000000005)`a=`%rPjF>!L1$%dbWCYtFK}{iW@&6?b1ras
P)h*<6ay3h000O8001EXWd=_^Pyhe`WdHyGA^-
pY0000000000qyf##0RT^MWo|)dWo~p#X<{#Ma&LBNWMy)5FJE72ZfSI1UoLQYP)h*<6ay3h000O8001EX?nF#12NeJS;7|YnAOH
XW0000000000qyb&b0RT^MWo|)dWo~p#X<{#Ma&LBNWMy)5FK=*VZeeLIaCuNm0Rj{Q6aWAK2mk;8ApknTdsJEl004m!001KZ000
0000000005)`qTvAmPjF>!L1$%dbWCYtFK}{ic4=f~a&s?oWpi+EZgXXGE^v8JO928D0~7!N00;m803iT!6?oEp0ssJ21^@sZ000
00000000001_0X^pd08embZb4^dZgfm(VlQ%KaBO*BV{dMBWq5QhaCuNm0Rj{Q6aWAK2mk;8AprFYe%ylx0003K000&M00000000
00005)`_2~fsPjF>!L1$%dbWCYtFLGseX=QgVaCuNm0Rj{Q6aWAK2mk;8Apq1fGNZ`@008R>001BW0000000000005)`tnmQ=PjF
>!L1$%dbWCYtFLPycb7^mGUvzR|ZgXa3axQRrP)h*<6ay3h000O8001EX=NMzu@d5w<#s&ZY761SM0000000000qye+_0RT^MWo|
)dWo~p#X<{#SX>)0BZZ2?nP)h*<6ay3h000O8001EX)L!|8@D%_6rZE5j3jhEB0000000000qygCY0RU5FbaZKMXLBxac~DCQ1^@
s607w8x01y`d0Pzk20000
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

    # Imports consult sys.modules before the search path. Retire only older
    # payloads of this module, including on rollback to an existing digest.
    cache_prefix = os.path.abspath(bundle_dir.parent) + os.sep

    def from_previous_bundle(path):
        if not isinstance(path, str) or not path:
            return False
        path = os.path.abspath(path)
        if not path.startswith(cache_prefix):
            return False
        version = path[len(cache_prefix):].partition(os.sep)[0]
        return (version != digest and len(version) == 64
                and all(c in '0123456789abcdef' for c in version))

    sys.path[:] = [path for path in sys.path if not from_previous_bundle(path)]
    for name, loaded in tuple(sys.modules.items()):
        if not isinstance(loaded, types.ModuleType):
            continue
        if not from_previous_bundle(vars(loaded).get("__file__")):
            continue
        sys.modules.pop(name, None)
        # `from . import helper` can also reuse an attribute on a live parent.
        parent_name, _, child = name.rpartition(".")
        parent = sys.modules.get(parent_name)
        if isinstance(parent, types.ModuleType) and vars(parent).get(child) is loaded:
            delattr(parent, child)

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
import tempfile
import copy
import html
import json
import re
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
    DEFAULT_COMPACT_MODE,
    DEFAULT_SYSTEM_PROMPT,
    DEFAULT_TOOL_RULES_ENABLED,
    DEFAULT_USE_TOOLS,
    DEFAULT_CONTAINER_ENABLED,
    DEFAULT_CONTAINER_API,
    DEFAULT_CONTAINER_NAME,
    DEFAULT_CONTAINER_USER,
    QUICK_SETTING_KEYS,
    MAX_DETAIL_CHARS,
    MAX_MODELS_LISTED,
    MAX_REPLY_CHARS,
    HISTORY_NAV_TTL,
    MODELS_ARG,
    PROFILE_ARG,
    REASONING_PROFILES,
    REASONING_EFFORTS,
    REASONING_SUMMARIES,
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
from .OpenAgentLib.emoji import EmojiPackError, EmojiPackStore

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
from .OpenAgentLib.context import ContextStore, Conversation, build_messages, history_to_messages
from .OpenAgentLib.Tools.Builtin.context_manager import _SUMMARY_SYSTEM_PROMPT
from .OpenAgentLib.session_transfer import (
    MAX_SESSION_BYTES, SESSION_PICKER_PAGE_SIZE, decode_session, encode_session,
)
from .OpenAgentLib.reply_context import resolve_reply_message, sender_label
from .OpenAgentLib.vision import ImageInput, attach_images, image_mime_type, prepare_image

# Text rendering
from .OpenAgentLib.Format.Components import COMPONENTS, Attachment, has_attachments, has_components
from .OpenAgentLib.Format.Components.Builtin.interactive import Block
from .OpenAgentLib.Format.RichBoby import render_body
from .OpenAgentLib.archive import stage_file
from .OpenAgentLib.Format.TextRender import (
    RenderContext,
    prepare_request_buttons,
    render as render_text,
)


class OpenAgent(loader.ModuleBase):
    name = "OpenAgent"
    version = "2.0.0"
    author = "@hairpin00"
    description: dict[str, str] = {
            "ru": "mini клиент LLM (OpenAI-совместимый API)\nSource: git@github.com:hairpin01/OpenAgent-old.git",
            "en": "mini LLM client (OpenAI compatible API\nSource: git@github.com:hairpin01/OpenAgent-old.git)",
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
        cfg.ConfigValue(
            "compact_mode",
            DEFAULT_COMPACT_MODE,
            description=lambda self: self.strings("cfg_compact_mode"),
            validator=cfg.Boolean(),
        ),
    )

    _http: aiohttp.ClientSession | None = None
    _active_requests: dict[str, dict[str, Any]] = {}
    _finished_requests: dict[str, dict[str, Any]] = {}
    _interactions: dict[str, dict[str, Any]]
    _models_cache: tuple[str, ...] = ()
    _tools: list[Tool] = []
    _provider: OpenAIProvider | None = None
    _context_store: ContextStore | None = None
    _profiles: ProfileStore | None = None
    _emoji_store: EmojiPackStore | None = None

    async def on_load(self) -> None:
        await super().on_load()

        self._inline_bot_id = (await self.subinline.bot.get_me()).id
        self._active_requests = {}
        self._finished_requests = {}
        self._interactions = {}
        self._models_cache = ()
        self._tools = load_tools(self.log)
        self._context_store = ContextStore(
            self.db, self.name.lower(), self.log, owner=self.kernel.ADMIN_ID
        )
        self.log.debug("OpenAgent tools loaded: %s", len(self._tools))

        # Named provider profiles (api_key, base_url, model, ...) live in the DB
        self._profiles = ProfileStore(self.db, self.name.lower(), self.log)
        await self._profiles.refresh()
        await self._migrate_profile_defaults()
        self._emoji_store = EmojiPackStore(self.db, self.name.lower(), self.log)
        await self._emoji_store.refresh()

        self.me = await self.client.get_me()
        if self.me.premium is False:
            for key, html_emoji in CUSTOM_EMOJI.items():
                CUSTOM_EMOJI[key] = tg_emoji_to_link(html_emoji)
                
        self.CUSTOM_EMOJI = CUSTOM_EMOJI
        # One shared session for all requests, closed in on_unload
        self._quick_settings_lock = asyncio.Lock()
        self._chat_lock = asyncio.Lock()
        await self._load_chats()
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
        for request_id in list(self._interactions):
            self._expire_interactions(request_id)
        self._tools = []
        self._provider = None
        self._context_store = None
        self._profiles = None
        self._emoji_store = None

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
        if field == "reasoning_summary":
            return REASONING_SUMMARIES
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
        images: list[ImageInput] | None = None,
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

        async def on_reasoning(fragment: str) -> None:
            # Keep enough context for headings split across streamed fragments.
            reasoning = str(state.get("reasoning_text") or "") + fragment
            state["reasoning_text"] = reasoning[-16384:]
            if reasoning:
                state["phase"] = "reasoning"

        tools = self._tools if self.config["use_tools"] else []
        can_manage = bool(tools) and state["user_id"] == self.kernel.ADMIN_ID
        if not can_manage:
            tools = [tool for tool in tools if tool.name != "manage_chat"]
        state["allow_attachments"] = can_manage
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
            kernel=self.kernel,
            module=self,
            inline_bot_id=self._inline_bot_id,
            provider=OpenAIProvider(
                self._http, profile, self.strings, self.log
            ),
            context_store=self._context_store if conversation is not None else None,
            manage_chat=self._manage_chat if can_manage else None,
            conversation=conversation,
            current_prompt=checkpoint.prompt if checkpoint else None,
            tools=tools,
            state=state,
        )
        if checkpoint is None:
            if self._emoji_store is not None:
                emoji_block = self._emoji_store.prompt_block()
                if emoji_block:
                    tool_context.add_system_prompt_module("custom-emoji", emoji_block)
            await run_system_prompt_hooks(tools, tool_context)
            archive_context: list[dict[str, Any]] = []
            if conversation is not None and self._context_store is not None:
                try:
                    archive_context = await self._context_store.relevant_archive(
                        chat_id, prompt, conversation.history
                    )
                except Exception as exc:
                    self.log.warning("OpenAgent archive retrieval failed: %s", exc)
            messages = build_messages(
                self.config["system_prompt"],
                self.config["tool_rules"],
                tools,
                conversation.history if conversation is not None else [],
                prompt,
                tool_context.system_prompt_modules,
                summary=conversation.summary if conversation is not None else "",
                archive_context=archive_context,
                prompt_content=attach_images(prompt, images or []) if images else None,
                allow_attachments=can_manage,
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
                on_stream=on_stream if state["stream_enabled"] else None,
                on_reasoning=on_reasoning,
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

    def _activate_interactions(self, state: dict[str, Any], event: typ.Event) -> None:
        request_id = state["request_id"]
        while sum(len(s["blocks"]) for s in self._interactions.values()) + len(state["blocks"]) > 256:
            self._expire_interactions(next(iter(self._interactions)))
        state["interaction_event"] = event
        state["interactions_live"] = True
        state["interaction_timer"] = asyncio.get_running_loop().call_later(
            HISTORY_NAV_TTL, self._expire_interactions, request_id
        )
        self._interactions[request_id] = state

    def _expire_interactions(self, request_id: str) -> None:
        state = self._interactions.pop(request_id, None)
        if state is not None:
            state["interactions_live"] = False
            state.pop("interaction_event", None)
            state.pop("interaction_timer").cancel()

    def _clear_interactions(self, history_key: str) -> None:
        for state in self._active_requests.values():
            if state["history_key"] == history_key:
                state["interactions_cleared"] = True
        for state in list(self._interactions.values()):
            if state["history_key"] == history_key:
                self._expire_interactions(state["request_id"])

    @staticmethod
    def _same_message(call: typ.InlineMessage, message: Any) -> bool:
        # Guest replies use InputBotInlineMessageID(64), not a chat-local id.
        target = message if isinstance(message, typ.InlineMessage) else typ.InlineMessage(message)
        inline_id = call.inline_message_id
        if inline_id is None:
            # Some MCUB versions expose Telethon's inline ID only on query.msg_id.
            query = getattr(call, "query", None)
            if query is not None:
                inline_id = typ.InlineMessage(query).inline_message_id
        if target.inline_message_id is not None or inline_id is not None:
            return target.inline_message_id == inline_id
        return (target.chat_id is not None and target.message_id is not None
                and target.chat_id == call.chat_id and target.message_id == call.message_id)

    async def on_form_input(self, event: typ.InlineMessage, text: str, data: tuple | dict | None = None) -> None:
        # Input updates the original message; UpdateBotInlineSend has no answer().
        if isinstance(data, dict):
            request_id = data.get("request_id")
            marker = data.get("marker")
            index = data.get("index")
            active = data.get("active")
            source_message = data.get("message")
        elif isinstance(data, tuple) and len(data) == 4:
            request_id, marker, index, active = data
            source_message = None
        else:
            return
        state = self._interactions.get(request_id) if isinstance(request_id, str) else None
        text = str(text or "").strip()
        if (not state or state.get("interacting") or state["history_key"] not in self._chats
                or event.user_id != state["user_id"] or not 1 <= len(text) <= 256
                or state.get("history") and state["history_pos"] != len(state["history"]) // 2 - 1):
            return
        block = next((b for b in state["blocks"] if b.marker == marker), None)
        if (not block or type(index) is not int or not 0 <= index < len(block.fields)
                or block.fields[index].kind != "input" or (index, active) not in block.buttons):
            return
        field = block.fields[index]
        if field.text == text:
            return
        state["interacting"] = True
        previous, field.text = field.text, text
        if source_message is not None:
            state["message"] = source_message
        try:
            await self._edit_interaction(state)
        except Exception as exc:
            field.text = previous
            self.log.warning("OpenAgent form input edit failed: %s", exc)
        finally:
            state["interacting"] = False

    async def _edit_interaction(self, state: dict[str, Any]) -> None:
        body = self._build_result_text(state, "done", state["last_result"]["text"], state["message"])
        await state["message"].edit_rich(body, files=state["rich_files"] or None)

    @loader.callback()
    async def on_interaction(self, call: typ.InlineMessage, data: tuple | None = None) -> None:
        if not isinstance(data, tuple) or len(data) != 4:
            return
        request_id, marker, index, active = data
        state = self._interactions.get(request_id) if isinstance(request_id, str) else None
        if (not state or state.get("interacting")
                or call.sender_id != state["user_id"] or state["history_key"] not in self._chats
                or not self._same_message(call, state["message"])
                or state.get("history") and state["history_pos"] != len(state["history"]) // 2 - 1):
            await call.answer(self.strings("interactive_expired"))
            return
        block = next((item for item in state["blocks"] if item.marker == marker), None)
        if (block is None or type(index) is not int or type(active) not in (int, bool)
                or (index, active) not in block.buttons
                or (block.fields and index >= 0 and (block.fields[index].kind == "input"
                    or active != block.fields[index].position))
                or (block.kind == "pagination" and index != block.position + (1 if active else -1))
                or (block.kind == "checklist" and index >= 0 and active != (index in block.selected))):
            await call.answer(self.strings("interactive_expired"))
            return
        # Claim before the first await: a second tap cannot submit the same turn.
        state["interacting"] = True
        try:
            if block.pages or (block.kind in ("checklist", "form") and index >= 0):
                if block.pages and block.position == index:
                    await call.answer()
                    return
                previous = block.position, block.selected.copy()
                if block.fields:
                    field = block.fields[index]
                    field.position = (field.position + 1) % (len(field.options) or 2)
                elif block.pages:
                    block.position = index
                else:
                    block.selected.symmetric_difference_update({index})
                try:
                    last = state["last_result"]
                    body = self._build_result_text(state, "done", last["text"], state["message"])
                    await state["message"].edit_rich(body, files=state["rich_files"] or None)
                except Exception as exc:
                    if block.fields:
                        block.fields[index].position = int(active)
                    block.position, block.selected = previous
                    self.log.warning("OpenAgent interaction edit failed: %s", exc)
                    await call.answer(self.strings("interactive_failed"))
                    return
                await call.answer()
                return

            selected = sorted(block.selected) if block.kind == "checklist" else [index]
            if not selected:
                await call.answer(self.strings("interactive_empty"))
                return
            if block.fields:
                if any(field.kind == "input" and not field.text for field in block.fields):
                    await call.answer(self.strings("form_required"))
                    return
                answer = json.dumps({key: field.answer() for key, field in zip(block.values, block.fields)},
                                    ensure_ascii=False)
            else:
                answer = ", ".join(block.labels[i] if block.labels[i] == block.values[i]
                                   else f"{block.labels[i]} ({block.values[i]})" for i in selected)
            prompt = self.strings("interactive_reply", question=block.title, answer=answer)
            await call.answer()
            if not state["interactions_live"]:
                return
            event = state["interaction_event"]
            self._expire_interactions(request_id)
            state["replaced"] = True
            # Bypass guest command/flag parsing: labels are answers, not commands.
            await self._run_request(event, prompt, state["reasoning_mode"], continuation=state)
        finally:
            state["interacting"] = False

    async def _prepare_attachments(
        self, state: dict[str, Any], text: str, directory: Path | None = None
    ) -> list[tuple[Path, str, int]]:
        if not has_components(text):
            return []
        uploaded = []
        attachments: dict[Attachment, str] = {}
        blocks: list[Block] = []
        body = render_body(text, MAX_REPLY_CHARS, attachments=attachments, blocks=blocks)
        files = []
        for index, (item, media_id) in enumerate(attachments.items()):
            tag = item.markup(media_id)
            if tag not in body:
                continue  # Trimmed out of the visible answer.
            name = item.filename(media_id)[:240]
            try:
                allow_local = bool(state.get("allow_attachments") and self.config["use_tools"])
                source = await asyncio.to_thread(item.prepare, media_id, allow_local)
                staged = None
                if directory is not None:
                    try:
                        staged = await asyncio.to_thread(stage_file, source, directory, index)
                        source = staged[0]
                    except OSError as exc:
                        self.log.warning("OpenAgent attachment staging failed: %s", exc)
                files.append(await self.subinline._upload_source_as_rich_file(
                    media_id, source, item.media_type
                ))
                if staged:
                    uploaded.append(staged)
            except Exception as exc:
                self.log.warning("OpenAgent attachment upload failed: %s", exc)
                error = self.strings("err_attachment", name=name)
                body = body.replace(tag, f"<p>{html.escape(error)}</p>")
        if blocks:
            state["blocks"] = blocks
        state["attached_body"] = body
        state["rich_files"] = files
        return uploaded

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
        last_content: tuple[str, str] | None = None
        last_edit = 0.0
        while True:
            streaming = bool(
                state.get("stream_text") or state.get("reasoning_text")
            )
            interval = STREAM_UPDATE_INTERVAL if streaming else PROGRESS_UPDATE_INTERVAL
            timeout = interval if state["ui_alive"] else None
            done, _ = await asyncio.wait({task}, timeout=timeout)
            if done:
                return task.result()

            if streaming:
                # Nothing new in the answer: the header timer alone can wait
                # for the normal (slower) refresh
                content = (
                    state.get("stream_text") or "",
                    state.get("reasoning_text") or "",
                )
                now = time.perf_counter()
                if content == last_content and now - last_edit < PROGRESS_UPDATE_INTERVAL:
                    continue
                last_content, last_edit = content, now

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
        chat_id = self._active_chat
        if chat_id is None:
            return self._build_notice_text(
                self.strings("err_context_no_chat"),
                style="danger",
                label=self.strings("status_error"),
            )
        removed = await self._context_store.clear(chat_id)
        self._clear_interactions(chat_id)
        text = (
            self.strings("context_cleared", count=removed)
            if removed
            else self.strings("context_empty")
        )
        return self._build_notice_text(text)

    @loader.callback()
    async def on_cancel_request(self, call: typ.InlineMessage, data=None) -> None:
        state = self._active_requests.get(data) if data else None
        if state is None or state["task"].done():
            await call.answer(self.strings("already_finished"))
            return
        state["cancelled"] = True
        state["task"].cancel()
        await call.answer(self.strings("cancelling"))

    @loader.callback()
    async def on_model_picker_toggle(self, call: typ.InlineMessage, data=None) -> None:
        """Toggle the model picker plate under the status header."""
        state = self._request_state(data)
        if state is None:
            return
        state["model_picker_open"] = not bool(state.get("model_picker_open"))
        await self._rerender_request(state)

    @loader.callback()
    async def on_model_pick(self, call: typ.InlineMessage, data=None) -> None:
        """Apply one of the profile models and close the picker plate."""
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
        if not data:
            return

        state, from_history = data
        if state.get('history_key', CHAT_ID) not in self._chats:
            await call.answer(self.strings('chat_deleted'))
            return
        prompt = self._repeat_prompt(state, bool(from_history))
        if not prompt:
            await call.answer(self.strings("repeat_empty"))
            return

        if state.get("replaced") or state.get("interacting"):
            await call.answer(self.strings("interactive_expired"))
            return
        self._expire_interactions(state["request_id"])
        state["replaced"] = True
        await call.answer()
        # Re-run through the normal guest flow, editing the same message
        mode = state.get("reasoning_mode") if not from_history else None
        call.guest_args = f"--{mode} {prompt}" if mode in ("direct", "deep") else prompt
        call.reply_rich = call.edit_rich
        call.reply = call.edit
        try:
            call.agent_history_key = state.get("history_key", self._active_chat)
            if not from_history and state.get("checkpoint") is not None:
                await self._run_request(call, prompt, mode, retry=state)
            else:
                await self.guest_cmd_agent(call)
        except Exception as exc:
            await self.kernel.handle_error(
                exc, message="OpenAgent repeat request failed"
            )

    async def _build_history_text(self, state: dict[str, Any]) -> str:
        """Render the exchange at ``state['history_pos']`` (latest uses live result)."""
        history = state["history"]
        pos = state["history_pos"]
        total = len(history) // 2
        last = state.get("last_result")
        if pos == total - 1 and last is not None:
            state.pop("history_rich_files", None)
            return self._build_result_text(
                state, last["kind"], last["text"], last["message"]
            )

        prompt = history[2 * pos]["content"]
        answer = history[2 * pos + 1]["content"]
        body, files, blocks = await self._render_archived_body(
            state, prompt, answer
        )
        state["history_rich_files"] = files
        return render_text(
            self,
            "history",
            RenderContext(
                kind="done",
                text=answer,
                state=state,
                extra={
                    "prompt": prompt,
                    "pos": pos,
                    "total": total,
                    "attached_body": body,
                    "blocks": blocks,
                },
            ),
        )

    async def _render_archived_body(
        self, state: dict[str, Any], prompt: str, answer: str
    ) -> tuple[str, list[Any], list[Block]]:
        """Render archived component markup and re-upload its stored attachments."""
        chat_id = state.get("history_key", CHAT_ID)
        archive = self._context_store.archive
        archived = await archive.files_for_exchange(chat_id, prompt, answer)
        paths: dict[str, list[Path]] = {}
        for name, digest, _ in archived:
            paths.setdefault(name, []).append(archive.attachment_path(digest))

        pattern = re.compile(
            r"(<(?:attached-file|attached-photo|attached-music|attached-video|"
            r"attached-voice)\b[^>]*\bsrc\s*=\s*)(['\"])(.*?)\2",
            re.IGNORECASE,
        )

        def restore_source(match: re.Match[str]) -> str:
            name = Path(html.unescape(match.group(3))).name
            candidates = paths.get(name)
            if not candidates:
                return f"📎 {html.escape(name)}"
            path = candidates.pop(0)
            return f"{match.group(1)}{match.group(2)}{html.escape(str(path), quote=True)}{match.group(2)}"

        source = pattern.sub(restore_source, answer)
        attachments: dict[Attachment, str] = {}
        blocks: list[Block] = []
        body = render_body(
            source, MAX_REPLY_CHARS, attachments=attachments, blocks=blocks,
            svg_status=self.strings("writing_svg"),
        )
        files: list[Any] = []
        for item, media_id in attachments.items():
            try:
                local = item.prepare(media_id, allow_local=True)
                files.append(await self.subinline._upload_source_as_rich_file(
                    media_id, local, item.media_type
                ))
            except Exception as exc:
                self.log.warning(
                    "OpenAgent archived attachment restore failed: %s", exc
                )
                body = body.replace(
                    item.markup(media_id), f"📎 {html.escape(item.filename())}"
                )
        return body, files, blocks

    @loader.callback()
    async def on_history_scroll(self, call: typ.InlineMessage, data=None) -> None:
        """Back / Next through the saved exchanges, editing the message in place."""
        if not data:
            return

        state, step = data
        if state.get("replaced") or state.get("interacting"):
            await call.answer(self.strings("interactive_expired"))
            return
        if state.get('history_key', CHAT_ID) not in self._chats:
            await call.answer(self.strings('chat_deleted'))
            return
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
        text = await self._build_history_text(state)
        await self._edit_rich(
            call, text,
            files=(state.get("rich_files") if pos == total - 1
                   else state.get("history_rich_files")),
        )

    @loader.callback()
    async def on_change_model(self, call: typ.InlineMessage, data=None) -> None:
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

    async def _load_chats(self) -> None:
        saved = await self._context_store.initialize(CHAT_ID)
        self._chats = {CHAT_ID: CHAT_ID, **saved.get("chats", {})}
        active = saved.get("active")
        self._active_chat = active if active in self._chats else CHAT_ID

    async def _select_chat(self, key: str, name: str = "") -> None:
        async with self._chat_lock:
            chats = self._chats.copy()
            if name:
                existing = next((k for k, v in chats.items() if v.casefold() == name.casefold()), None)
                if existing is None:
                    chats[key] = name
                else:
                    key = existing
            if key not in chats:
                return
            await self._context_store.archive.save("history_chats", {"chats": chats, "active": key})
            self._chats, self._active_chat = chats, key

    async def _delete_chat(self, key: str) -> bool:
        async with self._chat_lock:
            if key == CHAT_ID or key not in self._chats:
                return False
            chats = self._chats.copy()
            del chats[key]
            active = CHAT_ID if key == self._active_chat else self._active_chat
            await self._context_store.delete_chat(key, {'chats': chats, 'active': active})
            self._chats, self._active_chat = chats, active
            self._clear_interactions(key)
            return True

    async def _manage_chat(self, action: str, name: str) -> str:
        if action == 'current':
            return self._chats[self._active_chat]
        name = ' '.join(name.split())
        if not name or len(name) > 48 or any(c in name for c in '<>&'):
            return 'Error: invalid chat name.'
        key = next((k for k, v in self._chats.items() if v.casefold() == name.casefold()), None)
        if action == 'create':
            if key is not None:
                return 'Error: chat already exists.'
            await self._select_chat('chat_' + uuid.uuid4().hex, name)
            return f'Created and selected: {name}'
        if action == 'delete' and key is not None and await self._delete_chat(key):
            return f'Deleted: {name}'
        return 'Error: chat not found or protected.'

    @loader.callback()
    async def on_chat_delete(self, call: typ.InlineMessage, data: dict[str, Any] | None = None) -> None:
        if not data:
            return
        menu, key = data['menu'], data['key']
        pending = menu.pop('delete_key', None)
        if data.get('confirm'):
            if key == pending:
                await self._delete_chat(key)
        elif key in self._chats and key != CHAT_ID:
            menu['delete_key'] = key
        await call.answer()
        await call.edit_rich(self._chat_menu(menu))

    def _chat_menu(self, menu: dict[str, Any]) -> str:
        return render_text(self, "chat_menu", RenderContext(extra={"menu": menu}))

    @loader.callback()
    async def on_chat_select(self, call: typ.InlineMessage, data: dict[str, Any] | None = None) -> None:
        if not data:
            return
        data['menu'].pop('delete_key', None)
        await self._select_chat(data["key"])
        await call.answer()
        await call.edit_rich(self._chat_menu(data["menu"]))

    async def on_chat_create(self, call: typ.InlineMessage, text: str, data: dict[str, Any] | None = None) -> None:
        if not data:
            return
        await self._manage_chat('create', text)
        menu = data["menu"]
        menu.pop('delete_key', None)
        await self._edit_rich(menu["message"], self._chat_menu(menu))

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
        payload = data or {}
        menu = payload.get("menu") or {}
        menu["reveal"] = not bool(menu.get("reveal"))
        await call.answer()
        await self._edit_rich(call, self._build_profile_menu_text(menu))

    async def on_profile_edit(self, call: typ.InlineMessage, text, data=None) -> None:
        """Set one profile field from the value typed into an input button."""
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

    async def _handle_history_subcommand(self, event: typ.Event, target: str) -> None:
        if self._is_admin(event) or event.message.sender_id == self.kernel.ADMIN_ID:
            menu = {"message": None}
            menu["message"] = await event.reply_rich(self._chat_menu(menu))
            await self._edit_rich(menu["message"], self._chat_menu(menu))

    async def _compress_context(self, chat_id: str, keep_last: int = 2) -> int:
        previous = await self._context_store.snapshot(chat_id, strict=True)
        turns = len(previous.history) // 2
        drop = max(0, turns - keep_last)
        if not drop:
            return 0
        cut = drop * 2
        provider = OpenAIProvider(self._http, self._profiles.active_profile()[1], self.strings, self.log)
        record = json.dumps({
            "previous_summary": previous.summary,
            "removed_dialogue": history_to_messages(previous.history[:cut]),
        }, ensure_ascii=False)
        result, _ = await provider.snapshot().chat([
            {"role": "system", "content": _SUMMARY_SYSTEM_PROMPT},
            {"role": "user", "content": record},
        ], [])
        summary = result.get("content")
        if not isinstance(summary, str) or not summary.strip() or result.get("finish_reason") in ("length", "content_filter"):
            raise ValueError("Summary model returned an empty or incomplete summary.")
        updated = Conversation(
            previous.history[cut:], summary.strip(), previous.summary_pairs + drop
        )
        await self._context_store.replace(chat_id, previous, updated)
        return drop

    @loader.callback()
    async def on_context_action(self, call: typ.InlineMessage, data=None) -> None:
        if not isinstance(data, tuple) or len(data) != 2:
            return
        menu, action = data
        chat_id = menu.get("chat_id")
        if not isinstance(chat_id, str) or chat_id not in self._chats:
            await call.answer(self.strings("chat_deleted"), alert=True)
            return
        try:
            if action == "summary":
                changed = await self._compress_context(chat_id)
                notice = self.strings("context_compressed") if changed else self.strings("context_empty")
            elif action == "remove_tools":
                previous = await self._context_store.snapshot(chat_id, strict=True)
                count = sum(len(item.get("tools") or []) for item in previous.history if item.get("role") == "assistant")
                updated_history = [
                    {key: value for key, value in item.items() if key != "tools"}
                    if item.get("role") == "assistant" else item
                    for item in previous.history
                ]
                if count:
                    await self._context_store.replace(
                        chat_id,
                        previous,
                        Conversation(updated_history, previous.summary, previous.summary_pairs),
                    )
                notice = self.strings("context_tools_removed")
            else:
                await call.answer()
                return
        except Exception as exc:
            self.log.warning("OpenAgent context action failed: %s", exc)
            await call.answer(str(exc)[:180], alert=True)
            return
        await call.answer(notice)
        await self._edit_rich(call, await self._build_context_menu(menu))

    async def _handle_context_subcommand(self, event: typ.Event, target: str) -> None:
        if event.message.sender_id != self.kernel.ADMIN_ID:
            return
        chat_id = self._active_chat
        if chat_id is None:
            await event.reply_rich(self._build_notice_text(self.strings("err_context_no_chat")))
            return
        menu: dict[str, Any] = {"message": None, "chat_id": chat_id}
        menu["message"] = await event.reply_rich(await self._build_context_menu(menu))
        await self._edit_rich(menu["message"], await self._build_context_menu(menu))

    async def _build_context_menu(self, menu: dict[str, Any]) -> str:
        conversation = await self._context_store.snapshot(menu["chat_id"])
        history = conversation.history
        summary_chars = len(conversation.summary)
        tool_records = [
            tool for item in history
            if item.get("role") == "assistant" and isinstance(item.get("tools"), list)
            for tool in item["tools"] if isinstance(tool, dict)
        ]
        tool_chars = sum(len(str(tool.get("output") or "")) for tool in tool_records)
        prompt_chars = sum(
            len(str(item.get("content") or ""))
            for item in history if item.get("role") == "user"
        )
        answer_chars = sum(
            len(str(item.get("content") or ""))
            for item in history if item.get("role") == "assistant"
        )
        system_chars = len(str(self.config.get("system_prompt") or ""))
        schema_chars = sum(
            len(tool.description) + len(json.dumps(tool.parameters, ensure_ascii=False))
            for tool in self._tools if self.config.get("use_tools")
        )
        estimate = max(1, (summary_chars + prompt_chars + answer_chars + tool_chars + system_chars + schema_chars) // 4)
        window = int(self.config.get("context_window") or 0)
        archive_total = await self._context_store.archive_count(menu["chat_id"])
        history_pairs = len(history) // 2
        archive_count = max(
            0, archive_total - history_pairs - conversation.summary_pairs
        )
        menu.update({
            "summary_chars": summary_chars,
            "tool_chars": tool_chars,
            "history": history,
            "summary": conversation.summary,
            "context_size": int(self.config.get("context_size") or 0),
            "history_pairs": history_pairs,
            "archive_count": archive_count,
            "estimate": estimate,
            "window": window,
            "message_parts": {
                "summary": summary_chars // 4,
                "user": prompt_chars // 4,
                "assistant": answer_chars // 4,
                "tools": tool_chars // 4,
                "system": system_chars // 4,
                "schemas": schema_chars // 4,
            },
        })
        return render_text(self, "context_menu", RenderContext(extra={"menu": menu}))

    def _emoji_menu_text(
        self, notice: str = "", *, error: bool = False,
        message: Any = None, event: Any = None,
    ) -> str:
        return render_text(
            self,
            "emoji_menu",
            RenderContext(extra={
                "notice": notice, "notice_error": error,
                "message": message, "event": event,
            }),
        )

    async def _reply_emoji_menu(
        self, event: typ.Event, notice: str = "", *, error: bool = False
    ) -> None:
        message = await event.reply_rich(self._emoji_menu_text(notice, error=error))
        await self._edit_rich(
            message,
            self._emoji_menu_text(notice, error=error, message=message, event=event),
        )

    def _emoji_error_text(self, exc: EmojiPackError) -> str:
        messages = {
            "invalid": "emoji_invalid",
            "missing": "emoji_missing",
            "limit": "emoji_limit",
            "empty": "emoji_empty_pack",
            "save": "emoji_save_failed",
        }
        key = messages.get(exc.code, "emoji_fetch_failed")
        values = {"error": str(exc.detail or "")[:200]}
        return self.strings(key, **values)

    async def _handle_emoji_subcommand(self, event: typ.Event, target: str) -> None:
        if event.message.sender_id != self.kernel.ADMIN_ID or self._emoji_store is None:
            return

        target = target.strip()
        if not target:
            await self._reply_emoji_menu(event)
            return

        action, _, value = target.partition(" ")
        action = action.casefold()
        value = value.strip()
        try:
            if action == "refresh":
                if value:
                    await self._emoji_store.refresh_pack(self.client, value)
                else:
                    for pack in self._emoji_store.packs():
                        await self._emoji_store.refresh_pack(
                            self.client, pack["short_name"]
                        )
                notice = self.strings("emoji_refreshed")
            elif action in {"del", "delete", "remove"}:
                if not value or not await self._emoji_store.remove(value):
                    raise EmojiPackError("missing")
                notice = self.strings("emoji_removed")
            elif action == "clear":
                await self._emoji_store.clear()
                notice = self.strings("emoji_cleared")
            else:
                pack_target = value if action == "add" and value else target
                await self._emoji_store.add(self.client, pack_target)
                notice = self.strings("emoji_added")
        except EmojiPackError as exc:
            await self._reply_emoji_menu(
                event, self._emoji_error_text(exc), error=True
            )
            return

        await self._reply_emoji_menu(event, notice)

    @loader.callback()
    async def on_emoji_add(self, call: typ.InlineMessage, text: str, data=None) -> None:
        if (self._emoji_store is None or not isinstance(data, dict)):
            return
        message = data.get("message")
        if message is None:
            return
        try:
            await self._emoji_store.add(self.client, str(text or "").strip())
        except EmojiPackError as exc:
            await self._edit_rich(
                message,
                self._emoji_menu_text(
                    self._emoji_error_text(exc), error=True,
                    message=message, event=data.get("event"),
                ),
            )
            return
        await self._edit_rich(
            message,
            self._emoji_menu_text(
                self.strings("emoji_added"), message=message, event=data.get("event")
            ),
        )

    @loader.callback()
    async def on_emoji_refresh(self, call: typ.InlineMessage, data=None) -> None:
        if self._emoji_store is None or not data:
            return
        try:
            await self._emoji_store.refresh_pack(self.client, str(data))
        except EmojiPackError as exc:
            await call.answer(self._emoji_error_text(exc), alert=True)
            return
        await call.answer(self.strings("emoji_refreshed"))
        await self._edit_rich(call, self._emoji_menu_text())

    @loader.callback()
    async def on_emoji_remove(self, call: typ.InlineMessage, data=None) -> None:
        if self._emoji_store is None or not data:
            return
        try:
            if not await self._emoji_store.remove(str(data)):
                raise EmojiPackError("missing")
        except EmojiPackError as exc:
            await call.answer(self._emoji_error_text(exc), alert=True)
            return
        await call.answer(self.strings("emoji_removed"))
        await self._edit_rich(call, self._emoji_menu_text())

    @loader.callback()
    async def on_emoji_clear(self, call: typ.InlineMessage, data=None) -> None:
        if self._emoji_store is None:
            return
        await self._emoji_store.clear()
        await call.answer(self.strings("emoji_cleared"))
        await self._edit_rich(call, self._emoji_menu_text())

    async def _handle_models_subcommand(self, event: typ.Event, target: str) -> None:
        await event.reply_rich(await self._build_models_text())

    async def _handle_reset_subcommand(self, event: typ.Event, target: str) -> None:
        await event.reply_rich(await self._handle_context_reset(event))

    async def _handle_usage_subcommand(self, event: typ.Event, target: str) -> None:
        await event.reply_rich(self._build_usage_text())

    async def _handle_set_prompt_subcommand(self, event: typ.Event, target: str) -> None:
        if event.message.sender_id != self.kernel.ADMIN_ID:
            return
        add = False
        if target == "--add":
            add = True
            target = ""
        elif target.startswith("--add "):
            add = True
            target = target[6:].strip()

        source = event.message if event.message.document else await resolve_reply_message(event, None)
        content = target
        if source is not None and source.document:
            try:
                content = (await source.download_media(bytes)).decode("utf-8", errors="replace")
            except Exception as exc:
                self.log.warning("OpenAgent failed to read system prompt file: %s", exc)
                await event.reply_rich(self._session_notice("set_prompt_failed", error=True))
                return
        if not content.strip():
            current = str(self.config.get("system_prompt") or "")
            await event.reply_rich(self._build_notice_text(
                self.strings("set_prompt_current", prompt=html.escape(current[:3000]) or "(empty)"),
                label=self.strings("cfg_system_prompt"),
            ))
            return

        previous = str(self.config.get("system_prompt") or "")
        updated = f"{previous.rstrip()}\n\n{content.strip()}" if add and previous.strip() else content.strip()
        self.config["system_prompt"] = updated
        try:
            await self.kernel.save_module_config(self.name, self.config.to_dict())
        except Exception as exc:
            self.config["system_prompt"] = previous
            self.log.warning("OpenAgent system prompt save failed: %s", exc)
            await event.reply_rich(self._session_notice("set_prompt_failed", error=True))
            return
        await event.reply_rich(self._session_notice("set_prompt_added" if add else "set_prompt_saved"))

    def _session_notice(self, key: str, *, error: bool = False, **values: Any) -> str:
        return self._build_notice_text(
            self.strings(key, **values),
            style="danger" if error else "success",
            label=self.strings("status_error" if error else "status_done"),
        )

    async def _open_session_transfer(self, event: typ.Event, target: str, mode: str) -> None:
        if event.message.sender_id != self.kernel.ADMIN_ID:
            return
        key = self._active_chat
        if target:
            key = next((k for k, name in self._chats.items()
                        if name.casefold() == target.casefold()), "")
            if not key:
                await event.reply_rich(self._session_notice("session_missing", error=True))
                return
        if not self._chats.get(key):
            await event.reply_rich(self._session_notice("session_missing", error=True))
            return
        menu = {
            "mode": mode, "key": key, "expires": time.monotonic() + HISTORY_NAV_TTL,
            "document": None, "done": False, "page": 0,
        }
        if mode == "import":
            # Unlike prompt replies, imports may intentionally use our own export.
            message = event.message if event.message.document else await resolve_reply_message(event, None)
            document = message.document if message is not None else None
            if document is None or not 0 < document.size <= MAX_SESSION_BYTES:
                await event.reply_rich(self._session_notice("session_need_file", error=True))
                return
            menu["document"] = message
        keys = list(self._chats)
        if key in keys:
            menu["page"] = keys.index(key) // SESSION_PICKER_PAGE_SIZE
        await event.reply_rich(self._session_transfer_menu(menu))

    def _session_transfer_menu(self, menu: dict[str, Any]) -> str:
        return render_text(self, "session_transfer", RenderContext(extra={"menu": menu}))

    async def _handle_export_subcommand(self, event: typ.Event, target: str) -> None:
        await self._open_session_transfer(event, target, "export")

    async def _handle_import_subcommand(self, event: typ.Event, target: str) -> None:
        await self._open_session_transfer(event, target, "import")

    @loader.callback()
    async def on_session_transfer(self, call: typ.InlineMessage, data: dict[str, Any] | None = None) -> None:
        if not data:
            return
        menu = data["menu"]
        if menu["done"] or time.monotonic() >= menu["expires"]:
            await call.answer(self.strings("session_expired"))
            return
        action = data["action"]
        if action == "select" or action == "page":
            if action == "select":
                if data["key"] not in self._chats:
                    await call.answer(self.strings("session_missing"))
                    return
                menu["key"] = data["key"]
            else:
                menu["page"] = data["page"]
            await call.answer()
            await call.edit_rich(self._session_transfer_menu(menu))
            return
        key = menu["key"]
        if action == "apply" and data["key"] != key:
            await call.answer()
            await call.edit_rich(self._session_transfer_menu(menu))
            return
        menu["done"] = True
        await call.answer()
        if action == "cancel":
            await call.edit_rich(self._session_notice("session_cancelled"))
            return
        try:
            if menu["mode"] == "export":
                await self._export_session(call, key)
            else:
                await self._import_session(call, key, menu["document"])
        except Exception as exc:
            self.log.warning("OpenAgent session %s failed: %s", menu["mode"], type(exc).__name__)
            await call.edit_rich(self._session_notice("session_failed", error=True))

    async def _export_session(self, call: typ.InlineMessage, key: str) -> None:
        async with self._chat_lock:
            name = self._chats.get(key)
            if name is not None:
                payload = await asyncio.to_thread(self._context_store.archive.export_session, key)
        if name is None:
            await self._edit_rich(call, self._session_notice("session_missing", error=True))
            return
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "openagent-session.json"
            await asyncio.to_thread(path.write_bytes, await asyncio.to_thread(encode_session, payload))
            attachment = await self.subinline._upload_source_as_rich_file("session", path, "document")
        body = self._session_notice("session_exported", name=name)
        await call.edit_rich(
            body + '\n<tg-document src="tg://document?id=session"></tg-document>',
            files=[attachment], fallback=False,
        )

    async def _import_session(self, call: typ.InlineMessage, key: str, document: typ.Message) -> None:
        payload = await asyncio.to_thread(decode_session, await document.download_media(bytes))
        async with self._chat_lock:
            name = self._chats.get(key)
            if name is not None:
                await self._context_store.import_session(key, payload)
                self._clear_interactions(key)
        notice = (self._session_notice("session_imported", name=name) if name is not None
                  else self._session_notice("session_missing", error=True))
        await self._edit_rich(call, notice)

    async def _dispatch_subcommand(self, event: typ.Event, raw: str, *, before_media: bool) -> bool:
        command, _, target = raw.partition(" ")
        # Transfer owns its attachment; other commands keep the existing
        # reply-media precedence except for the history menu.
        if before_media:
            exact = {
                "history": self._handle_history_subcommand,
                "context": self._handle_context_subcommand,
            }
            with_target = {
                "set-prompt": self._handle_set_prompt_subcommand,
                "emoji": self._handle_emoji_subcommand,
                "nemoji": self._handle_emoji_subcommand,
            }
            handler = exact.get(raw.lower()) or with_target.get(command.lower())
            if handler is not None:
                await handler(event, target.strip())
                return True
            with_target = {
                "export": self._handle_export_subcommand,
                "import": self._handle_import_subcommand,
                "emoji": self._handle_emoji_subcommand,
                "nemoji": self._handle_emoji_subcommand,
            }
            handler = exact.get(raw.lower()) or with_target.get(command.lower())
        else:
            exact = {"": self._handle_usage_subcommand, MODELS_ARG: self._handle_models_subcommand}
            with_target = {PROFILE_ARG: self._handle_profile_subcommand}
            aliases = dict.fromkeys(CONTEXT_RESET_ARGS, self._handle_reset_subcommand)
            handler = exact.get(raw) or with_target.get(command) or aliases.get(raw.lower())
        if handler is None:
            return False
        await handler(event, target.strip())
        return True

    @loader.guest_command(
        "agent",
        doc_ru="[--deep | --direct] <запрос> | models | history | context | reset | profile [имя] | emoji [ссылка|refresh|del|clear] | set-prompt [--add] <текст/файл> | export [сессия] | import [сессия]",
        doc_en="[--deep | --direct] <prompt> | models | history | context | reset | profile [name] | emoji [link|refresh|del|clear] | set-prompt [--add] <text/file> | export [session] | import [session]",
    )
    async def guest_cmd_agent(self, event: typ.Event) -> None:
        raw = (event.guest_args or "").strip()
        reasoning_mode = str(self.config["reasoning_mode"])
        flag, _, remainder = raw.partition(" ")
        if flag in ("--deep", "--direct"):
            reasoning_mode = flag[2:]
            raw = remainder.lstrip()
        if await self._dispatch_subcommand(event, raw, before_media=True):
            return
        msg = await resolve_reply_message(event, self._inline_bot_id)

        file_text_parts: list[str] = []
        images: list[ImageInput] = []
        if msg is not None:
            image_mime = image_mime_type(msg)
            if image_mime:
                try:
                    images.append(prepare_image(await msg.download_media(bytes), image_mime))
                    file_text_parts.append(f"\n\n[Attached image: {image_mime}]")
                except Exception as exc:
                    file_text_parts.append(f"\n\n[Attached image - could not read: {exc}]")
            # Handle document (file)
            elif getattr(msg, "document", None):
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
                            f"\n\n--- Attached file: {name} ({len(content)} chars) ---\n{'Use tool: get_reply_media. limit chars: 1000 in prompt' if len(content) >= 1000 else content}\n--- End of {name} ---"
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

        if not file_text_parts and await self._dispatch_subcommand(event, raw, before_media=False):
            return

        raw = f"[command sender: event.message.id({event.message.id}), event.message.chat_id({event.message.chat_id}) event.message.sender_id({event.message.sender_id})]: {await sender_label(event.message)}\n{raw}"
        reply_text = msg.html_text if msg is not None else None
        if msg is not None and (reply_text or file_text_parts):
            raw += f"\n[reply context: event.id({msg.id}), event.chat_id({msg.chat_id}) event.sender_id({msg.sender_id})]:\n[reply sender]: {await sender_label(msg)}"
            if reply_text:
                raw += f"\n{reply_text}"
            raw += "".join(file_text_parts)

        await self._run_request(event, raw, reasoning_mode, images=images)

    async def _run_request(
        self,
        event: typ.Event | typ.InlineMessage,
        raw: str,
        reasoning_mode: str,
        *,
        retry: dict[str, Any] | None = None,
        images: list[ImageInput] | None = None,
        continuation: dict[str, Any] | None = None,
    ) -> None:
        start = time.perf_counter()
        request_id = uuid.uuid4().hex
        agent_timeout = int(self.config["agent_timeout"])
        ttl = agent_timeout + 60
        profile_name, profile = self._profiles.active_profile()
        profile_snapshot = dict(profile)
        chat_id = (continuation["history_key"] if continuation is not None
                   else getattr(event, "agent_history_key", self._active_chat))
        context_enabled = chat_id is not None and bool(self.config["context_enabled"])
        state: dict[str, Any] = {
            "history_key": chat_id,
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
            "reasoning_text": "",
            "context_window": int(self.config.get("context_window") or 0),
            "user_id": (retry["user_id"] if retry else continuation["user_id"] if continuation
                        else event.sender_id if isinstance(event, typ.InlineMessage) else event.message.sender_id),
            "images": images if images is not None else (retry or {}).get("images") or [],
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
            prepare_request_buttons(self, state, request_id, ttl)

            progress = self._build_progress_text(state)
            if continuation is None:
                message = await event.reply_rich(progress)
            else:
                # Guest queries can only be answered once. Keep the original event for tools.
                message = continuation["message"]
                await message.edit_rich(progress)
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
                archive_total = await self._context_store.archive_count(chat_id)
                state["archive_count"] = max(
                    0,
                    archive_total - len(history) // 2 - conversation.summary_pairs,
                )
                # Snapshot for the pager: errors can still scroll back
                state["history"] = history
                state["history_pos"] = max(len(history) // 2 - 1, 0)
            task = asyncio.create_task(
                self._chat_with_tools(
                    raw, conversation, state, message, tool_event, chat_id,
                    profile_snapshot, checkpoint=checkpoint,
                    images=state.get("images"),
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
            staging = None
            try:
                if context_enabled and has_attachments(text):
                    try:
                        staging = await asyncio.to_thread(tempfile.TemporaryDirectory, dir=Path.home() / '.openagent')
                    except OSError as exc:
                        self.log.warning('OpenAgent attachment staging unavailable: %s', exc)
                uploaded = await self._prepare_attachments(state, text, Path(staging.name) if staging else None)
                if context_enabled:
                    state["context_count"] = await self._context_store.append(
                        chat_id, state["prompt"], text, state.get("exchange_tools") or None,
                        limit_turns=context_size, files=uploaded,
                    )
                    archive_total = await self._context_store.archive_count(chat_id)
                    window = int(state.get("context_window") or 0)
                    current = await self._context_store.snapshot(chat_id)
                    estimated = (
                        len(current.summary)
                        + sum(len(str(item.get("content") or "")) for item in current.history)
                        + sum(
                            len(str(tool.get("output") or ""))
                            for item in current.history
                            if item.get("role") == "assistant"
                            for tool in item.get("tools", [])
                            if isinstance(tool, dict)
                        )
                    ) // 4
                    if window > 0 and estimated >= int(window * 0.9):
                        try:
                            await self._compress_context(str(chat_id), keep_last=2)
                            state["auto_compressed"] = True
                        except Exception as exc:
                            self.log.warning("OpenAgent automatic context compression failed: %s", exc)
                    current = await self._context_store.snapshot(chat_id)
                    state["context_count"] = len(current.history) // 2
                    state["archive_count"] = max(
                        0,
                        archive_total - state["context_count"] - current.summary_pairs,
                    )
            finally:
                if staging is not None:
                    await asyncio.to_thread(staging.cleanup)
            if context_enabled:
                # Snapshot for the history pager: stable even if later requests
                # append to the stored context
                state["history"] = await self._context_store.load(
                    chat_id, limit_turns=context_size
                )
                state["history_pos"] = len(state["history"]) // 2 - 1

            if state.get("blocks") and not state.get("interactions_cleared"):
                self._activate_interactions(state, tool_event)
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
