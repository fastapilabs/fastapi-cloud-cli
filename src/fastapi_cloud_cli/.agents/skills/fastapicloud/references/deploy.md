# Deployments

## Prepare the app

Check the project's `pyproject.toml` for FastAPI and review `.fastapicloudignore` and `.gitignore` for secrets or large files that might be uploaded.

Check for a local link in `.fastapicloud/cloud.json` at the upload root. If the project is already linked, the user identified an existing app, or `FASTAPI_CLOUD_APP_ID` is set, skip app creation.

## First deployment

Interactive `fastapi deploy` defaults to creating and linking a new app. In JSON mode, create and link it explicitly before deploying.

Use the requested team. If the team is unknown, run `uv run fastapi cloud teams list --json`. Use the only team available or ask the user to choose if there are several.

For `APP_NAME`, use the name the user requested. Otherwise, prefer `project.name` from the app's `pyproject.toml`. If that name is missing or generic, use the project directory name.

```bash
uv run fastapi cloud apps create --team-id TEAM_ID --name APP_NAME --link --path . --json
```

For a monorepo, add `--directory DIRECTORY` to select the directory containing `pyproject.toml` relative to the upload root. Keep `--path .` to write the link at the root.

## Deploy

Deploy from the linked directory. For a one-time deployment to an existing app from an unlinked directory, pass `--app-id APP_ID` or use `FASTAPI_CLOUD_APP_ID`. If an explicit ID conflicts with the link, resolve the mismatch with the user before changing the link.

```bash
uv run fastapi cloud deploy . --json
```

For `invalid_input`, follow the CLI hint. Check for an empty upload, a path pointing at the home directory, or a missing configured app directory. For a missing directory, deploy from the root containing it. Use `--force` only on explicit request because it bypasses the home and app directory checks.

## Verify the deployment

`deploy --json` returns immediately after submission. Unless the user requested submission only, use `data.deployment_id` and `data.app_id` to check progress until the deployment reaches a terminal state.

```bash
uv run fastapi cloud deployments get DEPLOYMENT_ID --app-id APP_ID --json
```

Interpret `data.deployment.status` as follows.

- `success`, `verifying_skipped`, `scaled_to_zero`, and `scaling_from_zero` indicate success.
- A status containing `failed`, or one of `upload_cancelled`, `build_skipped_filtered`, `build_skipped_superseded`, `deploying_skipped`, `degraded`, `degraded_oom`, or `expired`, ends the deployment without success.
- `unknown` means the CLI cannot interpret the status. Check the installed version before retrying.
- For other statuses, keep checking unless verification is blocked.

In text mode, use `--no-wait` only when the user asks to submit without waiting for the result. A waiting deploy exits with code 1 on failure. Exit code 3 means the final status is unconfirmed. Check the deployment before retrying, including in CI.

Report the deployment ID and last known status. Share the deployment URL (`data.url` from `deploy --json`) on success or the dashboard URL (`data.dashboard_url`) if the deployment failed or its status is unconfirmed.

On failure, surface the title, message, and any hint in `data.deployment.failure`. Follow the logs reference for build details if needed.

## Manage apps and links

- Create an app without changing the local link with `uv run fastapi cloud apps create --team-id TEAM_ID --name APP_NAME --json`.
- Link an existing app with `uv run fastapi cloud link APP_ID --path . --json`. This writes `.fastapicloud/cloud.json`. Use `--force` only to replace a known stale link.
- Unlink the directory with `uv run fastapi cloud unlink --path . --json`. This removes only the local `.fastapicloud/cloud.json` file and leaves the remote app intact.
- For a requested directory change, inspect `data.app.directory` with `apps get` first, then run `uv run fastapi cloud apps update APP_ID --directory DIRECTORY --json`.

## Deploy tokens and CI

CI uses a deploy token in `FASTAPI_CLOUD_TOKEN`. Review existing tokens with `uv run fastapi cloud tokens list --app-id APP_ID --json`. Only create or delete a token on request. The secret is available once. Use `--output-file` to store it securely outside the repository and `--expires-in-days N` to limit its lifetime.

```bash
uv run fastapi cloud tokens create --app-id APP_ID --name NAME --output-file PATH --json
uv run fastapi cloud tokens delete TOKEN_ID --app-id APP_ID --json
```

For GitHub Actions, preview the workflow with `uv run fastapi cloud ci print-workflow --json`. Add `--branch BRANCH` to choose a branch.

For a requested setup, check the GitHub `origin` remote and `git`. Setting secrets also requires `gh`. Before running `ci setup --json`, explain that it writes `.github/workflows/deploy.yml`, creates a deploy token, and sets the GitHub Actions secrets `FASTAPI_CLOUD_TOKEN` and `FASTAPI_CLOUD_APP_ID` without prompting for confirmation.

```bash
uv run fastapi cloud ci setup --json
```

Use `--workflow-only` or `--secrets-only` for a partial setup. For native GitHub auto-deploys, link the repository in the app's FastAPI Cloud dashboard settings.
