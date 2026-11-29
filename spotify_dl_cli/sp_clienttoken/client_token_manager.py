import json
import logging
import time
from pathlib import Path

import httpx

from spotify_dl_cli.http_client.consts import BASE_HEADERS
from spotify_dl_cli.sp_clienttoken.clienttoken.http.v0 import client_token_http_pb2 as http_pb
from spotify_dl_cli.sp_clienttoken.payload import build_payload
from spotify_dl_cli.sp_clienttoken.token_refresh_status import TokenRefreshStatus
from spotify_dl_cli.sp_clienttoken.tokens import SpotifyClientToken

logger = logging.getLogger(__name__)


class SpotifyClientTokenManager:
    _TOKEN_URL = "https://clienttoken.spotify.com/v1/clienttoken"

    _HEADERS = {
        **BASE_HEADERS,
        "Content-Type": "application/x-protobuf",
        "Accept": "application/x-protobuf",
    }

    def __init__(
        self,
        client_id: str,
        client_version: str,
        token_file: Path,
    ) -> None:
        self._client_id = client_id
        self._client_version = client_version
        self._token_file = token_file
        self._token: SpotifyClientToken | None = None

    def _load_token(self) -> SpotifyClientToken | None:
        if self._token_file.exists():
            with self._token_file.open("r") as f:
                self._token = json.load(f)
                return self._token

        return None

    def _save_token(self, token: SpotifyClientToken) -> None:
        self._token_file.parent.mkdir(parents=True, exist_ok=True)

        with self._token_file.open("w") as f:
            json.dump(token, f, indent=2)

        self._token = token

    def is_token_valid(self) -> bool:
        if self._token is None:
            return False

        return self._token["expires_at"] > time.time()

    def get_refresh_status(self) -> TokenRefreshStatus:
        if self._token is None:
            return TokenRefreshStatus.REQUIRED

        now = time.time()

        if now >= self._token["expires_at"]:
            return TokenRefreshStatus.REQUIRED

        if now >= self._token["refresh_at"]:
            return TokenRefreshStatus.RECOMMENDED

        return TokenRefreshStatus.NOT_REQUIRED

    def request_client_token(self) -> SpotifyClientToken:
        response = httpx.post(
            self._TOKEN_URL,
            headers=self._HEADERS,
            content=build_payload(
                client_id=self._client_id,
                client_version=self._client_version,
            ),
        )

        response.raise_for_status()

        result = http_pb.ClientTokenResponse.FromString(response.content)

        match result.response_type:
            case http_pb.RESPONSE_GRANTED_TOKEN_RESPONSE:
                granted_token = result.granted_token

            case http_pb.RESPONSE_CHALLENGES_RESPONSE:
                challenges = [http_pb.ChallengeType.Name(challenge.type) for challenge in result.challenges.challenges]

                raise RuntimeError(f"Spotify client token challenges required: {challenges}")

            case _:
                raise RuntimeError(f"Unexpected client token response type: {result.response_type}")

        if not granted_token.token:
            raise RuntimeError("Spotify client token response missing token")

        now = int(time.time())

        token = SpotifyClientToken(
            token=granted_token.token,
            expires_at=now + granted_token.expires_after_seconds,
            refresh_at=now + granted_token.refresh_after_seconds,
            domains=[domain.domain for domain in granted_token.domains],
        )

        logger.info(
            "Obtained client token, expires in %d seconds, refresh in %d seconds",
            granted_token.expires_after_seconds,
            granted_token.refresh_after_seconds,
        )

        self._save_token(token)

        return token

    def get_client_token(self) -> str:
        if self._token is None:
            self._load_token()

        match self.get_refresh_status():
            case TokenRefreshStatus.NOT_REQUIRED:
                assert self._token is not None
                return self._token["token"]

            case TokenRefreshStatus.RECOMMENDED:
                try:
                    return self.request_client_token()["token"]

                except (httpx.RequestError, httpx.HTTPStatusError) as exc:
                    # The existing token may have expired during the refresh attempt.
                    if self._token is not None and self.is_token_valid():
                        logger.warning(
                            "Client token refresh failed, using existing token: %s",
                            exc,
                        )
                        return self._token["token"]

                    raise

            case TokenRefreshStatus.REQUIRED:
                return self.request_client_token()["token"]
