import os

from azure.appconfiguration import AzureAppConfigurationClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv


def get_required_value(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise ValueError(f"{name} is required.")

    return value


def main() -> None:
    load_dotenv()

    endpoint = get_required_value("AZURE_APPCONFIG_ENDPOINT")
    credential = DefaultAzureCredential()

    app_config_client = AzureAppConfigurationClient(
        base_url=endpoint,
        credential=credential,
    )

    dev_setting = app_config_client.get_configuration_setting(
        key="Learning:DailyMinutes",
        label="dev",
    )

    prod_setting = app_config_client.get_configuration_setting(
        key="Learning:DailyMinutes",
        label="prod",
    )
    if dev_setting is None:
        raise ValueError("Development configuration was not found.")

    if prod_setting is None:
        raise ValueError("Production configuration was not found.")

    print(f"Development daily minutes: {dev_setting.value}")
    print(f"Production daily minutes: {prod_setting.value}")


if __name__ == "__main__":
    main()
