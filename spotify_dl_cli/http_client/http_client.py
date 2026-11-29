from contextlib import AbstractContextManager
from functools import partial
from pathlib import Path
from typing import Callable, Self, TextIO

import httpx

from spotify_dl_cli.http_client.consts import BASE_HEADERS
from spotify_dl_cli.http_client.logger import log_request, log_response


class HttpClient:
    def __init__(
        self,
        bearer_getter: Callable[[], str] | None,
        client_token_getter: Callable[[], str] | None,
        log_filename: Path | None = None,
    ):
        self._bearer_getter = bearer_getter
        self._client_token_getter = client_token_getter
        self._log_file: TextIO | None = None

        self._http_client = httpx.Client(
            http2=True,
            headers=httpx.Headers(BASE_HEADERS),
            event_hooks={
                "request": [self._prepare_request],
                "response": [],
            },
        )

        if log_filename is not None:
            self._log_file = open(log_filename, mode="a", buffering=1)

            self._http_client.event_hooks["request"].append(partial(log_request, self._log_file))
            self._http_client.event_hooks["response"].append(partial(log_response, self._log_file))

    def __enter__(self) -> Self:
        return self

    def _prepare_request(self, request: httpx.Request) -> None:
        url = request.url
        request.headers["origin"] = f"{url.scheme}://{url.netloc.decode('ascii')}"

        bearer = self._bearer_getter() if self._bearer_getter else None
        client_token = self._client_token_getter() if self._client_token_getter else None

        if bearer:
            request.headers["authorization"] = f"Bearer {bearer}"
        else:
            request.headers.pop("authorization", None)

        if client_token:
            request.headers["client-token"] = client_token
        else:
            request.headers.pop("client-token", None)

    def get_protobuf(self, url: str) -> bytes:
        resp = self._http_client.get(
            url,
            headers={"accept": "application/x-protobuf"},
        )
        resp.raise_for_status()
        return resp.content

    def post_protobuf(self, url: str, payload: bytes) -> httpx.Response:
        resp = self._http_client.post(
            url,
            content=payload,
            headers={"content-type": "application/x-protobuf"},
        )
        resp.raise_for_status()
        return resp

    def post_form(self, url: str, payload: bytes) -> httpx.Response:
        resp = self._http_client.post(
            url,
            content=payload,
            headers={"content-type": "application/x-www-form-urlencoded"},
        )
        resp.raise_for_status()
        return resp

    def head(self, url: str) -> httpx.Response:
        resp = self._http_client.head(url)
        resp.raise_for_status()
        return resp

    def stream(self, url: str, range_: str | None = None) -> AbstractContextManager[httpx.Response]:
        return self._http_client.stream(
            "GET",
            url,
            headers={"range": range_} if range_ is not None else None,
        )

    def get(self, url: str) -> httpx.Response:
        resp = self._http_client.get(url)
        resp.raise_for_status()
        return resp

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def close(self) -> None:
        try:
            self._http_client.close()
        finally:
            if self._log_file is not None:
                self._log_file.close()
