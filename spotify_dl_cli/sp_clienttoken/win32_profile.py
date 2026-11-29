from spotify_dl_cli.sp_clienttoken.clienttoken.data.v0 import connectivity_pb2 as conn_pb


def build_win32_profile() -> conn_pb.NativeDesktopWindowsData:
    return conn_pb.NativeDesktopWindowsData(
        # Windows 10, version 21H2
        system_version_major=10,
        system_version_minor=0,
        system_version_build=19044,

        # Platform and processor architecture
        platform_id=2,                    # VER_PLATFORM_WIN32_NT
        processor_architecture=9,         # PROCESSOR_ARCHITECTURE_AMD64
        native_processor_architecture=9,  # PROCESSOR_ARCHITECTURE_AMD64
        process_machine=0,                # IMAGE_FILE_MACHINE_UNKNOWN
        native_machine=34404,             # IMAGE_FILE_MACHINE_AMD64 (0x8664)

        # Windows edition and operating modes
        is_server=False,
        is_windows_store=False,
        is_windows_s_mode=False,
        is_windows_x_mode=False,
        server_r2_build_number=0,          # Not applicable to Windows 10
        wine_version="",                   # Native Windows environment
    )
