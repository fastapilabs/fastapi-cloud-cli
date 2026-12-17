# Environment variables and secrets

## Inspect configuration

Use the linked project directory or replace `--path .` with `--app-id APP_ID` for a specific app.

```bash
uv run fastapi cloud env list --path . --json
uv run fastapi cloud env get NAME --path . --json
```

The CLI hides secret values. For a configuration check, use the variable name and `is_secret` flag. Only search local files or history for credentials if the user requests that audit.

For variables managed by a connected resource, use the integrations reference. The CLI blocks direct changes to those variables.

## Set or delete a variable

`env set` creates or updates a variable. Inspect the existing variable first. Its secret status is preserved on update. If the existing variable is non-secret, `--secret` cannot convert it. Stop before passing a secret value. Replacing the variable requires explicit approval to delete it first. Have the replacement ready and use `--no-redeploy` for the deletion.

For a new secret, supply the value through standard input and verify `data.is_secret` in the result.

```bash
uv run fastapi cloud env set NAME --value-stdin --secret --path . --json
```

For a non-secret value, pass it as an argument.

```bash
uv run fastapi cloud env set NAME VALUE --path . --json
```

For a requested deletion, confirm the target name. Deleting an absent variable also succeeds.

```bash
uv run fastapi cloud env delete NAME --path . --yes --json
```

Both commands request a redeploy by default. Add `--no-redeploy` to save changes for later or to batch intermediate changes before one final redeploy. Saved changes take effect on the next deployment.

If the task includes verifying the running app, check the deployment status and relevant runtime logs. A successful configuration change only confirms that the value was saved or deleted.
