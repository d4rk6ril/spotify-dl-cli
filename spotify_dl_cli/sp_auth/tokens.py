from typing import TypedDict


class SpotifyTokenResponse(TypedDict):
    access_token: str
    refresh_token: str
    expires_in: int
    token_type: str
    scope: str


class SpotifyTokens(SpotifyTokenResponse):
    expires_at: int
