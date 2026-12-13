import os
import time
from pathlib import Path
from subprocess import DEVNULL, PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_server(server_url: str, process: Popen, timeout: float = 15) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with status {process.returncode}")
        try:
            response = requests.get(server_url, timeout=0.5)
            if response.ok and response.text.startswith("Server is online."):
                return
        except requests.RequestException:
            pass
        time.sleep(0.1)
    raise RuntimeError(f"Java server did not become ready at {server_url}")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_for_tests(self, tmp_path_factory):
        external_url = os.getenv("SERVER_URL")
        if external_url:
            yield external_url
            return

        jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
        server_url = "http://127.0.0.1:7000"
        with Popen(
            ["java", "-jar", str(jar)],
            cwd=tmp_path_factory.mktemp("java-server"),
            stdin=PIPE,
            stdout=DEVNULL,
            stderr=DEVNULL,
            text=True,
        ) as process:
            try:
                _wait_server(server_url, process)
                yield server_url
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.communicate()

    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)
