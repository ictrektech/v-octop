# v-Octop on VOS

v-Octop is the VOS edition of TencentCloud/Octop. The upstream Python package remains `octop`; product and VOS app names are `v-Octop`. See `../UPSTREAM` for the fork base.

Open v-Octop in VOS. OIDC Fastpath signs in silently. Each immutable VOS subject receives a separate Linux account, mount/PID jail, Octop process, database, experts, memory and workspace. Platform bearer/refresh tokens stay in gateway memory. The image requires mount/PID namespaces; startup fails if the jail cannot be created. Agent processes drop capabilities and cannot see other tenant homes. Networking is shared with the application container; upstream services still enforce their own permissions.

Chromium and its Linux dependencies are installed when the image is built, using the locked Playwright revision. Opening Workbench does not require a browser download. The shared browser binaries live read-only under `/usr/local/share/v-octop/browsers`; each VOS user keeps separate browser profiles in their own home.

V-Scheduler models visible to the user are refreshed every 10 seconds. Open model pages also refresh every 10 seconds while visible and when the window regains focus; refreshes preserve open configuration dialogs and the last successful model list during transient failures. HybRAG detection keeps its separate 60-second cadence. Chat Completions, Responses, Anthropic Messages, embedding and STT/TTS providers are configured automatically; completion-only models are excluded from the agent tool loop. No DeepSeek login or model API key is required. When several speech-recognition providers are exposed, choose the desired one in Voice settings; existing voice preferences are retained. A single discovered voice provider is selected automatically on first import. Model discovery does not prove that every upstream currently has resources available.

The Voice tab lists the current user's synchronized Scheduler services and the browser fallback. New knowledge-base configurations default to Scheduler embedding providers; select a model and save before indexing. Existing working local indexes retain their configuration until explicitly changed. The dashboard follows the VOS language snapshot and live language changes. Chat WebSockets and bundled avatar previews use the application's VOS URL prefix.

Existing generation, voice, decision, search and local embedding options remain available. V-Scheduler is an additional source; importing its models preserves existing vendor credentials, saved providers and selected defaults. The Decision tab keeps Jev, Microsoft, Laya and custom services alongside an independent V-Scheduler service. It selects native System One models, including Jev-compatible local Ollama models such as Tev1. Download local models through V-Scheduler's model management first. The selected qualified model ID and native decision requests pass through the current user's inference capability; vendor keys remain in V-Scheduler. Product MCP tools remain available in Craft mode when no optional third-party connectors are selected.

V-Office, AI Album, PhotoCraft and Image Studio are exposed through user-owned Unix sockets, bundled skills and the `vos-apps` MCP server. Their route allowlists preserve the current user's upstream permissions. Each target application must be installed and accept the `com.ictrek.v-octop` OIDC client where audience restrictions apply. Other third-party connectors retain their own authorization flows.

HybRAG uses one automatically managed native connector, replacing the duplicate WeKnora skill. It lists knowledge bases and documents, retrieves passages and reads documents through the current user's private socket. Tokens and active-area selection stay in the gateway; no API key or tenant ID is required. Missing HybRAG installations remain disconnected silently. Discovery repeats each minute, and the connector page refreshes automatically after installation. HybRAG area changes are picked up by the next token exchange within a minute. The gateway restores a missing HybRAG socket entry within five seconds while its listener remains open. Discovery restores the connector on its next successful probe. A manually disabled connector stays disabled.

MCPHub is optional. Enable a server in MCPHub and grant the intended VOS account access. Open v-Octop → Connectors → Enabled connectors to see each discovered server, then select it under Optional Connectors in a chat or save it in the expert’s composer defaults. Discovery runs on sign-in and approximately every minute. Empty lists are valid when the Hub is absent or the account has no enabled servers. If a row is missing after a minute, check that both apps are installed on the same VOS, that the server is enabled and visible to this account, then reopen v-Octop if the VOS session has expired. Configure and remove servers in MCPHub. Its grants are checked again when tools are used.

Under Connectors → API Reference, open `GET /api/connector-instances`. The same-origin full route is `/app/com.ictrek.v-octop/api/connector-instances`. It uses the signed-in v-Octop session, accepts no body or query parameters and returns a JSON array. An empty list has status 200. A request without a valid session receives 401. MCPHub rows use the existing fields with `kind: "mcphub"`, `vos_managed: true`, `can_manage: false`, `status: "active"` (enabled in the catalog), `has_credentials: true` (ready to authenticate through VOS), `usable: true`, `default_open: false`, `shared: false` and `visibility: "owner"` (visible within this v-Octop runtime). `display_name` and `description` are MCPHub metadata. `instance_id` and `mcp_server_name` are the same opaque user/server identifier. `owner_user_id`, `owner_username` and `owner_display_name` identify the signed-in local account. `created_at` and `updated_at` are the first discovery time in Unix seconds for this runtime. The current user's VOS access token and MCPHub endpoint credentials stay outside the response. The connector-instance detail, patch, delete and test routes return 404 for these virtual rows. The list refresh runs independently of any change to custom-MCP APIs.

AI Album needs an operator to append `com.ictrek.v-octop` to its existing `IMMICH_VOS_AUDIENCE`. For library search/listing, include `asset.read,asset.statistics,album.read,person.read,user.read` in `IMMICH_VOS_PERMISSIONS`, retaining any existing permissions such as `asset.upload`. These keys still belong to the signed-in user; do not enable admin permissions or `asset.download`. Apply these settings through the album deployment configuration and restart its server. Its upload-only default intentionally returns 403 for read operations. Users then open v-Octop without supplying album credentials. Preserve these settings when upgrading the album package.

Thinking and tool execution panels default to collapsed during generation as well as after completion; expand the process row to inspect details. Compact single-user turns show the latest answer instead of concatenating intermediate tool-round commentary. The existing chat menu can restore automatic expansion. Replies keep progress updates brief and focus on the result.

Replies follow the latest user message language, including switches within a conversation; an explicit output-language or translation request takes priority over UI locale and historical language preferences.

The dashboard reads the installed VOS package version. Update checks use ictrektech/v-octop GitHub Releases; installation and upgrades are managed by the VOS App Store.

PhotoCraft uses its native MCP service through a per-user Unix socket. Each expert resumes its own native session across the harness adapter's short-lived stdio processes. A private file lock serializes calls; session ids stay in the user's home and each request still receives that user's VOS authorization. `photocraft_import` transfers a selected workspace image as raw bytes and opens it; `photocraft_export` saves and downloads the edited document back to a chosen workspace file. Neither tool changes volume grants. Its skill discovers actual tool schemas before editing; v-harness-specific tool names are not assumed. Requires a PhotoCraft release exposing `/storage/mcp` (verified with 0.10.0-vos.4).

The V-Scheduler skill and MCP tools expose only inference: discover categories/endpoints, then invoke embeddings, ML, generation, speech, rerank or System One when the current catalog actually provides them. Generation/decision/search tabs show the actual user's Scheduler catalog. Empty categories stay empty; chat models are not substituted. Auto inherits image input from compatible visible chat candidates. Source metadata overrides remain owned by V-Scheduler.

PGV is optional. If installed, VOS injects its bootstrap password only into the root gateway. On first login the gateway provisions a separate non-superuser role and private database per immutable VOS subject, then installs a `VOS PGV` PostgreSQL storage connection in that user's runtime. Agents never receive the bootstrap credential. This adds a storage backend; it does not migrate the app's control database or replace file workspaces. Existing PGV databases and roles are not modified. If provisioning is unavailable the app still starts and reports that the managed PGV backend is unavailable.

## Build and release

Use architecture-matched hosts, after rsync from the local checkout to `~/dev/repos/v-octop`. Never run Git on build hosts. Run from a build copy under `~/dev/build`:

```sh
V_AGENT_SOURCE_REVISION=<local-commit> ./build_image.sh --target amd --sheet AMD_with_cuda,AMD_with_mxn100
V_AGENT_SOURCE_REVISION=<local-commit> ./build_image.sh --target arm --sheet ARM_with_cuda,ARM_without_cuda,l4t,thor_spark,SOPHON_bm1688
```

For a second release on the same day, set `V_AGENT_TAG_SUFFIX` to the new commit's short hash on both builds and any `--feishu-only` invocation. This keeps the previous package's image tag pullable.

Images use only `swr.cn-southwest-2.myhuaweicloud.com/ictrek/v-octop`, with independent Feishu columns named `v-Octop`. No v-harness image or column is modified. `ictrek.app/scripts/package.sh` resolves the published V-Scheduler version and validates the pull package.

Commit and push code directly to `main`; CI runs on main code pushes; a version-only release commit reuses the source checks. No PR or upstream develop/release branch is required. After pushing code and the VAI gitlink, run `ictrek.app/scripts/update_version.sh patch` locally. The `vos-v-octop-v*` workflow creates the public release and publishes to VOS App Store. Configure `FEISHU_APP_ID`, `FEISHU_APP_SECRET`, `APPSTORE_IP`, `APPSTORE_TOKEN`. The spreadsheet ID is fixed in code. VOS source synchronization omits upstream workflow files.


Active GitHub workflows are Linux-only `VOS CI` (Python 3.12 lint, type checks and non-live tests) and `VOS Pull Package Release`. AMD/ARM image construction and jailed-runtime acceptance continue on the configured Linux build hosts. CI-only changes do not require rebuilding images or bumping the VOS app version.

GitHub Release publication and App Store distribution are separate jobs. Packaging verifies the current published V-Scheduler release through GitHub, independently of App Store availability. An App Store outage leaves the GitHub package available and marks only the store job as failed. Published assets are retained on retries.

To retry store distribution after maintenance, run `VOS Pull Package Release` manually with `publish_target=appstore` and `version=0.0.6` (or the required existing version). It downloads that exact GitHub asset; it does not rebuild images, repackage from newer Feishu rows, overwrite GitHub assets or bump the version. `publish_target=github` publishes only GitHub; the default `all` also attempts store distribution.

交付媒体的预览链接使用会话内副本，避免原始临时路径变化导致破图。旧会话的绝对路径预览失败时，前端通过既有鉴权下载接口重试，保留原有用户与路径权限检查。

## Upstream synchronization (2026-10-29)

Merged TencentCloud/Octop `develop` at `44c22434` (9 commits beyond the existing integration base; `main` has no newer commits). This brings chat-history reconciliation, disabled-model recovery, channel draft/QR isolation, forwarded OAuth ports, long-code wrapping and the RAGFlow connector. VOS identity isolation, model polling, media delivery, branding and release ownership are preserved.

Reviewed v-harness 0.1.19: adapted inline Image Studio result Markdown, PhotoCraft preview/coordinate/session discipline and concise delivery. Its high-level PhotoCraft plugin tools differ from our native MCP tools and are not copied. HybRAG already has a managed connector; its separate Q&A skill is not reintroduced.

## Upstream synchronization (2026-11-04)

Reviewed v-harness 0.1.23: adapted its exact painted-outline selection guidance and cutout verification to the native PhotoCraft bridge. Cutout exports can now check actual transparent pixels (including palette transparency and fully opaque RGBA) and report an ineffective mask. Existing tenant homes and sandbox layout remain compatible; the v-harness v2 jail and service panel are not drop-in components for Octop.

Merged upstream `main` at `a40f54a8` (`1.0.3b2`, 6 new commits). Login branding, VOS identity isolation, model discovery and custom provider settings, concise replies and media delivery remain fork-owned. Runtime access tokens now carry the purpose and account-version claims required by upstream authentication. Local MFA/passkey setup is hidden and blocked in VOS mode because VOS manages accounts and sign-in. The upstream PR-author automation has been removed from the VOS fork.

The Octop 1.0.3b5 base adds shared expert conversations, moving knowledge-base documents and folders, and OAuth application credentials for custom MCP servers. Open the Expert Market to install templates beyond the bundled blank template. The VOS dashboard continues to use the signed-in VOS account and the VOS App Store for updates.

## Upstream synchronization (2026-11-17)

Merged Octop `1.0.3b6` from `upstream/main` at `bf134dbd`. The dashboard adds chat-sidebar expert creation and sorting, knowledge-base entity graphs, and choosing the most recent or a pinned history conversation for cron jobs. Custom MCP connections can authorize again and resume a turn when OAuth expires. The VOS login flow, language bridge and application capabilities continue to use the VOS user's identity.

## Upstream synchronization (2026-12-10)

Merged Octop `1.0.3b11` from `upstream/main` at `5a8fbf81`. The dashboard includes a progressively expandable memory tree under Personalization → Memory, entity filters and build progress in the knowledge graph, task progress above the chat composer, and knowledge-base selection in scheduled tasks. Open Connectors → API Reference after signing in to see the live Memory, Knowledge and Cron contracts with the VOS path prefix.

VOS login and tenant isolation, Scheduler model and knowledge-base defaults, HybRAG and MCPHub discovery, product MCP tools, and VOS operations remain integrated. Upstream connector sharing and stored-provider credential checks apply to the updated dashboard.

## V-Scheduler catalog recovery

When multiple Scheduler routes expose the same qualified model, v-Octop imports one entry per managed provider. It repairs duplicate managed rows already stored in an account before starting experts. Open v-Octop again after upgrading and check the model selector. The existing provider and resolved-model API schemas are unchanged.

## VOS operations

Open Admin → Application Settings → VOS Operations. Only a VOS super administrator can authorize a diagnostics grant, which lasts up to 15 minutes. View application and workflow state, container health, filtered logs, Docker-published ports and unused images. Enable expert access when authorizing to use `vos_diagnostics` in your experts. The grant and any expert access end when you close it or sign out of v-Octop.

Review the target preview and enter its full ID for each restart, stop or cleanup. The preview is single-use and expires in 60 seconds. Restart applies to installed applications. Stop and container cleanup apply to eligible older versions of installed apps. Cleanup preserves volumes. Image removal is limited to unused untagged images without digests. The v-Octop gateway holds the Docker socket. Tenant jails receive a read-only capability for authorized diagnostics and cannot access the socket. The panel includes the bilingual API reference.

## VOS offline startup / 离线启动

离线启动需要本机已缓存所选平台的镜像，且原存储已挂载并可写。应用会自动重建临时运行目录。请保留数据中的隐藏文件 .vos-volume-id。若日志出现 VOS storage not ready，请恢复原存储和标记后重新启用应用。离线时依赖外网的功能仍需联网。API、端口和认证方式保持不变。 首次启动中断后，若数据目录里只有空的 .vos-volume-id，且独立校验文件尚未生成，应用会在下次启动时自动恢复。若已有其他数据或校验文件不匹配，请保留现场并核对原存储卷，切勿删除标记。

Offline startup requires cached images for the selected platform and the original writable storage. The app recreates its temporary runtime directory. Keep the hidden .vos-volume-id file with the data. If the log shows VOS storage not ready, restore the original mount and marker before enabling the app again. Online features still require connectivity. APIs, ports and authentication are unchanged. If the first start left only an empty .vos-volume-id in the data directory and no separate verification file, the app recovers on the next start. If other data accompanies an empty marker or the files disagree, check the original volume and keep both files intact.
