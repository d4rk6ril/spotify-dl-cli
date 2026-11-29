from typing import TextIO

import httpx


def log_request(log_file: TextIO, request: httpx.Request) -> None:
    headers = "\n".join(f"{key}: {value}" for key, value in request.headers.multi_items())

    log_file.write(f"\n>>> REQUEST\n{request.method} {request.url.raw_path.decode('ascii')}\n{headers}\n")


def log_response(log_file: TextIO, response: httpx.Response) -> None:
    headers = "\n".join(f"{key}: {value}" for key, value in response.headers.multi_items())

    log_file.write(
        f"\n<<< RESPONSE\n{response.http_version} {response.status_code} {response.reason_phrase}\n{headers}\n"
    )
