import uuid

from spotify_dl_cli.sp_clienttoken.clienttoken.data.v0 import connectivity_pb2 as conn_pb
from spotify_dl_cli.sp_clienttoken.clienttoken.http.v0 import client_token_http_pb2 as http_pb
from spotify_dl_cli.sp_clienttoken.win32_profile import build_win32_profile


def build_payload(client_id: str, client_version: str) -> bytes:
    request = http_pb.ClientTokenRequest(
        request_type=http_pb.REQUEST_CLIENT_DATA_REQUEST,
        client_data=http_pb.ClientDataRequest(
            client_id=client_id,
            client_version=client_version,
            connectivity_sdk_data=conn_pb.ConnectivitySdkData(
                device_id=str(uuid.getnode()),
                platform_specific_data={
                    "win": build_win32_profile(),
                },
            ),
        ),
    )

    return request.SerializeToString()
