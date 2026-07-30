# AgentOpus MCP server

AgentOpus is exposed as a Model Context Protocol server over **Streamable HTTP**.
Auth is **OAuth sign-in** — there is no API key and no environment variable to set.

- Endpoint: `https://api.opus.pro/api/agent-mcp`
- Transport: `http` (Streamable HTTP)
- Docs: https://agent.opus.pro/mcp

## Claude Code

This repo already ships a project-scoped [`.mcp.json`](../.mcp.json), so anyone who
opens the repo in Claude Code is prompted to approve `agentopus` on first run —
no command needed.

To register it outside this repo (available in every project):

```bash
claude mcp add --transport http --scope user agentopus https://api.opus.pro/api/agent-mcp
```

Or scoped to just the current project's local config:

```bash
claude mcp add --transport http agentopus https://api.opus.pro/api/agent-mcp
```

Then sign in. Run `/mcp` inside Claude Code, pick `agentopus`, and choose
**Authenticate**. That opens the Opus OAuth flow in a browser; the token is stored
by Claude Code and refreshed automatically.

Verify:

```bash
claude mcp list
claude mcp get agentopus
```

Before sign-in the status reads `! Needs authentication`; after a successful
OAuth round trip it reads `✓ Connected`.

## Codex CLI

```bash
codex mcp add agentopus --url https://api.opus.pro/api/agent-mcp
codex mcp login agentopus
```

`codex mcp login` opens the same browser OAuth flow. Check with `codex mcp list`.

## Notes

- Sign-in requires a browser on the same machine, so it cannot be completed from a
  headless or remote container — run the login step on your laptop.
- Cloud sandboxes may not have `api.opus.pro` on their network allowlist. If the
  health check fails there with a connection error rather than an auth prompt, the
  egress policy is the cause, not the config.
- Scopes: `project` writes `.mcp.json` (committed, shared), `user` writes to your
  global config, `local` is private to you in one project.
