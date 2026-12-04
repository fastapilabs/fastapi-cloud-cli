from typing import Any

import sentry_sdk
from sentry_sdk.integrations.typer import TyperIntegration

from fastapi_cloud_cli.utils.auth import Identity

SENTRY_DSN = "https://230250605ea4b58a0b69c768e9ec1168@o4506985151856640.ingest.us.sentry.io/4508449198899200"


def _without_user_data() -> dict[str, Any]:
    # sentry-sdk 3 replaced `send_default_pii` with `data_collection`, and
    # collects user info unless told not to. Apps can still pin sentry-sdk 2.
    if int(sentry_sdk.VERSION.split(".")[0]) < 3:
        return {"send_default_pii": False}

    return {"data_collection": {"user_info": False}}


def init_sentry() -> None:
    """Initialize Sentry error tracking only if user is logged in or has a deploy token."""
    identity = Identity()

    if not (identity.is_logged_in() or identity.has_deploy_token()):
        return

    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[TyperIntegration()],
        **_without_user_data(),
    )
