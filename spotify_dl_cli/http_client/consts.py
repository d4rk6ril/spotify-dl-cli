from tzlocal import get_localzone_name

from spotify_dl_cli.consts import CLIENT_ID, SP_VERSION_FORMATTED

USER_AGENT = f"Spotify/{SP_VERSION_FORMATTED} Win32_x86_64/Windows 10 (10.0.19044; x64)"
APP_PLATFORM = "Win32_x86_64"

BASE_HEADERS = {
    "user-agent": USER_AGENT,
    "spotify-app-version": SP_VERSION_FORMATTED,
    "app-platform": APP_PLATFORM,
    "x-client-id": CLIENT_ID,
    "time-zone": get_localzone_name(),
    "sec-fetch-site": "same-origin",
    "sec-fetch-mode": "no-cors",
    "sec-fetch-dest": "empty",
    "priority": "u=4, i",
}
