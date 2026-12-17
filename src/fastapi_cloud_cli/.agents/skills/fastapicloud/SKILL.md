---
name: fastapicloud
description: Use for FastAPI Cloud tasks with `fastapi deploy` or `fastapi cloud`, including login, linking and deploying apps, CI/CD, troubleshooting builds, reading logs, managing environment variables and secrets, connecting databases and other services, and configuring custom domains.
---

# FastAPI Cloud

Read only the references needed for the task.

- Use [Deployments](references/deploy.md) to create or link an app, deploy a project or monorepo, check deployment status, or set up deploy tokens and GitHub Actions.
- Use [Logs](references/logs.md) to inspect runtime logs, build logs, or build failures.
- Use [Environment variables](references/env.md) to inspect or change named variables and secrets, including when to redeploy.
- Start with [Integrations](references/integrations.md) to connect databases, caches, or other services and inspect provider-managed variables.
- Use [Custom domains](references/domains.md) to configure DNS, check TLS verification, migrate a live hostname, or remove a domain.

## Run the project CLI

Run `uv run fastapi cloud ...` from the project directory. Use `--json` when supported. JSON mode is non-interactive, so supply required arguments and parse stdout even on a nonzero exit. Check the returned error and hint before retrying.

A request to deploy a new project includes creating and linking its app. For an existing app or deployment, use the target the user identified and resolve missing IDs only as needed.

- For a specific app, run `uv run fastapi cloud apps get APP_ID --json`. Its team ID is in `data.app.team_id`.
- For the app linked to the current directory, run `uv run fastapi cloud apps get --json`.
- To find an existing app by name, use `uv run fastapi cloud teams list --json` and `uv run fastapi cloud apps list --team-id TEAM_ID --json`.

Check the target before making changes. Keep inspection requests read-only. Only create, link, deploy, or modify resources when requested. Keep tokens and secrets out of chat, source files, and shell history.

## Authentication

For deployments, `FASTAPI_CLOUD_TOKEN` takes precedence over the user session, so logging in again won't fix an invalid deploy token. App management, logs, and deployment inspection require a user session.

Before starting a login, run `uv run fastapi cloud whoami --json`. If it succeeds, reuse the session unless the user asks to switch accounts.

Never ask the user to paste a token. When troubleshooting CI or authentication, use `data.has_deploy_token` from a successful `whoami` to check whether the deploy token is set.

On `not_logged_in` or `invalid_token`, explain what is blocked. Start the device flow only when the user has authorized login.

Wait for other CLI commands to finish before logging in. Login can revoke the previous token, and a command still using it can clear the new session.

```bash
uv run fastapi cloud auth login --no-open --json
```

Show the user `verification_uri_complete`, or `verification_uri` and `user_code`. Keep `device_code` private. Use it and the returned polling interval (at least 5 seconds) to wait for authorization.

```bash
uv run fastapi cloud auth wait --device-code DEVICE_CODE --interval INTERVAL --timeout 300 --json
```

A declined, expired, or timed-out login preserves the previous session. Ask before starting another attempt.

On a logout request, run `uv run fastapi cloud logout --json`. Check `warnings` even when the command succeeds. If you see `token_not_revoked`, tell the user the CLI removed local credentials and the remote token may remain valid until it expires.

## Missing or incompatible commands

Check the relevant subcommand's `--help` and `uv run fastapi cloud --version` if a command is missing or its output differs from these examples. The `fastapi[standard]` extra provides the CLI. Ask before changing an existing project's dependencies.

- To add the CLI, run `uv add -U "fastapi[standard]"`.
- To update an existing installation, run `uv lock --upgrade-package fastapi --upgrade-package fastapi-cloud-cli`.

FastAPI Cloud CLI 0.28.1 and later require Python 3.11 or newer. Check the project's Python requirement if the resolver selects an older CLI.
