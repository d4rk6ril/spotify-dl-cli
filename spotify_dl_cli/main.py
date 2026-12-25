import logging
from datetime import timedelta
from pathlib import Path

from humanize import precisedelta

from spotify_dl_cli.audio_formats import cli_to_format
from spotify_dl_cli.clt_album.album_client import AlbumClient
from spotify_dl_cli.clt_extended_metadata.extended_metadata_client import ExtendedMetadataClient
from spotify_dl_cli.clt_extended_metadata.helpers import track_gid_to_uri
from spotify_dl_cli.clt_playlist.playlist_client import PlaylistClient
from spotify_dl_cli.clt_playplay.playplay_client import PlayplayClient
from spotify_dl_cli.clt_storage_resolve.storage_resolve_client import StorageResolverClient
from spotify_dl_cli.collect_track_uris import resolve_track_uris
from spotify_dl_cli.config import default_client_tokens_path, default_tokens_path
from spotify_dl_cli.consts import CLIENT_ID, SP_CLT_VERSION
from spotify_dl_cli.http_client.http_client import HttpClient
from spotify_dl_cli.keyemu.consts import KEYEMU_ENDPOINT
from spotify_dl_cli.keyemu.interface import KeyEmuInterface
from spotify_dl_cli.keyemu.remote import RemoteKeyEmu
from spotify_dl_cli.parse_args import parse_args
from spotify_dl_cli.service_resolver import resolve_spotify_endpoints
from spotify_dl_cli.sp_auth.pkce import SpotifyAuthPKCE
from spotify_dl_cli.sp_auth.token_manager import SpotifyTokenManager
from spotify_dl_cli.sp_clienttoken.client_token_manager import SpotifyClientTokenManager
from spotify_dl_cli.sp_downloader.downloader import download_track

logger = logging.getLogger(__name__)


def main() -> None:
    args = parse_args()

    logging.basicConfig(level=getattr(logging, args.log_level), format="%(levelname)s: %(message)s")

    base_dir = Path(args.output_dir)

    if not base_dir.exists():
        logger.debug("Output directory does not exist. Creating: %s", base_dir)
        base_dir.mkdir(parents=True, exist_ok=True)

    # OAuth 2.0 + PKCE
    auth_pkce = SpotifyAuthPKCE(
        client_id=CLIENT_ID,
        scopes=("playlist-read-private playlist-modify-private playlist-modify-public user-read-email"),
        server_port=5588,
    )

    tokens_file = default_tokens_path()
    client_token_file = default_client_tokens_path()
    logger.debug("Using tokens file: %s", tokens_file)
    logger.debug("Using client token file: %s", client_token_file)

    client_token_manager = SpotifyClientTokenManager(CLIENT_ID, SP_CLT_VERSION, client_token_file)
    token_manager = SpotifyTokenManager(
        client_id=CLIENT_ID,
        auth_provider=auth_pkce,
        client_token_getter=client_token_manager.get_client_token,
        token_file=tokens_file,
    )

    audio_format = cli_to_format(args.quality)

    keygen: KeyEmuInterface = RemoteKeyEmu(KEYEMU_ENDPOINT)
    sp_endpoints = resolve_spotify_endpoints()

    if not sp_endpoints.spclient:
        raise RuntimeError("No spclient endpoints available")

    sp_client_base = sp_endpoints.spclient[0]
    logger.debug("Using spclient endpoint: %s", sp_client_base)

    with HttpClient(
        bearer_getter=token_manager.get_access_token,
        client_token_getter=client_token_manager.get_client_token,
    ) as client:
        metadata = ExtendedMetadataClient(sp_client_base, client)
        resolver = StorageResolverClient(sp_client_base, client)
        playplay = PlayplayClient(sp_client_base, client)

        playlist_client = PlaylistClient(sp_client_base, client)
        album_client = AlbumClient(sp_client_base, client)
        all_track_uris = resolve_track_uris(
            args.uris,
            playlist_client=playlist_client,
            album_client=album_client,
        )

        if not all_track_uris:
            logger.error("No tracks resolved")
            raise SystemExit(1)

        tracks = metadata.fetch_tracks(all_track_uris)

        for uri, (track, audio_files) in tracks.items():
            duration_str = precisedelta(timedelta(milliseconds=track.duration))

            logger.info("Track    : %s", track.name)
            logger.info("Artist   : %s", ", ".join(a.name for a in track.artist))
            logger.info("Album    : %s", track.album.name)
            logger.info("Duration : %s", duration_str)

            if not track.file and track.alternative:
                # Looks like a hack, but works for now ...
                logger.debug("Track has no file, using alternative with GID: %s", track.alternative[0].gid)
                track, audio_files = metadata.fetch_track(track_gid_to_uri(track.alternative[0].gid))

            download_track(
                client,
                base_dir,
                track,
                audio_files,
                resolver,
                playplay,
                keygen,
                audio_format,
                args.filename_template,
            )


if __name__ == "__main__":
    main()
