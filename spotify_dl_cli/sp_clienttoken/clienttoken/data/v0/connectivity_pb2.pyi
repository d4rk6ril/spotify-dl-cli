from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ConnectivitySdkData(_message.Message):
    __slots__ = ("platform_specific_data", "device_id", "application_specific_data", "developer_api_key")
    PLATFORM_SPECIFIC_DATA_FIELD_NUMBER: _ClassVar[int]
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    APPLICATION_SPECIFIC_DATA_FIELD_NUMBER: _ClassVar[int]
    DEVELOPER_API_KEY_FIELD_NUMBER: _ClassVar[int]
    platform_specific_data: PlatformSpecificData
    device_id: str
    application_specific_data: ApplicationSpecificData
    developer_api_key: str
    def __init__(self, platform_specific_data: _Optional[_Union[PlatformSpecificData, _Mapping]] = ..., device_id: _Optional[str] = ..., application_specific_data: _Optional[_Union[ApplicationSpecificData, _Mapping]] = ..., developer_api_key: _Optional[str] = ...) -> None: ...

class PlatformSpecificData(_message.Message):
    __slots__ = ("android", "ios", "mac", "win", "linux", "tvos", "watchos")
    ANDROID_FIELD_NUMBER: _ClassVar[int]
    IOS_FIELD_NUMBER: _ClassVar[int]
    MAC_FIELD_NUMBER: _ClassVar[int]
    WIN_FIELD_NUMBER: _ClassVar[int]
    LINUX_FIELD_NUMBER: _ClassVar[int]
    TVOS_FIELD_NUMBER: _ClassVar[int]
    WATCHOS_FIELD_NUMBER: _ClassVar[int]
    android: NativeAndroidData
    ios: NativeIOSData
    mac: NativeDesktopMacOSData
    win: NativeDesktopWindowsData
    linux: NativeDesktopLinuxData
    tvos: NativeTVOSData
    watchos: NativeWatchOSData
    def __init__(self, android: _Optional[_Union[NativeAndroidData, _Mapping]] = ..., ios: _Optional[_Union[NativeIOSData, _Mapping]] = ..., mac: _Optional[_Union[NativeDesktopMacOSData, _Mapping]] = ..., win: _Optional[_Union[NativeDesktopWindowsData, _Mapping]] = ..., linux: _Optional[_Union[NativeDesktopLinuxData, _Mapping]] = ..., tvos: _Optional[_Union[NativeTVOSData, _Mapping]] = ..., watchos: _Optional[_Union[NativeWatchOSData, _Mapping]] = ...) -> None: ...

class ApplicationSpecificData(_message.Message):
    __slots__ = ("core_speaker",)
    CORE_SPEAKER_FIELD_NUMBER: _ClassVar[int]
    core_speaker: NativeCoreSpeakerData
    def __init__(self, core_speaker: _Optional[_Union[NativeCoreSpeakerData, _Mapping]] = ...) -> None: ...

class NativeAndroidData(_message.Message):
    __slots__ = ("screen_dimensions", "os_version", "api_level", "name", "model", "brand", "manufacturer", "volume_steps", "device_data_ext", "installer_name", "desktop_form_factor")
    SCREEN_DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    OS_VERSION_FIELD_NUMBER: _ClassVar[int]
    API_LEVEL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    VOLUME_STEPS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_DATA_EXT_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_NAME_FIELD_NUMBER: _ClassVar[int]
    DESKTOP_FORM_FACTOR_FIELD_NUMBER: _ClassVar[int]
    screen_dimensions: AndroidScreen
    os_version: str
    api_level: int
    name: str
    model: str
    brand: str
    manufacturer: str
    volume_steps: int
    device_data_ext: str
    installer_name: str
    desktop_form_factor: bool
    def __init__(self, screen_dimensions: _Optional[_Union[AndroidScreen, _Mapping]] = ..., os_version: _Optional[str] = ..., api_level: _Optional[int] = ..., name: _Optional[str] = ..., model: _Optional[str] = ..., brand: _Optional[str] = ..., manufacturer: _Optional[str] = ..., volume_steps: _Optional[int] = ..., device_data_ext: _Optional[str] = ..., installer_name: _Optional[str] = ..., desktop_form_factor: _Optional[bool] = ...) -> None: ...

class AndroidScreen(_message.Message):
    __slots__ = ("width", "height", "smallest_screen_width_dp", "screen_density_current", "screen_density_stable")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SMALLEST_SCREEN_WIDTH_DP_FIELD_NUMBER: _ClassVar[int]
    SCREEN_DENSITY_CURRENT_FIELD_NUMBER: _ClassVar[int]
    SCREEN_DENSITY_STABLE_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    smallest_screen_width_dp: int
    screen_density_current: int
    screen_density_stable: int
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ..., smallest_screen_width_dp: _Optional[int] = ..., screen_density_current: _Optional[int] = ..., screen_density_stable: _Optional[int] = ...) -> None: ...

class NativeIOSData(_message.Message):
    __slots__ = ("user_interface_idiom", "target_iphone_simulator", "hw_machine", "system_version", "simulator_model_identifier", "device_data_ext")
    USER_INTERFACE_IDIOM_FIELD_NUMBER: _ClassVar[int]
    TARGET_IPHONE_SIMULATOR_FIELD_NUMBER: _ClassVar[int]
    HW_MACHINE_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_FIELD_NUMBER: _ClassVar[int]
    SIMULATOR_MODEL_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    DEVICE_DATA_EXT_FIELD_NUMBER: _ClassVar[int]
    user_interface_idiom: int
    target_iphone_simulator: bool
    hw_machine: str
    system_version: str
    simulator_model_identifier: str
    device_data_ext: str
    def __init__(self, user_interface_idiom: _Optional[int] = ..., target_iphone_simulator: _Optional[bool] = ..., hw_machine: _Optional[str] = ..., system_version: _Optional[str] = ..., simulator_model_identifier: _Optional[str] = ..., device_data_ext: _Optional[str] = ...) -> None: ...

class NativeDesktopMacOSData(_message.Message):
    __slots__ = ("system_version", "system_version_major", "system_version_minor", "system_version_patch", "hw_model", "cpu_type", "cpu_subtype", "compiled_cpu_type")
    SYSTEM_VERSION_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_MAJOR_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_MINOR_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_PATCH_FIELD_NUMBER: _ClassVar[int]
    HW_MODEL_FIELD_NUMBER: _ClassVar[int]
    CPU_TYPE_FIELD_NUMBER: _ClassVar[int]
    CPU_SUBTYPE_FIELD_NUMBER: _ClassVar[int]
    COMPILED_CPU_TYPE_FIELD_NUMBER: _ClassVar[int]
    system_version: str
    system_version_major: int
    system_version_minor: int
    system_version_patch: int
    hw_model: str
    cpu_type: int
    cpu_subtype: int
    compiled_cpu_type: str
    def __init__(self, system_version: _Optional[str] = ..., system_version_major: _Optional[int] = ..., system_version_minor: _Optional[int] = ..., system_version_patch: _Optional[int] = ..., hw_model: _Optional[str] = ..., cpu_type: _Optional[int] = ..., cpu_subtype: _Optional[int] = ..., compiled_cpu_type: _Optional[str] = ...) -> None: ...

class NativeDesktopWindowsData(_message.Message):
    __slots__ = ("system_version_major", "system_version_minor", "system_version_build", "platform_id", "processor_architecture", "native_processor_architecture", "process_machine", "native_machine", "is_server", "is_windows_store", "is_windows_s_mode", "is_windows_x_mode", "server_r2_build_number", "wine_version")
    SYSTEM_VERSION_MAJOR_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_MINOR_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_BUILD_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_ID_FIELD_NUMBER: _ClassVar[int]
    PROCESSOR_ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    NATIVE_PROCESSOR_ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    PROCESS_MACHINE_FIELD_NUMBER: _ClassVar[int]
    NATIVE_MACHINE_FIELD_NUMBER: _ClassVar[int]
    IS_SERVER_FIELD_NUMBER: _ClassVar[int]
    IS_WINDOWS_STORE_FIELD_NUMBER: _ClassVar[int]
    IS_WINDOWS_S_MODE_FIELD_NUMBER: _ClassVar[int]
    IS_WINDOWS_X_MODE_FIELD_NUMBER: _ClassVar[int]
    SERVER_R2_BUILD_NUMBER_FIELD_NUMBER: _ClassVar[int]
    WINE_VERSION_FIELD_NUMBER: _ClassVar[int]
    system_version_major: int
    system_version_minor: int
    system_version_build: int
    platform_id: int
    processor_architecture: int
    native_processor_architecture: int
    process_machine: int
    native_machine: int
    is_server: bool
    is_windows_store: bool
    is_windows_s_mode: bool
    is_windows_x_mode: bool
    server_r2_build_number: int
    wine_version: str
    def __init__(self, system_version_major: _Optional[int] = ..., system_version_minor: _Optional[int] = ..., system_version_build: _Optional[int] = ..., platform_id: _Optional[int] = ..., processor_architecture: _Optional[int] = ..., native_processor_architecture: _Optional[int] = ..., process_machine: _Optional[int] = ..., native_machine: _Optional[int] = ..., is_server: _Optional[bool] = ..., is_windows_store: _Optional[bool] = ..., is_windows_s_mode: _Optional[bool] = ..., is_windows_x_mode: _Optional[bool] = ..., server_r2_build_number: _Optional[int] = ..., wine_version: _Optional[str] = ...) -> None: ...

class NativeDesktopLinuxData(_message.Message):
    __slots__ = ("system_name", "system_release", "system_version", "hardware")
    SYSTEM_NAME_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_RELEASE_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_FIELD_NUMBER: _ClassVar[int]
    HARDWARE_FIELD_NUMBER: _ClassVar[int]
    system_name: str
    system_release: str
    system_version: str
    hardware: str
    def __init__(self, system_name: _Optional[str] = ..., system_release: _Optional[str] = ..., system_version: _Optional[str] = ..., hardware: _Optional[str] = ...) -> None: ...

class NativeTVOSData(_message.Message):
    __slots__ = ("user_interface_idiom", "target_appletv_simulator", "hw_machine", "system_version", "simulator_model_identifier")
    USER_INTERFACE_IDIOM_FIELD_NUMBER: _ClassVar[int]
    TARGET_APPLETV_SIMULATOR_FIELD_NUMBER: _ClassVar[int]
    HW_MACHINE_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_FIELD_NUMBER: _ClassVar[int]
    SIMULATOR_MODEL_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    user_interface_idiom: int
    target_appletv_simulator: bool
    hw_machine: str
    system_version: str
    simulator_model_identifier: str
    def __init__(self, user_interface_idiom: _Optional[int] = ..., target_appletv_simulator: _Optional[bool] = ..., hw_machine: _Optional[str] = ..., system_version: _Optional[str] = ..., simulator_model_identifier: _Optional[str] = ...) -> None: ...

class NativeWatchOSData(_message.Message):
    __slots__ = ("target_watchos_simulator", "hw_machine", "system_version", "simulator_model_identifier")
    TARGET_WATCHOS_SIMULATOR_FIELD_NUMBER: _ClassVar[int]
    HW_MACHINE_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_VERSION_FIELD_NUMBER: _ClassVar[int]
    SIMULATOR_MODEL_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    target_watchos_simulator: bool
    hw_machine: str
    system_version: str
    simulator_model_identifier: str
    def __init__(self, target_watchos_simulator: _Optional[bool] = ..., hw_machine: _Optional[str] = ..., system_version: _Optional[str] = ..., simulator_model_identifier: _Optional[str] = ...) -> None: ...

class NativeCoreSpeakerData(_message.Message):
    __slots__ = ("brand_name", "model_name", "device_manufacturer", "platform_name", "systems_integrator", "sdk_version")
    BRAND_NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_NAME_FIELD_NUMBER: _ClassVar[int]
    DEVICE_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_NAME_FIELD_NUMBER: _ClassVar[int]
    SYSTEMS_INTEGRATOR_FIELD_NUMBER: _ClassVar[int]
    SDK_VERSION_FIELD_NUMBER: _ClassVar[int]
    brand_name: str
    model_name: str
    device_manufacturer: str
    platform_name: str
    systems_integrator: str
    sdk_version: str
    def __init__(self, brand_name: _Optional[str] = ..., model_name: _Optional[str] = ..., device_manufacturer: _Optional[str] = ..., platform_name: _Optional[str] = ..., systems_integrator: _Optional[str] = ..., sdk_version: _Optional[str] = ...) -> None: ...
