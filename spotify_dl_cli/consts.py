from spotify_dl_cli.keyemu.consts import SP_CLT_VERSION

major, minor, patch, build, _ = SP_CLT_VERSION.split(".", maxsplit=4)
SP_VERSION_FORMATTED = f"{major}{minor}{patch}{int(build):05d}"

CLIENT_ID = "65b708073fc0480ea92a077233ca87bd"  # linked to the Spotify desktop client
