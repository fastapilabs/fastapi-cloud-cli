import json
from pathlib import Path
from unittest.mock import patch

import httpx
import pytest
import respx
from httpx import Response
from inline_snapshot import snapshot
from typer.testing import CliRunner

from fastapi_cloud_cli.cli import app
from fastapi_cloud_cli.config import Settings
from tests.utils import USER_TOKEN, SnapshotCliRunner

runner = CliRunner()
snapshot_runner = SnapshotCliRunner()

assets_path = Path(__file__).parent / "assets"


@pytest.mark.respx
def test_shows_a_message_if_something_is_wrong(
    logged_out_cli: None, respx_mock: respx.MockRouter, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(return_value=Response(500))

        result = runner.invoke(app, ["login"])

        assert result.exit_code == 1
        assert (
            "Something went wrong while contacting the FastAPI Cloud server."
            in result.output
        )

        assert not mock_open.called


@pytest.mark.respx
def test_full_login(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )
        respx_mock.post(
            "/token",
            data={
                "device_code": "5678",
                "client_id": settings.client_id,
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            },
        ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

        # Verify no auth file exists before login
        assert not temp_auth_config.exists()

        result = runner.invoke(app, ["login"])

        assert result.exit_code == 0
        assert mock_open.called
        assert mock_open.call_args.args == ("http://test.com/device?code=query-code",)
        assert "Opening http://test.com/device?code=query-code" in result.output
        assert "Now you are logged in!" in result.output

        # Verify auth file was created with correct content
        assert json.loads(temp_auth_config.read_text()) == {
            "access_token": "test_token_1234"
        }


@pytest.mark.respx
def test_login_does_not_save_the_token_expiry(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    respx_mock.post(
        "/device/code",
        data={"client_id": settings.client_id},
    ).mock(
        return_value=Response(
            200,
            json={
                "verification_uri_complete": "http://test.com/device?code=query-code",
                "verification_uri": "http://test.com",
                "user_code": "manual-code",
                "device_code": "5678",
            },
        )
    )
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(
        return_value=Response(
            200,
            json={
                "access_token": "test_token_1234",
                "token_type": "bearer",
                "expires_in": 691190,
            },
        )
    )

    with patch("fastapi_cloud_cli.commands.login.typer.launch"):
        result = runner.invoke(app, ["login"])

    assert result.exit_code == 0

    # FastAPI Cloud extends a login while it's used, so the lifetime it had
    # at login says nothing later.
    assert json.loads(temp_auth_config.read_text()) == {
        "access_token": "test_token_1234"
    }


@pytest.mark.respx
def test_cloud_auth_login_alias_uses_interactive_login(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )
        respx_mock.post(
            "/token",
            data={
                "device_code": "5678",
                "client_id": settings.client_id,
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            },
        ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

        result = runner.invoke(app, ["cloud", "auth", "login", "--no-open"])

        assert result.exit_code == 0
        assert "Open http://test.com/device?code=query-code" in result.output
        assert "enter code" not in result.output
        assert "manual-code" not in result.output
        mock_open.assert_not_called()
        assert temp_auth_config.exists()
        assert '"access_token":"test_token_1234"' in temp_auth_config.read_text()


@pytest.mark.respx
def test_cloud_login_json_returns_authorization_data(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )

        result = runner.invoke(app, ["cloud", "login", "--json"])

        assert result.exit_code == 0
        assert json.loads(result.stdout) == {
            "data": {
                "verification_uri": "http://test.com",
                "verification_uri_complete": ("http://test.com/device?code=query-code"),
                "user_code": "manual-code",
                "device_code": "5678",
                "interval": 5,
            }
        }
        mock_open.assert_not_called()
        assert not temp_auth_config.exists()


@pytest.mark.respx
def test_top_level_login_json_returns_authorization_data(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )

        result = runner.invoke(app, ["login", "--json"])

        assert result.exit_code == 0
        assert json.loads(result.stdout) == {
            "data": {
                "verification_uri": "http://test.com",
                "verification_uri_complete": ("http://test.com/device?code=query-code"),
                "user_code": "manual-code",
                "device_code": "5678",
                "interval": 5,
            }
        }
        mock_open.assert_not_called()
        assert not temp_auth_config.exists()


def test_auth_start_is_not_supported(logged_in_cli: None) -> None:
    result = runner.invoke(app, ["cloud", "auth", "start"])

    assert result.exit_code != 0
    assert "No such command 'start'" in result.output


@pytest.mark.respx
def test_auth_login_as_json_returns_authorization_data(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )

        result = runner.invoke(app, ["cloud", "auth", "login", "--json"])

        assert result.exit_code == 0
        assert json.loads(result.stdout) == {
            "data": {
                "verification_uri": "http://test.com",
                "verification_uri_complete": ("http://test.com/device?code=query-code"),
                "user_code": "manual-code",
                "device_code": "5678",
                "interval": 5,
            }
        }
        mock_open.assert_not_called()
        assert not temp_auth_config.exists()


@pytest.mark.respx
def test_auth_wait_as_json_writes_auth_config(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

    result = runner.invoke(
        app, ["cloud", "auth", "wait", "--device-code", "5678", "--json"]
    )

    assert result.exit_code == 0
    assert json.loads(result.stdout) == {
        "data": {"authenticated": True, "auth_mode": "user"}
    }
    assert temp_auth_config.exists()
    assert '"access_token":"test_token_1234"' in temp_auth_config.read_text()


@pytest.mark.respx
def test_auth_wait_shows_login_title(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

    result = runner.invoke(app, ["cloud", "auth", "wait", "--device-code", "5678"])

    assert result.exit_code == 0
    assert "Login to FastAPI Cloud" in result.output
    assert temp_auth_config.exists()


@pytest.mark.respx
def test_full_login_with_no_open_shows_manual_authorization_details(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": (
                        "http://test.com/device?code=query-code"
                    ),
                    "verification_uri": "http://test.com",
                    "user_code": "manual-code",
                    "device_code": "5678",
                },
            )
        )
        respx_mock.post(
            "/token",
            data={
                "device_code": "5678",
                "client_id": settings.client_id,
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            },
        ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

        result = runner.invoke(app, ["cloud", "login", "--no-open"])

        assert result.exit_code == 0
        assert "Open http://test.com/device?code=query-code" in result.output
        assert "enter code" not in result.output
        assert "manual-code" not in result.output
        mock_open.assert_not_called()
        assert temp_auth_config.exists()


@pytest.mark.respx
def test_auth_wait_json_timeout_returns_error_envelope(
    respx_mock: respx.MockRouter,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(400, json={"error": "authorization_pending"}))

    with patch(
        "fastapi_cloud_cli.commands._flow.time.monotonic",
        side_effect=[0.0, 11.0],
    ):
        result = runner.invoke(
            app,
            [
                "cloud",
                "auth",
                "wait",
                "--device-code",
                "5678",
                "--timeout",
                "10",
                "--json",
            ],
        )

    assert result.exit_code == 1
    assert json.loads(result.stdout) == {
        "error": {
            "code": "timeout",
            "message": "Login timed out before authorization completed.",
            "hint": "Try again with a longer --timeout value.",
        }
    }
    assert not temp_auth_config.exists()


@pytest.mark.respx
def test_auth_wait_json_expired_code_returns_error_envelope(
    respx_mock: respx.MockRouter,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(400, json={"error": "expired_token"}))

    result = runner.invoke(
        app,
        ["cloud", "auth", "wait", "--device-code", "5678", "--json"],
    )

    assert result.exit_code == 1
    assert json.loads(result.stdout) == {
        "error": {
            "code": "timeout",
            "message": "The login request expired before authorization completed.",
            "hint": "Run `fastapi cloud login` again.",
        }
    }
    assert not temp_auth_config.exists()


@pytest.mark.respx
def test_auth_wait_json_cancel_returns_error_envelope(
    temp_auth_config: Path,
) -> None:
    with patch(
        "fastapi_cloud_cli.commands._flow.fetch_access_token",
        side_effect=KeyboardInterrupt,
    ):
        result = runner.invoke(
            app,
            [
                "cloud",
                "auth",
                "wait",
                "--device-code",
                "5678",
                "--json",
            ],
        )

    assert result.exit_code == 1
    assert json.loads(result.stdout) == {
        "error": {
            "code": "cancelled",
            "message": "Login cancelled before authorization completed.",
            "hint": "Run `fastapi cloud auth wait --json` again to retry.",
        }
    }
    assert not temp_auth_config.exists()


@pytest.mark.respx
@pytest.mark.parametrize(
    "command", [["login"], ["cloud", "login"], ["cloud", "auth", "login"]]
)
def test_login_shows_authorization_declined(
    command: list[str],
    respx_mock: respx.MockRouter,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post("/device/code", data={"client_id": settings.client_id}).respond(
        200,
        json={
            "verification_uri_complete": "http://test.com/device?code=query-code",
            "verification_uri": "http://test.com",
            "user_code": "manual-code",
            "device_code": "5678",
        },
    )
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).respond(400, json={"error": "access_denied"})

    result = SnapshotCliRunner().invoke(app, [*command, "--no-open"])

    assert result.exit_code == 1
    assert result.output == snapshot("""\
FastAPI Cloud

🔐 Login to FastAPI Cloud

   Open http://test.com/device?code=query-code

 ✗ error: Login authorization was declined.

   hint: Run `fastapi cloud login` again and approve the authorization request.\
""")
    assert not temp_auth_config.exists()


@pytest.mark.respx
def test_auth_wait_shows_authorization_declined(
    respx_mock: respx.MockRouter,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).respond(400, json={"error": "access_denied"})

    result = SnapshotCliRunner().invoke(
        app, ["cloud", "auth", "wait", "--device-code", "5678"]
    )

    assert result.exit_code == 1
    assert result.output == snapshot("""\
FastAPI Cloud

🔐 Login to FastAPI Cloud

 ✗ error: Login authorization was declined.

   hint: Run `fastapi cloud login` again and approve the authorization request.\
""")
    assert not temp_auth_config.exists()


@pytest.mark.respx
@pytest.mark.parametrize("pending_first", [False, True])
def test_auth_wait_json_authorization_declined_returns_error_envelope(
    pending_first: bool,
    respx_mock: respx.MockRouter,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    responses = []
    if pending_first:
        responses.append(Response(400, json={"error": "authorization_pending"}))
    responses.append(Response(400, json={"error": "access_denied"}))
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(side_effect=responses)

    with patch("fastapi_cloud_cli.commands._flow.time.sleep") as mock_sleep:
        result = runner.invoke(
            app, ["cloud", "auth", "wait", "--device-code", "5678", "--json"]
        )

    assert result.exit_code == 1
    assert json.loads(result.stdout) == {
        "error": {
            "code": "permission_denied",
            "message": "Login authorization was declined.",
            "hint": "Run `fastapi cloud login` again and approve the authorization request.",
        }
    }
    assert result.stderr == ""
    if pending_first:
        mock_sleep.assert_called_once_with(5)
    else:
        mock_sleep.assert_not_called()
    assert not temp_auth_config.exists()


@pytest.mark.respx
def test_fetch_access_token_uses_default_timeout(
    respx_mock: respx.MockRouter, settings: Settings
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import (
        LoginTimeoutError,
        fetch_access_token,
    )

    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(400, json={"error": "authorization_pending"}))

    with (
        patch(
            "fastapi_cloud_cli.commands._flow.time.monotonic",
            side_effect=[0.0, 301.0],
        ),
        patch(
            "fastapi_cloud_cli.commands._flow.time.sleep",
            side_effect=AssertionError("sleep should not run after timeout"),
        ),
    ):
        with APIClient() as client:
            with pytest.raises(LoginTimeoutError):
                fetch_access_token(client, "test_device_code", 5)


@pytest.mark.respx
def test_full_login_with_deploy_token_set(
    respx_mock: respx.MockRouter, temp_auth_config: Path, settings: Settings
) -> None:
    with patch("fastapi_cloud_cli.commands.login.typer.launch") as mock_open:
        respx_mock.post(
            "/device/code",
            data={"client_id": settings.client_id},
        ).mock(
            return_value=Response(
                200,
                json={
                    "verification_uri_complete": "http://test.com",
                    "verification_uri": "http://test.com",
                    "user_code": "1234",
                    "device_code": "5678",
                },
            )
        )
        respx_mock.post(
            "/token",
            data={
                "device_code": "5678",
                "client_id": settings.client_id,
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            },
        ).mock(return_value=Response(200, json={"access_token": "test_token_1234"}))

        # Verify no auth file exists before login
        assert not temp_auth_config.exists()

        result = runner.invoke(
            app,
            ["login"],
            env={"FASTAPI_CLOUD_TOKEN": "test_deploy_token"},  # Should be ignored
        )

        assert result.exit_code == 0
        assert mock_open.called
        assert mock_open.call_args.args == ("http://test.com",)

        # Verify the warning message is shown
        assert "You have FASTAPI_CLOUD_TOKEN environment variable set." in result.output
        assert "This token will take precedence over the user token" in result.output

        assert "Now you are logged in!" in result.output

        # Verify auth file was created with correct content
        assert temp_auth_config.exists()
        assert '"access_token":"test_token_1234"' in temp_auth_config.read_text()


@pytest.mark.respx
def test_fetch_access_token_success_immediately(
    respx_mock: respx.MockRouter, settings: Settings
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import fetch_access_token

    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(200, json={"access_token": "test_token_success"}))

    with APIClient() as client:
        token = fetch_access_token(client, "test_device_code", 5)

    assert token.access_token == "test_token_success"


@pytest.mark.respx
def test_fetch_access_token_authorization_pending_then_success(
    respx_mock: respx.MockRouter,
    settings: Settings,
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import fetch_access_token

    # First call returns authorization pending, second call succeeds
    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(
        side_effect=[
            Response(400, json={"error": "authorization_pending"}),
            Response(200, json={"access_token": "test_token_after_pending"}),
        ]
    )

    with patch("fastapi_cloud_cli.commands._flow.time.sleep") as mock_sleep:
        with APIClient() as client:
            token = fetch_access_token(client, "test_device_code", 3)

        assert token.access_token == "test_token_after_pending"
        mock_sleep.assert_called_once_with(3)


@pytest.mark.respx
def test_fetch_access_token_waits_longer_after_slow_down(
    respx_mock: respx.MockRouter,
    settings: Settings,
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import fetch_access_token

    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(
        side_effect=[
            Response(400, json={"error": "slow_down"}),
            Response(400, json={"error": "authorization_pending"}),
            Response(200, json={"access_token": "test_token_after_slow_down"}),
        ]
    )

    with patch("fastapi_cloud_cli.commands._flow.time.sleep") as mock_sleep:
        with APIClient() as client:
            token = fetch_access_token(client, "test_device_code", 3)

    assert token.access_token == "test_token_after_slow_down"
    assert [call.args for call in mock_sleep.call_args_list] == [(8,), (8,)]


@pytest.mark.respx
def test_fetch_access_token_handles_unknown_oauth_error(
    respx_mock: respx.MockRouter,
    settings: Settings,
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import fetch_access_token

    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(400, json={"error": "unknown_error"}))

    with APIClient() as client:
        with pytest.raises(httpx.HTTPStatusError):
            fetch_access_token(client, "test_device_code", 5)


@pytest.mark.respx
def test_fetch_access_token_handles_500_error(
    respx_mock: respx.MockRouter, settings: Settings
) -> None:
    from fastapi_cloud_cli.api import APIClient
    from fastapi_cloud_cli.commands._flow import fetch_access_token

    respx_mock.post(
        "/token",
        data={
            "device_code": "test_device_code",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(500))

    with APIClient() as client:
        with pytest.raises(httpx.HTTPStatusError):
            fetch_access_token(client, "test_device_code", 5)


@pytest.mark.respx
def test_login_replaces_stored_token(
    respx_mock: respx.MockRouter,
    logged_in_cli: None,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post(
        "/device/code",
        data={"client_id": settings.client_id},
    ).mock(
        return_value=Response(
            200,
            json={
                "verification_uri_complete": "http://test.com/device?code=query-code",
                "verification_uri": "http://test.com",
                "user_code": "manual-code",
                "device_code": "5678",
            },
        )
    )
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=Response(200, json={"access_token": "new_token"}))
    logout_route = respx_mock.post(
        "/logout", headers={"Authorization": f"Bearer {USER_TOKEN}"}
    ).mock(return_value=Response(204))

    result = snapshot_runner.invoke(app, ["login", "--no-open"])

    assert result.exit_code == 0
    assert result.output == snapshot("""\
FastAPI Cloud

🔐 Login to FastAPI Cloud

   Open http://test.com/device?code=query-code

   Now you are logged in! 🚀\
""")
    assert json.loads(temp_auth_config.read_text()) == {"access_token": "new_token"}
    assert logout_route.call_count == 1


def _mock_device_login(
    respx_mock: respx.MockRouter, settings: Settings, token_response: Response
) -> None:
    respx_mock.post("/device/code", data={"client_id": settings.client_id}).respond(
        200,
        json={
            "verification_uri_complete": "http://test.com/device?code=query-code",
            "verification_uri": "http://test.com",
            "user_code": "manual-code",
            "device_code": "5678",
        },
    )
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).mock(return_value=token_response)


@pytest.mark.respx
@pytest.mark.parametrize(
    "logout_response",
    [Response(401), Response(500), httpx.ConnectError("Connection refused")],
)
def test_login_succeeds_when_the_replaced_login_is_not_revoked(
    logout_response: Response | httpx.HTTPError,
    respx_mock: respx.MockRouter,
    logged_in_cli: None,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    _mock_device_login(
        respx_mock, settings, Response(200, json={"access_token": "new_token"})
    )
    logout_route = respx_mock.post("/logout").mock(side_effect=[logout_response])

    result = runner.invoke(app, ["login", "--no-open"])

    assert result.exit_code == 0
    assert "Now you are logged in!" in result.output
    assert logout_route.call_count == 1
    assert json.loads(temp_auth_config.read_text())["access_token"] == "new_token"


@pytest.mark.respx
def test_login_revokes_a_login_whose_saved_expiry_has_passed(
    respx_mock: respx.MockRouter,
    logged_in_with_past_saved_expiry: None,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    # The saved expiry doesn't say whether the login still works.
    _mock_device_login(
        respx_mock, settings, Response(200, json={"access_token": "new_token"})
    )
    logout_route = respx_mock.post(
        "/logout", headers={"Authorization": f"Bearer {USER_TOKEN}"}
    ).mock(return_value=Response(204))

    result = runner.invoke(app, ["login", "--no-open"])

    assert result.exit_code == 0
    assert logout_route.call_count == 1
    assert json.loads(temp_auth_config.read_text()) == {"access_token": "new_token"}


@pytest.mark.respx
def test_declined_login_keeps_the_saved_login(
    respx_mock: respx.MockRouter,
    logged_in_cli: None,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    # No /logout route: respx fails any request to it.
    _mock_device_login(
        respx_mock, settings, Response(400, json={"error": "access_denied"})
    )

    result = runner.invoke(app, ["login", "--no-open"])

    assert result.exit_code == 1
    assert "Login authorization was declined." in result.output
    assert json.loads(temp_auth_config.read_text())["access_token"] == USER_TOKEN


@pytest.mark.respx
def test_auth_wait_revokes_the_replaced_login(
    respx_mock: respx.MockRouter,
    logged_in_cli: None,
    temp_auth_config: Path,
    settings: Settings,
) -> None:
    respx_mock.post(
        "/token",
        data={
            "device_code": "5678",
            "client_id": settings.client_id,
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
        },
    ).respond(200, json={"access_token": "new_token"})
    logout_route = respx_mock.post(
        "/logout", headers={"Authorization": f"Bearer {USER_TOKEN}"}
    ).respond(204)

    result = runner.invoke(
        app, ["cloud", "auth", "wait", "--device-code", "5678", "--json"]
    )

    assert result.exit_code == 0
    assert logout_route.call_count == 1
    assert json.loads(temp_auth_config.read_text())["access_token"] == "new_token"
