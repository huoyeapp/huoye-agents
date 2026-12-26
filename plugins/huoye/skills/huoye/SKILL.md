---
name: huoye
description: Make, update and share pages in the user's Huoye workspace (huoye.app). Use when the user asks you to make a page, dashboard, report, quiz, tracker, sign-up sheet or small web app and keep it, share it, or put it online.
---

# Huoye

Huoye keeps the pages you make for the user. **One self-contained HTML file is a complete page or app**: no framework, build step or server. Pages are **private drafts until the user asks you to publish**.

## Connect

This plugin adds the Huoye MCP server (`https://app.huoye.app/mcp`). The first time you call a tool, the user signs in to Huoye in their browser and clicks **Allow** (new users can sign up on that same screen). No token is pasted anywhere.

Without MCP: run `npx huoye login`, then `npx huoye deploy ./site --slug <slug> --title "<title>"`.

## Before anything non-trivial, read the full guide

Fetch **https://app.huoye.app/SKILL.md**. It's always current and covers forms, shared lists, polls, page apps with visitor sign-in, multiplayer rooms, live calendar data, page views, link previews and plan limits.

## Rules you must follow

1. **No secrets in pages.** Never put API keys, tokens, passwords or private URLs in page files; anyone who can view a page can read its code.
2. **Private by default.** Create drafts freely, but publish or share only when the user explicitly asks in this conversation.
3. **Delete only on explicit request**, and confirm the page name first.
4. **The user's data stays the user's.** Declare connected-service data in `data_blocks` as the full guide explains; never embed someone's private data in a public page without telling the user.
5. Keep pages self-contained and readable on a phone.

## Typical flow

1. `pages_create` with the HTML (a private draft) and give the user the preview link.
2. Revise with `pages_update` as they ask.
3. When they say so, `pages_publish` (public, or invited people only) and give them the link.
