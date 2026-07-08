import os

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    key_vault_url = get_required_value("KEY_VAULT_URL")
    secret_name = get_required_value("KEY_VAULT_SECRET_NAME")
    old_version = get_required_value("KEY_VAULT_OLD_SECRET_VERSION")

    credential = DefaultAzureCredential()

    secret_client = SecretClient(vault_url=key_vault_url, credential=credential)

    secret = secret_client.get_secret(secret_name)

    old_secret = secret_client.get_secret(
        secret_name,
        old_version,
    )
    print("Older secret version retrieved successfully.")
    print(f"Older version: {old_secret.properties.version}")
    print("Secret retrieved successfully.")
    print(f"Secret name: {secret.name}")
    print(f"Secret version: {secret.properties.version}")


def get_required_value(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} is required.")
    return value


if __name__ == "__main__":
    main()
