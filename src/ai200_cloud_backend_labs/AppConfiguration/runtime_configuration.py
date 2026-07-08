import os

from azure.appconfiguration.provider import SettingSelector, WatchKey, load
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from featuremanagement import FeatureManager


def get_required_value(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise ValueError(f"{name} is required.")

    return value


def main() -> None:
    load_dotenv()

    endpoint = get_required_value("AZURE_APPCONFIG_ENDPOINT")
    label = get_required_value("AZURE_APPCONFIG_LABEL")

    with DefaultAzureCredential() as credential:
        with load(
            endpoint=endpoint,
            credential=credential,
            keyvault_credential=credential,
            refresh_on=[WatchKey("Configuration:Sentinel", label)],
            refresh_interval=5,
            feature_flag_refresh_enabled=True,
            selects=[
                SettingSelector(
                    key_filter="Learning:*",
                    label_filter=label,
                )
            ],
            feature_flag_enabled=True,
        ) as config:
            daily_minutes = config["Learning:DailyMinutes"]
            test_secret = config.get("Learning:TestSecret")

            if not test_secret:
                raise ValueError("Key Vault reference was not resolved.")
            print("Key Vault reference resolved successfully.")

            feature_manager = FeatureManager(config)
            recommendations_enabled = feature_manager.is_enabled(
                "EnableRecommendations",
            )  # pyright: ignore[reportCallIssue]

            print(f"Label: {label}")
            print(f"Daily minutes: {daily_minutes}")
            print(f"Recommendations enabled: {recommendations_enabled}")

            input(
                "Change DailyMinutes to 45, leave Sentinel unchanged, "
                "wait 5 seconds, then press Enter..."
            )
            config.refresh()

            value_without_sentinel = config["Learning:DailyMinutes"]
            print(f"Value without sentinel change: {value_without_sentinel}")

            input(
                "Now change Sentinel from 1 to 2, "
                "wait 5 seconds, then press Enter..."
            )

            config.refresh()

            value_after_sentinel = config["Learning:DailyMinutes"]
            print(f"Value after sentinel change: {value_after_sentinel}")


if __name__ == "__main__":
    main()
