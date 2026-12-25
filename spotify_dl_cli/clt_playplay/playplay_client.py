import logging
import time
from urllib.parse import urljoin

from spotify_dl_cli.http_client.http_client import HttpClient
from spotify_dl_cli.keyemu.consts import PLAYPLAY_TOKEN

from .playplay_pb2 import (
    ContentType,
    Interactivity,
    PlayPlayLicenseRequest,
    PlayPlayLicenseResponse,
)

logger = logging.getLogger(__name__)


class PlayplayClient:
    _ENDPOINT_PATH = "/playplay/v1/key"

    def __init__(self, sp_client_base: str, http: HttpClient) -> None:
        self._base_url = sp_client_base
        self._http = http

    def get_obfuscated_key(self, file_id: bytes) -> bytes:
        url = self._build_url(file_id)
        payload = self._build_license_request()
        response = self._http.post_form(url, payload)
        return self._parse_license_response(response.content)

    def _build_url(self, file_id: bytes) -> str:
        return urljoin(self._base_url, f"{self._ENDPOINT_PATH}/{file_id.hex()}")

    def _build_license_request(self) -> bytes:
        request = PlayPlayLicenseRequest()
        request.version = 5
        request.token = PLAYPLAY_TOKEN
        request.interactivity = Interactivity.INTERACTIVE
        request.content_type = ContentType.AUDIO_TRACK
        request.timestamp = int(time.time())

        return request.SerializeToString()

    @staticmethod
    def _parse_license_response(blob: bytes) -> bytes:
        response = PlayPlayLicenseResponse()
        response.ParseFromString(blob)

        if not response.obfuscated_key:
            raise RuntimeError("playplay: empty obfuscated_key")

        return response.obfuscated_key
