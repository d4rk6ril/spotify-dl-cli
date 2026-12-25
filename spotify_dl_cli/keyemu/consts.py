from spotify_dl_cli.keyemu.interface import URI

SP_CLT_VERSION = "1.3.10.2586.g81a118a22460"
PLAYPLAY_TOKEN: bytes = bytes.fromhex("028a2b4c3033df80010bff5ff673d014")
KEYEMU_ENDPOINT: URI = URI("https://nginx-forwarder.onrender.com/")
DEFAULT_TIMEOUT = 60

class AUDIO_AES:
    KEY_SIZE_BITS = 128
    IV = int.from_bytes(bytes.fromhex("72E067FBDDCBCF77EBE8BC643F630D93"), "big")
