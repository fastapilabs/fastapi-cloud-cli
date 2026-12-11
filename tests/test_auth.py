import json
import time
from pathlib import Path

from fastapi_cloud_cli.utils.auth import AuthConfig, Identity, write_auth_config

from .utils import USER_TOKEN, create_jwt_token


def test_is_logged_in_with_no_token(temp_auth_config: Path) -> None:
    assert not temp_auth_config.exists()
    assert not Identity().is_logged_in()


def test_is_logged_in_with_token(temp_auth_config: Path) -> None:
    write_auth_config(AuthConfig(access_token=USER_TOKEN))

    assert Identity().is_logged_in()


def test_a_saved_expiry_that_has_passed_is_left_to_the_server(
    logged_in_with_past_saved_expiry: None,
) -> None:
    identity = Identity()

    assert identity.is_logged_in()
    assert identity.user_token == USER_TOKEN


def test_an_expiry_inside_the_token_is_left_to_the_server(
    temp_auth_config: Path,
) -> None:
    past_exp = int(time.time()) - 3600
    token = create_jwt_token({"exp": past_exp, "sub": "test_user"})

    write_auth_config(AuthConfig(access_token=token))

    assert Identity().is_logged_in()


def test_no_expiry_is_saved(temp_auth_config: Path) -> None:
    write_auth_config(AuthConfig(access_token=USER_TOKEN))

    assert json.loads(temp_auth_config.read_text()) == {"access_token": USER_TOKEN}


def test_is_logged_in_with_empty_token(temp_auth_config: Path) -> None:
    write_auth_config(AuthConfig(access_token=""))

    assert not Identity().is_logged_in()
