"""Validate shared Huoye manifests and build reproducible, allowlisted releases."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/huoye"
SKILL = "skills/huoye/SKILL.md"
ORIGIN = "https://app.huoye.app"
MCP = ORIGIN + "/mcp"


def read(base, name):
    return json.loads((base / name).read_text(encoding="utf-8"))


def check(ok, field):
    if not ok:
        raise ValueError("Invalid Huoye package field " + field)


def validate():
    manifest = read(PLUGIN, ".codex-plugin/plugin.json")
    claude = read(PLUGIN, ".claude-plugin/plugin.json")
    gemini = read(ROOT, "gemini-extension.json")
    cursor = read(PLUGIN, ".cursor-plugin/plugin.json")
    check(cursor["mcpServers"] == "./.mcp.json", "Cursor MCP")
    check(read(ROOT, ".cursor-plugin/marketplace.json")["plugins"][0]["source"] == "plugins/huoye", "Cursor")
    for plugin in (manifest, claude, gemini, cursor):
        check(plugin["name"] == "huoye" and plugin["version"] == manifest["version"], "name/version")
    for name in (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"):
        entry, = read(ROOT, name)["plugins"]
        source = entry["source"]
        if isinstance(source, dict):
            source = source["path"]
        check(entry["name"] == "huoye" and source == "./plugins/huoye", name)
    check(read(ROOT, "server.json")["remotes"][0]["url"] == MCP, "registry")
    check(gemini["mcpServers"]["huoye"]["httpUrl"] == MCP, "Gemini")
    check(read(PLUGIN, ".mcp.json")["mcpServers"] == {"huoye": {"type": "http", "url": MCP}}, "Claude")
    check(manifest["mcpServers"] == "./mcp.openai.json" and manifest["skills"] == "./skills/", "components")
    servers = read(PLUGIN, "mcp.openai.json")["mcpServers"]
    check(list(servers) == ["huoye"], "servers")
    server = servers["huoye"]
    check(set(server) == {"url", "extensions"} and server["url"] == MCP, "server")
    auth = server["extensions"]["com.openai"]["auth"]
    check(auth == {
        "type": "oauth", "client": {"mode": "dcr"}, "resource": MCP,
        "registrationUrl": ORIGIN + "/oauth/register", "authorizationUrl": ORIGIN + "/oauth/authorize",
        "tokenUrl": ORIGIN + "/oauth/token", "defaultScopes": ["pages:read", "pages:write"],
    }, "OAuth")
    settings = manifest["extensions"]["com.openai"]
    check(settings["onboardingSkill"] == "./" + SKILL, "onboarding")
    skill = (PLUGIN / SKILL).read_text(encoding="utf-8")
    check(skill.startswith("---\nname: huoye\ndescription: ") and "pages_preview" in skill, "skill")
    check(skill[skill.index("# Work on"):] == (ROOT / "GEMINI.md").read_text(encoding="utf-8"), "Gemini instructions")
    ui = manifest["interface"]
    for field in ("logo", "composerIcon"):
        check(ui[field] == "./assets/huoye.svg", field)
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        check(ui[field].startswith("https://"), field)
    for field in ("shortDescription", "displayName"):
        check(0 < len(ui[field]) <= 30, field)
    prompts = ui["defaultPrompt"]
    check(1 <= len(prompts) <= 3 and all(0 < len(p) <= 128 for p in prompts), "prompts")
    review = settings["review"]
    check(not {"test_credentials", "reviewer_instructions"}.intersection(review), "private review data")
    for kind, count in (("positive", 5), ("negative", 3)):
        cases = review["test_cases"][kind]
        check(len(cases) == count, kind)
        for case in cases:
            check(case["prompt"] and case["description"], kind)
            if kind == "positive":
                check(case["tools_triggered"] and case["expected_behavior"], kind)
    return manifest["version"]


def portable():
    # The portable MCP schema has no vendor auth fields. Clients discover
    # the OAuth metadata from the server's HTTP response.
    metadata = read(PLUGIN, ".claude-plugin/plugin.json")
    return {
        "plugin.json": {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **metadata},
        "mcp.json": {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
            "mcpServers": {"huoye": {"type": "streamable-http", "url": MCP}},
        },
    }


def archive(destination, files, generated=None):
    generated = generated or {}
    with ZipFile(destination, "w") as output:
        for name in files:
            if name in generated:
                data = (json.dumps(generated[name], indent=2) + "\n").encode()
            else:
                path = PLUGIN / name
                check(path.is_file() and path.resolve().is_relative_to(PLUGIN.resolve()), name)
                data = path.read_bytes()
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            output.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(destination) as output:
        check(output.testzip() is None and output.namelist() == files, "archive")
    print(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    version = validate()
    args.output.mkdir(parents=True, exist_ok=True)
    archive(args.output / f"huoye-openai-{version}.zip",
            [".codex-plugin/plugin.json", "mcp.openai.json", "assets/huoye.svg", SKILL])
    archive(args.output / f"huoye-claude-code-{version}.zip",
            [".claude-plugin/plugin.json", ".mcp.json", SKILL])
    archive(args.output / f"huoye-cursor-{version}.zip",
            [".cursor-plugin/plugin.json", ".mcp.json", "assets/huoye.svg", SKILL])
    archive(args.output / f"huoye-portable-{version}.zip", ["plugin.json", "mcp.json", SKILL], portable())
