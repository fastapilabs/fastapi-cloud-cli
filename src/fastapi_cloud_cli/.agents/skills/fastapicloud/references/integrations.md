# Integrations

## Choose a provider

For a request to connect a database, cache, or observability service, check the providers available to the app's team first. For an explicit app ID, use its `data.app.team_id` from `apps get` and add `--team-id TEAM_ID`. Otherwise the CLI uses the linked app's team.

```bash
uv run fastapi cloud integrations providers list --json
```

Use the returned availability and connection status. Providers can include Neon, Redis Cloud, Supabase, and Logfire. Exclude providers marked as coming soon. If several providers fit a request such as PostgreSQL, show the available choices and ask which to use.

Use a managed connection when available. Offer manual environment variables if the service lacks an integration or the user requests manual configuration.

## Inspect connected resources

Use the linked app or supply `--app-id APP_ID`. Resolve the exact resource ID before inspecting or disconnecting it.

```bash
uv run fastapi cloud integrations resources list --app-id APP_ID --json
uv run fastapi cloud integrations resources get RESOURCE_ID --app-id APP_ID --json
```

Resource details include provider metadata, a console URL, and the names of managed environment variables. Their values stay private.

## Connect a resource

```bash
uv run fastapi cloud integrations resources connect --app-id APP_ID --json
```

Give the user `data.connect_url` to select and authorize the resource in the dashboard. Once they finish, run `resources list` again and verify the requested connection before reporting success.

## Disconnect a resource

Only disconnect on explicit request. First inspect the resource and explain which managed variables the app will lose, using `data.resource.environment_variables`. The resource itself remains with the provider.

```bash
uv run fastapi cloud integrations resources disconnect RESOURCE_ID --app-id APP_ID --yes --json
```

Report the disconnected resource ID and the affected variable names from the earlier inspection.
