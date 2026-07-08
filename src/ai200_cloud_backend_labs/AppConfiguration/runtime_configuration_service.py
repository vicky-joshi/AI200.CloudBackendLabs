from azure.appconfiguration.provider import (
    AzureAppConfigurationProvider,
    SettingSelector,
    WatchKey,
    load,
)
from azure.identity import DefaultAzureCredential
from featuremanagement import FeatureManager


class RuntimeConfiguration:
    def __init__(self, endpoint: str, label: str) -> None:
        self.label = label
        self._credential = DefaultAzureCredential()

        self._provider: AzureAppConfigurationProvider = load(
            endpoint=endpoint,
            credential=self._credential,
            keyvault_credential=self._credential,
            secret_refresh_interval=30,
            refresh_on=[WatchKey("Configuration:Sentinel", label)],
            refresh_interval=30,
            feature_flag_refresh_enabled=True,
            selects=[SettingSelector(key_filter="Learning:*", label_filter=label)],
            feature_flag_enabled=True,
        )
        self._feature_manager = FeatureManager(self._provider)

    @property
    def daily_minutes(self) -> int:
        value = self._provider.get("Learning:DailyMinutes")

        if not isinstance(value, str):
            raise ValueError("Learning:DailyMinutes is missing or invalid.")
        return int(value)

    def is_feature_enabled(self, feature_name: str) -> bool:
        return self._feature_manager.is_enabled(
            feature_name
        )  # pyright: ignore[reportCallIssue]

    def refresh(self) -> None:
        self._provider.refresh()

    def close(self) -> None:
        self._provider.close()
        self._credential.close()
