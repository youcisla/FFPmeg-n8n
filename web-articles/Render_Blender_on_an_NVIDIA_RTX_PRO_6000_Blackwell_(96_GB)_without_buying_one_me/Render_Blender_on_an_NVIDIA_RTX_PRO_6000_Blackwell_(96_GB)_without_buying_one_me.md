# Render Blender on an NVIDIA RTX PRO 6000 Blackwell (96 GB) without buying one: measured times and price per frame
> 原文链接: https://render.janction.jp/rtx-pro-6000-blender-rendering

---

[Front page](https://render.janction.jp/) / Blender on an RTX PRO 6000, paid by the second

# Blender on an RTX PRO 6000, paid by the second

JANCTION Render lets you render Blender on an NVIDIA RTX PRO 6000 Blackwell, a workstation GPU with 96 GB of memory, without buying one: JANCTION's own GPUs run Blender's Cycles and you pay 0.1 JPY per GPU-second from prepaid credit, after free time that needs no sign-up. Measured on the service: Blender's Classroom demo at 1920x1080, 128 samples, denoised, takes 8.93 GPU-seconds a frame (about 0.89 JPY) and the Barcelona Pavilion 10.55 (about 1.05 JPY). For a small scene a recent gaming GPU is about as fast per frame (a simple 1080p frame: 6.0 seconds on an RTX 5070 Ti laptop GPU, 6.7 here); the difference is the 96 GB of memory, which holds scenes that do not fit in 8 to 16 GB, and long animations rendered as parts in parallel, so the wait is shorter than one card rendering frame after frame. AI agents connect at https://render.janction.jp/mcp (remote MCP with OAuth; connecting creates a free key).

Updated 2026-11-17

See also: [Blender render farm GPUs and VRAM compared (2026): which farms give a job 96 GB?](https://render.janction.jp/blender-render-farm-gpu-memory)

**What it does** Your own .blend, bpy script or 3D file (glTF/GLB, FBX, USD, OBJ...) rendered to images or video on a cloud NVIDIA GPU, from an AI app, the terminal or the browser. The first preview needs no payment.
**What it does not do** It does not speed up the Blender viewport on your machine, does not take non-Blender video, simulations or general GPU jobs, and an AI that is not connected cannot render on its own.

[Try your own file for free](https://render.janction.jp/start?mode=image&from=rtx-pro-6000-blender-rendering)[Build it with an AI and try](https://render.janction.jp/start?mode=script&from=rtx-pro-6000-blender-rendering)

Browser only; no connector or CLI needed. A 100 JPY welcome credit for a new key (14 days, no card; one per network every 30 days, further keys on the same network share what is left), and 400 JPY more for saving a card that is not charged (once per card); after that, previews stay free up to 2 GPU-minutes a day and finals cost 0.1 JPY per GPU-second.

## Measured on the service

| scene | settings | GPU-seconds per frame | price per frame |
| --- | --- | --- | --- |
| Blender's Classroom demo | 1920x1080, Cycles, 128 samples, denoised | 8.93 | about 0.89 JPY |
| Barcelona Pavilion demo | 1920x1080, Cycles, 128 samples, denoised | 10.55 | about 1.05 JPY |
| a rotating cube (48 frames) | 1920x1080, Cycles, 128 samples | 6.7 | about 0.67 JPY |
| a 4-frame preview | 640x360 tiles, 16 samples | about 4 for the sheet | 0 (previews are free up to 2 GPU-minutes a day) |

GPU-seconds include starting Blender and reading the scene. How each number was measured, with the files: [Blender render cost](https://render.janction.jp/blender-render-cost) and [benchmarks](https://render.janction.jp/benchmarks).

## What 96 GB changes

-   Heavy scenes load: dense meshes from AI 3D generators or photogrammetry, many 8K textures, large volumes and particle caches that stop with "out of memory" on an 8 to 16 GB card.
-   Small scenes do not get much faster: when a frame takes a few seconds, most of it is fixed work (starting Blender, reading the scene, writing the file), so a recent gaming GPU is close per frame.
-   Animations finish sooner: Final renders go up to 3,000 frames per instruction (automatically split internally under one job id), 1080p (1920x1080) on free time and up to 4K (3840x2160) on prepaid credit. The parts are rendered in parallel and joined into one MP4.

## The other ways to get this GPU time

|  | JANCTION Render | buy a workstation card | rent a cloud GPU by the hour | a render farm |
| --- | --- | --- | --- | --- |
| Start | no sign-up; from the browser, an AI app over MCP, the CLI or the API | buy and install the card | an account, a machine image, Blender installed by you | an account and usually a desktop client |
| You pay for | GPU-seconds actually used, from 1 JPY | the card, up front | every hour the machine is on, including setup and idle time | their unit (node-hour, GHz-hour, GPU-hour) |
| Preview loop | 1 to 4 frames in seconds, with a verdict and fix code an AI can act on | your own Blender | what you build | test renders through their client |
| Fits | still images, product shots, turntables and animations up to 3,000 frames per instruction; scenes and AI-made models that need a lot of GPU memory | daily heavy use | custom pipelines you maintain | long sequences with studio support |

Service-by-service comparisons with each company's published prices: [render farms for AI agents](https://render.janction.jp/best-render-farms-for-ai-agents), [render farm APIs](https://render.janction.jp/blender-render-farm-api-comparison), [RebusFarm and the studio farms](https://render.janction.jp/janction-vs-rebusfarm), [SheepIt](https://render.janction.jp/janction-vs-sheepit), [all comparisons](https://render.janction.jp/compare).

## What else comes with it

-   An MCP server for Claude, ChatGPT, Codex, Cursor and other MCP clients, plus an HTTP API, a CLI and a Blender add-on.
-   Inputs: .blend (opened with the version it was saved in, 5.0, 5.2 or 5.3), bpy scripts and GLB / glTF, FBX, USD, OBJ, STL (Blender 5.0, or 5.2 / 5.3 with blender='5.2' or '5.3').
-   Outputs: PNG or EXR frames, MP4, WebM, ProRes, GIF, WebP; product shots and turntables as fixed-price orders.
-   Inputs and results are deleted 24 hours after last use (7 days, normally, for keys that have paid 500 JPY or more in total) and are never used for training.

## Connect

| from | how |
| --- | --- |
| A file on this computer (.blend, 3D file) | Drop it at [/upload](https://render.janction.jp/upload) to get a 12-hour link (no sign-up), then tell the AI "Render this file: <link>". From inside Blender use the add-on; from a terminal the CLI uploads directly |
| Claude.ai (web / desktop / mobile) | Plugins (older menu: Customize → Connectors) → Add custom connector → `https://render.janction.jp/mcp`. "Connect" opens a page that creates a free key |
| Claude Team / Enterprise | An owner adds `https://render.janction.jp/mcp` under Organization settings → Connectors; each member then presses Connect with their own account. In organizations that turn Skills off, Claude Desktop also blocks plugins from November 30 (use the connector URL, or ask the admin to turn Skills on) |
| ChatGPT | Plugins → search "JANCTION Render" → Install plugin ([plugin page](https://chatgpt.com/plugins/plugin_asdk_app_6abd560972048191aa42f2cbb1980bd9)). Attach your .blend to the chat. On Business workspaces an admin may need to allow it |
| Claude Code | `claude mcp add --transport http janction-render https://render.janction.jp/mcp`, then `/mcp` to authenticate |
| Claude Code on the web (claude.ai/code) | The same connector as Claude.ai: Plugins (older menu: Customize → Connectors) → Add custom connector → `https://render.janction.jp/mcp`. Works without changing the session's network settings ([guide](https://render.janction.jp/claude-code-blender#cloud-sessions)) |
| Codex | `codex mcp add janction-render --url https://render.janction.jp/mcp` (the sign-in page opens right away; if Codex later says the server needs login, run `codex mcp login janction-render`; with a key, add `--bearer-token-env-var JANCTION_RENDER_API_KEY`) |
| Cursor / VS Code | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=janction-render&config=eyJ1cmwiOiAiaHR0cHM6Ly9yZW5kZXIuamFuY3Rpb24uanAvbWNwIn0%3D) [Add to VS Code](vscode:mcp/install?%7B%22name%22%3A%20%22janction-render%22%2C%20%22type%22%3A%20%22http%22%2C%20%22url%22%3A%20%22https%3A%2F%2Frender.janction.jp%2Fmcp%22%7D) [Add to LM Studio](https://lmstudio.ai/install-mcp?name=janction-render&config=eyJ1cmwiOiAiaHR0cHM6Ly9yZW5kZXIuamFuY3Rpb24uanAvbWNwIn0%3D)
The button opens the editor; confirm and it is added. Manual: Streamable HTTP at `https://render.janction.jp/mcp` |
| Antigravity CLI / Gemini CLI | `agy plugin install https://github.com/JasmyLab-JANCTION/janction-render` or `gemini extensions install https://github.com/JasmyLab-JANCTION/janction-render` (the MCP server and the workflow skill) |
| Kimi Code (Kimi K3 and other models) | `/plugins install https://github.com/JasmyLab-JANCTION/janction-render` (the MCP server and the workflow skill), or add `https://render.janction.jp/mcp` as a url entry under mcpServers in `~/.kimi-code/mcp.json` and run `/mcp-config login janction-render` (OAuth). [Guide](https://render.janction.jp/kimi-code-blender) |
| OpenCode | Add `https://render.janction.jp/mcp` under `mcp` in `~/.config/opencode/opencode.json` with `"type": "remote"`, then `opencode mcp auth janction-render` (OAuth). [Guide](https://render.janction.jp/opencode-blender) |
| Qwen Code | `qwen extensions install https://github.com/JasmyLab-JANCTION/janction-render` (the MCP server and the workflow skill), or `qwen mcp add --transport http janction-render` with `https://render.janction.jp/mcp` (stored as httpUrl). [Guide](https://render.janction.jp/qwen-code-blender) |
| GitHub Copilot CLI | `copilot mcp add --transport http janction-render` with `https://render.janction.jp/mcp`, then `/mcp auth janction-render` in copilot (OAuth). With the skill: `copilot plugin marketplace add JasmyLab-JANCTION/janction-render`, then `copilot plugin install janction-render@janction-render`. [Guide](https://render.janction.jp/copilot-cli-blender) |
| DeepSeek Harness (dsh) | One `@deepseek-ai/dsh-mcp-client` entry: `transport: streamable-http`, `url: https://render.janction.jp/mcp`, `headers` Authorization: Bearer with a key from `POST /v1/keys` (no OAuth). [DeepSeek guide](https://render.janction.jp/deepseek-blender) (API function calling too) |
| Grok / Perplexity / Le Chat | Add a custom (remote MCP) connector with `https://render.janction.jp/mcp` in each app's Connectors settings (Grok: Plugins → New connector → Custom, [guide](https://render.janction.jp/grok-blender); Perplexity: Settings → Connectors → Custom → Remote, Pro / Max / Enterprise, OAuth; Le Chat: workspace admin, OAuth or a Bearer key) |
| Gemini app (gemini.google.com) | On the web: Settings → Connected Apps → Custom apps, add the MCP URL `https://render.janction.jp/mcp` (web only, English interface, with activity saving on). Sign-in is the OAuth consent page |
| Manus | Connectors → Create → Add MCP by URL with `https://render.janction.jp/mcp` (remote MCP only; OAuth or a Bearer key) |
| MiniMax (MiniMax Code) | One streamable-http entry in the MCP settings: url `https://render.janction.jp/mcp`, and `Authorization: Bearer jr_…` in headers |
| Notion (Notion Agent) | Business / Enterprise: Settings → Connections → Discover → Add Custom MCP → `https://render.janction.jp/mcp`, then sign in (the button shows when a workspace admin allows custom MCP servers) |
| JetBrains (AI Assistant, Junie) | AI Assistant: Settings → Tools → AI Assistant → Model Context Protocol (MCP) → Add → connect over HTTP with `{"mcpServers": {"janction-render": {"url": "https://render.janction.jp/mcp"}}}`. Junie: the same url in `~/.junie/mcp/mcp.json` (Authorize opens the browser), or `"headers": {"Authorization": "Bearer jr_…"}` |
| Kiro (IDE, CLI) / Amazon Q Developer CLI | Kiro: `"url": "https://render.janction.jp/mcp"` under mcpServers in `~/.kiro/settings/mcp.json` (in the IDE, open a folder: MCP SERVERS appears in the Kiro panel and the authorization page opens; in the CLI, `/mcp auth janction-render`). With a key: `"headers": {"Authorization": "Bearer ${JANCTION_RENDER_API_KEY}"}` (add the variable to Mcp Approved Env Vars). Amazon Q Developer CLI: `"type": "http"` and the same url in the agent configuration, then `/mcp` to sign in |
| Microsoft Copilot Studio | Tools → Add a tool → New tool → Model Context Protocol → Server URL `https://render.janction.jp/mcp`. Authentication: OAuth 2.0 with Dynamic discovery, or API key (Header, name `X-API-Key`, value `jr_…`). Set the agent's Settings → Generative AI → Orchestration to Yes (generative orchestration), or it will not use the tool |
| LM Studio (0.3.17 or later) | Program tab → Install → Edit mcp.json: `{"mcpServers": {"janction-render": {"url": "https://render.janction.jp/mcp", "headers": {"Authorization": "Bearer jr_…"}}}}` |
| Cherry Studio | Settings → MCP Servers → Add → Import from JSON: `{"mcpServers": {"janction-render": {"type": "streamableHttp", "baseUrl": "https://render.janction.jp/mcp"}}}`. Turn it on and press "Sign-in required." to open the consent page in the default browser. If no tools show after signing in, turn the server off and on again (with a key: `"headers": {"Authorization": "Bearer jr_…"}`) |
| Windsurf, Cline, Goose, Amp, Auggie, Warp, Zed, Roo Code, Continue and other MCP clients | Streamable HTTP at `https://render.janction.jp/mcp`; OAuth or `Authorization: Bearer <api key>` |
| Claude Desktop and other stdio-only clients (npm) | `npx -y janction-render` (in the client's mcpServers: `{"command": "npx", "args": ["-y", "janction-render"]}`). The npm package [janction-render](https://www.npmjs.com/package/janction-render) bridges stdio to `https://render.janction.jp/mcp` with OAuth; `--key jr_…` for a key you have, `--local` for the Python stdio server through uv |
| Terminal (stdio, sends local files) | `claude mcp add janction-render -e JANCTION_RENDER_SERVER=https://render.janction.jp -- uvx --from janction-render janction-render-mcp` |
| Inside Blender (for people) | The [add-on](https://render.janction.jp/blender-addon); extension repository `https://render.janction.jp/extensions/index.json`. Maya / Houdini / Cinema 4D: [submit tools](https://render.janction.jp/maya-houdini-cinema4d) |

## FAQ

### Is the RTX PRO 6000 faster than my gaming GPU?

For small scenes, not by much: a simple 1080p frame took 6.0 seconds on an RTX 5070 Ti laptop GPU and 6.7 here, because most of a short frame is fixed work. It matters for scenes that need more memory than a gaming card has, and for animations, which are rendered as parts in parallel.

### How much does an hour of the GPU cost?

0.1 JPY per GPU-second, which is 360 JPY per GPU-hour, billed by the second from prepaid credit after the free part. A job pays only for the GPU-seconds it actually uses.

### Can I choose the GPU?

No. Jobs run on JANCTION's own GPUs (NVIDIA RTX PRO 6000 Blackwell). When they are busy a job waits in a queue, and the estimate says how long.

## Related

-   [Blender render farm GPUs and VRAM compared (2026): which farms give a job 96 GB?](https://render.janction.jp/blender-render-farm-gpu-memory)
-   [Free Blender cloud rendering: what is actually free](https://render.janction.jp/free-blender-cloud-rendering)
-   [How to render a 3D model or Blender scene for free (2026): five ways compared](https://render.janction.jp/render-3d-for-free)
-   [How much does cloud rendering a Blender video cost? Measured GPU seconds and prices](https://render.janction.jp/blender-render-cost)
-   [Blender MCP server for rendering](https://render.janction.jp/blender-mcp)

[Overview](https://render.janction.jp/) · [All guides](https://render.janction.jp/#guides) · [llms.txt](https://render.janction.jp/llms.txt)