from typing import TypedDict


class SpotifyClientToken(TypedDict):
    token: str
    expires_at: int
    refresh_at: int
    domains: list[str]
