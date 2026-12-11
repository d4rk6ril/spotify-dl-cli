import argparse

from .audio_formats import CLI_FORMATS

LOG_LEVEL_CHOICES = ("CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()

    parser.add_argument("uris", nargs="+", help="Spotify URIs (track or playlist)")

    parser.add_argument("--quality", choices=CLI_FORMATS, default="ogg-vorbis-160")

    parser.add_argument("--output-dir", default="music")

    parser.add_argument("--log-level", default="INFO", choices=LOG_LEVEL_CHOICES, help="Log level")

    parser.add_argument(
        "--filename-template",
        default="{track.name}_{track.album.name}_{track.artist[0].name}",
    )

    return parser.parse_args()
