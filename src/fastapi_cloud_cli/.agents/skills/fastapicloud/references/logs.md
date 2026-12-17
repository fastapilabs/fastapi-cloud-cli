# Logs

For live runtime or build logs, use `--follow --json` and parse one JSON object per line. Use `--no-follow --json` for a single response.

## Runtime logs

For recent logs from the linked app, use a bounded query. To target a specific app, replace the path `.` with `--app-id APP_ID`.

```bash
uv run fastapi cloud logs . --no-follow --tail 100 --since 30m --json
```

For the latest log timestamp, request one line first.

```bash
uv run fastapi cloud logs . --no-follow --tail 1 --json
```

If the result is empty, widen `--since` gradually through `30m`, `24h`, `7d`, and `30d`. If the CLI rejects a window that exceeds the plan's retention limit, retry with the reported limit and stop widening the window.

Report the widest window successfully checked if there are no matching lines. Otherwise, share the timestamp or relevant lines, redacting sensitive values.

## Build logs

Use the deployment ID the user supplied. If they ask about the latest build, find it with `uv run fastapi cloud deployments list --app-id APP_ID --json`.

```bash
uv run fastapi cloud deployments build-logs DEPLOYMENT_ID --no-follow --json
```

A failed build can return valid JSON with exit code 1. Inspect `data.failed` and `data.failure` even when `data.logs` is empty. Failure details can outlive the logs.

When available, report `error_title`, `error_message`, and any non-empty `error_hint`. Include `error_code` when useful. If failure guidance is absent, base the diagnosis on the reported state and available logs.

For a deployment health question, follow the deployments reference to check the final status. A successful build alone leaves the runtime status unconfirmed.
