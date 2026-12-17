# Custom domains

## Inspect a domain

List the app's domains if needed, then look up the exact hostname or domain ID.

```bash
uv run fastapi cloud domains list --app-id APP_ID --json
uv run fastapi cloud domains get DOMAIN --app-id APP_ID --json
```

For zero-downtime setup, run `uv run fastapi cloud domains get DOMAIN --app-id APP_ID` without `--json` to see only the DNS records for the current phase. JSON output can include records for later phases.

Give the user the record type, name, and value to enter at their DNS provider.

## Add a domain

Check whether the hostname already serves production traffic. Ask if this is unclear. JSON mode requires the hostname and exactly one setup mode.

For a new or unused hostname, standard setup returns the records to verify ownership, issue TLS, and route traffic.

```bash
uv run fastapi cloud domains add DOMAIN --app-id APP_ID --standard --json
```

For a live hostname, use zero-downtime setup. Prove ownership first, secure the domain, then switch traffic.

```bash
uv run fastapi cloud domains add DOMAIN --app-id APP_ID --zero-downtime --json
```

After DNS changes, run `domains get` again. FastAPI Cloud automatically rechecks pending and mismatched records during propagation. Report the app, hostname, setup status, and next required DNS action. Share the live HTTPS URL once setup succeeds.

## Restart failed setup

Restart only when `domains get` reports a failed setup and the required DNS records have been checked or corrected. Check the status again after restarting.

```bash
uv run fastapi cloud domains restart DOMAIN --app-id APP_ID --json
```

## Remove a domain

Only remove a domain on explicit request. Inspect the exact domain first and explain that removal deletes the FastAPI Cloud resources for the hostname. DNS records at the provider remain in place.

```bash
uv run fastapi cloud domains remove DOMAIN --app-id APP_ID --yes --json
```

After removal, remind the user to review stale records at their DNS provider.
