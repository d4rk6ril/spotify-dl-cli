from typing import Self, override

import httpx

from spotify_dl_cli.keyemu.consts import DEFAULT_TIMEOUT, PLAYPLAY_TOKEN
from spotify_dl_cli.keyemu.interface import (
    KeyEmuInterface,
    Source,
)


class RemoteKeyEmu(KeyEmuInterface):
    def __init__(
        self,
        source: Source,
    ) -> None:
        if not isinstance(source, str):
            raise TypeError("RemoteKeyEmu requires a URI")

        self._client = httpx.Client(
            timeout=DEFAULT_TIMEOUT,
            base_url=source,
            headers={"Accept": "application/json"},
        )

    @override
    def get_aes_key(self, obfuscated_key: bytes) -> bytes:
        response = self._client.post(
            "api/v1/key",
            json={
                "playplay_token": PLAYPLAY_TOKEN.hex(),
                "obfuscated_key": obfuscated_key.hex(),
            },
        )
        response.raise_for_status()
        data = response.json()
        return bytes.fromhex(data["aes_key"])

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
