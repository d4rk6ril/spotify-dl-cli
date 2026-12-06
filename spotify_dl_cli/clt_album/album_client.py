from urllib.parse import urljoin

from spotify_dl_cli.clt_album.metadata_pb2 import Album
from spotify_dl_cli.clt_extended_metadata.helpers import (
    spotify_base62_to_hex,
    track_gid_to_uri,
)
from spotify_dl_cli.http_client.http_client import HttpClient
from spotify_dl_cli.spotify_uri_helpers import parse_spotify_uri


class AlbumClient:
    _ENDPOINT_TEMPLATE = "/metadata/4/album/{album_id}"

    def __init__(self, sp_client_base: str, http: HttpClient) -> None:
        self._base_url = sp_client_base
        self._http = http

    def fetch_all_track_uris(self, album_uri: str) -> list[str]:
        _, album_id = parse_spotify_uri(album_uri, expected_type="album")

        url = self._build_url(album_id)
        response = self._http.get_protobuf(url)

        album = Album()
        album.ParseFromString(response)

        return self._extract_uris(album)

    def _build_url(self, album_id: str) -> str:
        path = self._ENDPOINT_TEMPLATE.format(album_id=spotify_base62_to_hex(album_id))

        return urljoin(self._base_url, path)

    @staticmethod
    def _extract_uris(album: Album) -> list[str]:
        uris: list[str] = []

        for disc in album.disc:
            for track in disc.track:
                try:
                    uris.append(track_gid_to_uri(track.gid))
                except (TypeError, ValueError):
                    continue

        return uris
