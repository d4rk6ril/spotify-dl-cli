from pathlib import Path
from typing import NewType, Protocol

URI = NewType("URI", str)

type Source = bytes | Path | URI


class KeyEmuInterface(Protocol):
    def __init__(self, source: Source) -> None: ...

    def get_aes_key(self, obfuscated_key: bytes) -> bytes: ...
