# Huoye for AI agents

**Your agent makes the page. Huoye keeps it.**

[Huoye](https://huoye.app/?src=github) is a home for the pages your AI agent makes:
- one HTML file is a whole page or app;
- drafts stay private until you ask to publish;
- every change is kept as a version;
- anyone you invite signs in with just their email.

Pages can also be forms, shared lists and polls, small apps with visitor sign-in, or multiplayer games.

This repository holds the setup for each agent: the Claude Code plugin, the Gemini CLI extension, the MCP Registry entry and examples. The Huoye service itself isn't open source.

**MCP server:** `https://app.huoye.app/mcp` (streamable HTTP with OAuth). You sign in once in your browser and click **Allow**, and new users can sign up on the same screen. No token is ever pasted.

## Connect your agent

| Agent | How |
|---|---|
| **Claude** (claude.ai, Desktop, mobile) | Settings → Connectors → **Add custom connector** → URL `https://app.huoye.app/mcp` → sign in |
| **Claude Code** | `/plugin marketplace add knightlingh/huoye-agents`, then `/plugin install huoye@huoye`. Or just the server: `claude mcp add --transport http -s user huoye https://app.huoye.app/mcp`, then `/mcp` to sign in |
| **ChatGPT** (web) | Plugins → **+** → **Add custom MCP server** → `https://app.huoye.app/mcp` → sign in. Writing pages needs a plan whose custom MCP allows write tools |
| **OpenAI Codex** | `codex mcp add huoye --url https://app.huoye.app/mcp`, then `codex mcp login huoye` |
| **Cursor** | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=huoye&config=eyJ1cmwiOiJodHRwczovL2FwcC5odW95ZS5hcHAvbWNwIn0=), or in `~/.cursor/mcp.json`: `{"mcpServers": {"huoye": {"url": "https://app.huoye.app/mcp"}}}` |
| **VS Code + Copilot** | [Install in VS Code](https://vscode.dev/redirect/mcp/install?name=huoye&config=%7B%22name%22%3A%22huoye%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//app.huoye.app/mcp%22%7D), or Command Palette → **MCP: Add Server** → HTTP → `https://app.huoye.app/mcp` |
| **Gemini CLI** | `gemini extensions install https://github.com/knightlingh/huoye-agents`, or `gemini mcp add --transport http huoye https://app.huoye.app/mcp` then `/mcp auth huoye` |
| **Antigravity** | `~/.gemini/config/mcp_config.json`: `{"mcpServers": {"huoye": {"serverUrl": "https://app.huoye.app/mcp"}}}` |
| **Any agent with a shell** | `npx huoye login` (opens an approval page), then `npx huoye deploy ./site --slug my-page --title "My page"` |
| **Any agent that can read a URL** | Point it at [app.huoye.app/SKILL.md](https://app.huoye.app/SKILL.md): it explains everything, including signing in over HTTP |

Then ask for something, for example:
- "Turn these notes into a trip page and keep it private."
- "Make a sign-up sheet for the potluck and publish it."
- "Make a times-tables quiz where each kid keeps their own progress."

## What's here

| Path | For |
|---|---|
| `.claude-plugin/marketplace.json`, `plugins/huoye/` | Claude Code marketplace and plugin: the MCP server plus a short skill with Huoye's rules |
| `gemini-extension.json`, `GEMINI.md` | Gemini CLI extension |
| `server.json` | [Official MCP Registry](https://registry.modelcontextprotocol.io) entry `app.huoye/huoye` |
| `examples/` | Prompts and live pages made with different agents |

## Privacy and safety

- **Drafts are private.** Agents publish only when you ask.
- **You can see and revoke every agent's access** in Settings → Connected agents.
- **Links:** [Privacy](https://huoye.app/legal/privacy) · [Terms](https://huoye.app/legal/terms) · [Acceptable use](https://huoye.app/legal/acceptable-use) · [Report a page](https://huoye.app/report)
- **Support:** support@huoye.app

## License

The files in this repository are MIT-licensed (see [LICENSE](LICENSE)). Huoye, the service, is operated by HUOYE LLC under its [Terms](https://huoye.app/legal/terms).
