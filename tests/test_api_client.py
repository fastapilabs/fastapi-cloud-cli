from datetime import timedelta
from unittest.mock import patch

import httpx
import pytest
import respx
from agent_detector import DetectionResult
from httpx import Response

from fastapi_cloud_cli import __version__
from fastapi_cloud_cli.api import (
    STREAM_LOGS_MAX_RETRIES,
    APIClient,
    BuildLogLineMessage,
    DeploymentStatus,
    StreamLogError,
    TooManyRetriesError,
    get_http_error_code,
    get_http_error_hint,
)
from tests.utils import build_logs_response


@pytest.fixture
def client() -> httpx.Client:
    """Create an HTTP client for testing."""
    return APIClient()


@pytest.fixture
def deployment_id() -> str:
    return "test-deployment-123"


def test_api_client_reports_high_confidence_agent() -> None:
    detection = DetectionResult("codex", "high", "environment", "CODEX_THREAD_ID")

    with (
        patch(
            "fastapi_cloud_cli.api.client.detect_agent", return_value=detection
        ) as mock_detect_agent,
        APIClient() as client,
    ):
        assert client.headers["User-Agent"] == (
            f"fastapi-cloud-cli/{__version__} AI-Agent/codex"
        )

    mock_detect_agent.assert_called_once_with(minimum_confidence="high")


def test_api_client_omits_unattributed_agent() -> None:
    with (
        patch("fastapi_cloud_cli.api.client.detect_agent", return_value=None),
        APIClient() as client,
    ):
        assert client.headers["User-Agent"] == f"fastapi-cloud-cli/{__version__}"


@pytest.fixture
def logs_route(respx_mock: respx.MockRouter, deployment_id: str) -> respx.Route:
    return respx_mock.get(f"/deployments/{deployment_id}/build-logs")


def test_stream_build_logs_successful(
    logs_route: respx.Route,
    client: APIClient,
    deployment_id: str,
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "Building...", "id": "1"},
                {"type": "message", "message": "Done!", "id": "2"},
                {"type": "complete", "id": "3"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 3

    assert logs[0].type == "message"
    assert logs[0].message == "Building..."

    assert logs[1].type == "message"
    assert logs[1].message == "Done!"

    assert logs[2].type == "complete"


def test_get_http_error_code_returns_network_error() -> None:
    assert (
        get_http_error_code(httpx.NetworkError("Connection failed")) == "network_error"
    )


def test_get_http_error_hint_for_invalid_deploy_token() -> None:
    assert get_http_error_hint("invalid_token", auth_mode="token") == (
        "Make sure FASTAPI_CLOUD_TOKEN contains a valid token."
    )


def test_stream_build_logs_failed(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "Error occurred", "id": "1"},
                {"type": "failed", "id": "2"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == "failed"


@pytest.mark.parametrize("terminal_type", ["complete", "failed"])
def test_stream_build_logs_stop_after_terminal_state(
    logs_route: respx.Route,
    client: APIClient,
    terminal_type: str,
    deployment_id: str,
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "Step 1", "id": "1"},
                {"type": terminal_type, "id": "2"},
                {"type": "message", "message": "This should not appear", "id": "3"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == terminal_type


def test_stream_build_logs_internal_messages_are_skipped(
    logs_route: respx.Route,
    client: APIClient,
    deployment_id: str,
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "heartbeat", "id": "1"},
                {"type": "message", "message": "Continuing...", "id": "2"},
                {"type": "complete", "id": "3"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == "complete"


def test_stream_build_logs_malformed_json_is_skipped(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    content = "\n".join(
        [
            '{"type": "message", "message": "Valid", "id": "1"}',
            "not valid json",
            '{"type": "complete", "id": "2"}',
        ]
    )

    logs_route.mock(return_value=Response(200, content=content))

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == "complete"


def test_stream_build_logs_unknown_log_type_is_skipped(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "unknown_future_type", "id": "1"},
                {"type": "message", "message": "Valid", "id": "2"},
                {"type": "complete", "id": "3"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id))

    # Unknown type should be filtered out
    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == "complete"


@pytest.mark.parametrize(
    "network_error",
    [httpx.NetworkError, httpx.TimeoutException, httpx.RemoteProtocolError],
)
def test_stream_build_logs_network_error_retry(
    logs_route: respx.Route,
    client: APIClient,
    network_error: Exception,
    deployment_id: str,
) -> None:
    # First call fails, second succeeds
    logs_route.side_effect = [
        network_error,
        network_error,
        Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "Success after retry", "id": "1"},
                {"type": "complete", "id": "2"},
            ),
        ),
    ]

    with patch("time.sleep"):
        logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[0].message == "Success after retry"


def test_stream_build_logs_server_error_retry(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.side_effect = [
        Response(500, text="Internal Server Error"),
        Response(
            200,
            content=build_logs_response(
                {"type": "complete", "id": "1"},
            ),
        ),
    ]

    with patch("time.sleep"):
        logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 1
    assert logs[0].type == "complete"


def test_stream_build_logs_client_error_raises_immediately(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.mock(return_value=Response(404, text="Not Found"))

    with pytest.raises(StreamLogError, match="HTTP 404"):
        list(client.stream_build_logs(deployment_id))


def test_stream_build_logs_max_retries_exceeded(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.side_effect = httpx.NetworkError("Connection failed")

    with patch("time.sleep"):
        with pytest.raises(
            TooManyRetriesError,
            match=f"Failed after {STREAM_LOGS_MAX_RETRIES} attempts",
        ):
            list(client.stream_build_logs(deployment_id))


def test_stream_build_logs_empty_lines_are_skipped(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    content = "\n".join(
        [
            "",
            '{"type": "message", "message": "Valid", "id": "1"}',
            "   ",
            '{"type": "complete", "id": "2"}',
            "",
        ]
    )

    logs_route.mock(return_value=Response(200, content=content))

    logs = list(client.stream_build_logs(deployment_id))

    assert len(logs) == 2
    assert logs[0].type == "message"
    assert logs[1].type == "complete"


def test_stream_build_logs_continue_after_timeout(
    respx_mock: respx.MockRouter,
    client: APIClient,
    deployment_id: str,
) -> None:
    for id, last_id in enumerate([None, "1", "2"], start=1):
        params = {"last_id": last_id} if last_id else {}
        message = f"message {id}"

        respx_mock.get(
            f"/deployments/{deployment_id}/build-logs", params__eq=params
        ).mock(
            return_value=Response(
                200,
                content=build_logs_response(
                    {"type": "message", "message": message, "id": str(id)},
                    {"type": "timeout"},
                ),
            )
        )

    respx_mock.get(
        f"/deployments/{deployment_id}/build-logs", params__eq={"last_id": "3"}
    ).mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "message 4", "id": "4"},
                {"type": "complete", "id": "5"},
            ),
        )
    )

    logs = client.stream_build_logs(deployment_id)

    with patch("time.sleep"):
        assert next(logs) == BuildLogLineMessage(message="message 1", id="1")
        assert next(logs) == BuildLogLineMessage(message="message 2", id="2")
        assert next(logs) == BuildLogLineMessage(message="message 3", id="3")
        assert next(logs) == BuildLogLineMessage(message="message 4", id="4")
        assert next(logs).type == "complete"


def test_stream_build_logs_no_follow_stops_after_timeout(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "Step 1", "id": "1"},
                {"type": "timeout"},
            ),
        )
    )

    logs = list(client.stream_build_logs(deployment_id, follow=False))

    assert logs == [BuildLogLineMessage(message="Step 1", id="1")]


def test_stream_build_logs_connection_closed_without_complete_failed_or_timeout(
    logs_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    logs_route.mock(
        return_value=Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "hello", "id": "1"},
            ),
        )
    )

    logs = client.stream_build_logs(deployment_id)

    with patch("time.sleep"), pytest.raises(TooManyRetriesError, match="Failed after"):
        for _ in range(STREAM_LOGS_MAX_RETRIES + 1):
            next(logs)


def test_stream_build_logs_retry_timeout(
    logs_route: respx.Route,
    client: APIClient,
    deployment_id: str,
) -> None:
    clock = [0.0]  # Container with a value to use as a result of time.monotonic() mock

    def responses(request: httpx.Request, route: respx.Route) -> Response:
        clock[0] += timedelta(hours=1).total_seconds()  # Simulate time passing

        return Response(
            200,
            content=build_logs_response(
                {"type": "message", "message": "First", "id": "1"},
            ),
        )

    logs_route.mock(side_effect=responses)

    with (
        patch("time.monotonic", side_effect=lambda: clock[0]),
        patch("time.sleep"),
        pytest.raises(TimeoutError, match="timed out"),
    ):
        list(client.stream_build_logs(deployment_id))


@pytest.fixture
def poll_route(respx_mock: respx.MockRouter, deployment_id: str) -> respx.Route:
    return respx_mock.get(f"/deployments/{deployment_id}")


def test_poll_deployment_status_recovers_from_transient_errors(
    poll_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    call_count = 0

    def handler(request: httpx.Request, route: respx.Route) -> Response:
        nonlocal call_count
        call_count += 1
        if call_count <= 2:
            return Response(500)
        return Response(200, json={"status": "success"})

    poll_route.mock(side_effect=handler)

    with patch("time.sleep"):
        status = client.poll_deployment_status(deployment_id)

    assert status == DeploymentStatus.success
    assert call_count == 3


def test_poll_deployment_status_keeps_polling_on_unknown_status(
    poll_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    poll_route.mock(
        side_effect=[
            Response(200, json={"status": "some_new_status"}),
            Response(200, json={"status": "success"}),
        ]
    )

    with patch("time.sleep"):
        status = client.poll_deployment_status(deployment_id)

    assert status == DeploymentStatus.success
    assert poll_route.call_count == 2


def test_poll_deployment_status_raises_after_max_consecutive_errors(
    poll_route: respx.Route, client: APIClient, deployment_id: str
) -> None:
    poll_route.mock(return_value=Response(500))

    with patch("time.sleep"), pytest.raises(TooManyRetriesError):
        client.poll_deployment_status(deployment_id)


def test_poll_deployment_status_timeout(client: APIClient, deployment_id: str) -> None:
    with (
        patch("fastapi_cloud_cli.api.client.POLL_TIMEOUT", timedelta(seconds=-1)),
        pytest.raises(TimeoutError, match="timed out"),
    ):
        client.poll_deployment_status(deployment_id)


def test_get_deployment_with_persisted_failure(
    respx_mock: respx.MockRouter,
    client: APIClient,
    deployment_id: str,
) -> None:
    deployment = {
        "id": deployment_id,
        "app_id": "123",
        "slug": "demo-build",
        "created_at": "2026-09-10T12:00:00Z",
        "status": "building_image_failed",
        "url": "https://demo.fastapicloud.app",
        "dashboard_url": "https://dashboard.fastapicloud.com/demo-build",
        "failure": {
            "error_code": "future_build_error",
            "error_title": "A new build error",
            "error_message": "Guidance supplied by the backend.",
            "error_hint": "",
        },
    }
    respx_mock.get(f"/deployments/{deployment_id}").respond(200, json=deployment)

    assert client.get_deployment(deployment_id).model_dump(mode="json") == deployment


@pytest.mark.respx
def test_logout_revokes_the_given_token(
    logged_in_cli: None, respx_mock: respx.MockRouter
) -> None:
    logout_route = respx_mock.post(
        "/logout", headers={"Authorization": "Bearer other_token"}
    ).respond(204)

    with APIClient() as client:
        client.logout("other_token")

    assert logout_route.call_count == 1
