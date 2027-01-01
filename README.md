# Huoye for AI agents

Save the page you made in chat, preview it privately and come back to the same address for the next revision. [Huoye](https://huoye.app/?src=github) can host one HTML file or a bundle with scripts, styles and images.

## Save your first page

1. Connect the agent you already use from the table below. The server URL is `https://app.huoye.app/mcp`. Sign in or create your Huoye account in the browser.
2. Check the workspace and permissions. Read access covers pages, analytics and form responses. Write access lets an agent edit drafts, manage versions and form notifications, and delete pages through the API. Leave publishing and access to connected data off. Never paste a token into chat.
3. Ask “Make a dinner bill splitter with a 15% tip option. Save it privately as Dinner Split in Huoye and show me the preview.”
4. Test it. Ask “Add a 20% option to that same page. Keep it private.” A preview link lasts one hour. Anyone with it can view that draft during that time.
5. Open the dashboard link, review the latest draft, then choose **Publish publicly** when ready. The permanent public address is separate from the preview. A later draft keeps the live version in place until you publish changes.

If your plan or workspace restricts connections or writing, ask for one downloadable HTML file with all CSS and scripts included. Go to [Pages](https://app.huoye.app/) → **Upload HTML**. To revise the same single-file page use **Manage page → Overview → Upload new HTML**.

## Connect your agent

| Agent | How |
|---|---|
| **Claude** (claude.ai, Desktop, mobile) | [Connectors](https://claude.ai/customize/connectors) → **Add custom connector** → URL `https://app.huoye.app/mcp` → sign in |
| **Claude Code** | `/plugin marketplace add huoyeapp/huoye-agents`, then `/plugin install huoye@huoye`. Or just the server: `claude mcp add --transport http -s user huoye https://app.huoye.app/mcp`, then `/mcp` to sign in |
| **ChatGPT** (web) | [Plugins](https://chatgpt.com/plugins) → **+** → **Add custom MCP server** → `https://app.huoye.app/mcp` → sign in. Writing pages needs a plan whose custom MCP allows write tools |
| **OpenAI Codex** | `codex plugin marketplace add huoyeapp/huoye-agents`, then `codex plugin add huoye@huoye`. Or just the server with `codex mcp add huoye --url https://app.huoye.app/mcp`, then `codex mcp login huoye` |
| **Cursor** | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=huoye&config=eyJ1cmwiOiJodHRwczovL2FwcC5odW95ZS5hcHAvbWNwIn0=), or in `~/.cursor/mcp.json`: `{"mcpServers": {"huoye": {"url": "https://app.huoye.app/mcp"}}}` |
| **VS Code + Copilot** | [Install in VS Code](https://vscode.dev/redirect/mcp/install?name=huoye&config=%7B%22name%22%3A%22huoye%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//app.huoye.app/mcp%22%7D), or Command Palette → **MCP: Add Server** → HTTP → `https://app.huoye.app/mcp` |
| **Gemini web** | Settings → Connected Apps → Add a custom app → enter the server URL, where available |
| **Gemini CLI** | `gemini extensions install https://github.com/huoyeapp/huoye-agents`, or `gemini mcp add --transport http huoye https://app.huoye.app/mcp` then `/mcp auth huoye` |
| **Antigravity** | `~/.gemini/config/mcp_config.json`: `{"mcpServers": {"huoye": {"serverUrl": "https://app.huoye.app/mcp"}}}` |
| **Any agent with a shell** | `npx huoye login --no-publish` (opens an approval page), then `npx huoye deploy ./site --slug my-page --title "My page"` |
| **Any agent that can read a URL** | Point it at [app.huoye.app/SKILL.md](https://app.huoye.app/SKILL.md): it explains everything, including signing in over HTTP |

Use one setup method per client to avoid duplicate tools. Native directory listings and write access depend on the provider, account and workspace. These instructions work independently of listing approval.

## Plugin packages

Run `python3 scripts/package.py dist` with Python 3.9 or later to validate the manifests and create four ZIPs. The OpenAI package uses the Codex plugin format and built-in OAuth discovery with dynamic registration. Claude Code and Cursor use their own manifests. The portable package uses Agent Plugins 1.0 with Streamable HTTP. All four include the same [creator workflow](plugins/huoye/skills/huoye/SKILL.md). The Gemini CLI extension at the repository root uses the same instructions.

The [registry entry](server.json) describes the remote server. Its version is independent of plugin releases. See [examples](examples/) and the [Huoye guide](https://app.huoye.app/SKILL.md) for additional workflows and limits.

## Privacy and safety

- **Drafts are private.** Agents publish only when you ask.
- **You can see and revoke every agent's access** in Settings → Connected agents.
- **Links:** [Privacy](https://huoye.app/legal/privacy) · [Terms](https://huoye.app/legal/terms) · [Acceptable use](https://huoye.app/legal/acceptable-use) · [Report a page](https://huoye.app/report)
- **Support:** support@huoye.app

## License

The files in this repository are MIT-licensed (see [LICENSE](LICENSE)). Huoye, the service, is operated by HUOYE LLC under its [Terms](https://huoye.app/legal/terms).
