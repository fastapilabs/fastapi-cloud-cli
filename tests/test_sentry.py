from collections.abc import Generator
from pathlib import Path
from typing import Any
from unittest.mock import ANY, patch

import pytest
import sentry_sdk

from fastapi_cloud_cli.utils.sentry import SENTRY_DSN, init_sentry

SENTRY_SDK_MAJOR = int(sentry_sdk.VERSION.split(".")[0])

# How each sentry-sdk major version is told not to send user data.
WITHOUT_USER_DATA: dict[str, Any] = (
    {"send_default_pii": False}
    if SENTRY_SDK_MAJOR < 3
    else {"data_collection": {"user_info": False}}
)


@pytest.fixture
def reset_sentry() -> Generator[None, None, None]:
    yield

    sentry_sdk.get_client().close()
    sentry_sdk.get_global_scope().set_client(None)


def test_init_sentry_when_logged_in(logged_in_cli: Path) -> None:
    with patch("fastapi_cloud_cli.utils.sentry.sentry_sdk.init") as mock_init:
        init_sentry()

        mock_init.assert_called_once_with(
            dsn=SENTRY_DSN,
            integrations=[ANY],  # TyperIntegration instance
            **WITHOUT_USER_DATA,
        )


def test_init_sentry_when_deployment_token(
    logged_out_cli: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("FASTAPI_CLOUD_TOKEN", "deployment-token")
    with patch("fastapi_cloud_cli.utils.sentry.sentry_sdk.init") as mock_init:
        init_sentry()

        mock_init.assert_called_once_with(
            dsn=SENTRY_DSN,
            integrations=[ANY],  # TyperIntegration instance
            **WITHOUT_USER_DATA,
        )


def test_init_sentry_when_logged_out(logged_out_cli: Path) -> None:
    with patch("fastapi_cloud_cli.utils.sentry.sentry_sdk.init") as mock_init:
        init_sentry()

        mock_init.assert_not_called()


def test_init_sentry_turns_off_user_data_in_the_installed_sentry_sdk(
    logged_in_cli: Path, monkeypatch: pytest.MonkeyPatch, reset_sentry: None
) -> None:
    # Not mocked: sentry-sdk raises on an option it doesn't know.
    monkeypatch.setattr("fastapi_cloud_cli.utils.sentry.SENTRY_DSN", None)

    init_sentry()

    options = sentry_sdk.get_client().options
    if SENTRY_SDK_MAJOR < 3:
        assert options["send_default_pii"] is False
    else:
        assert options["data_collection"]["user_info"] is False
