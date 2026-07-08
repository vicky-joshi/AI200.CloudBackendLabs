from azure.identity import DefaultAzureCredential


def main() -> None:
    credential = DefaultAzureCredential()

    print("Default cred was successfully created.")
    print((type(credential)))

    try:
        token = credential.get_token("https://management.azure.com/.default")
        print("Successfully obtained token:")
        print(token.token)

    except Exception as e:
        print("Error obtaining token:")
        print(e)


if __name__ == "__main__":
    main()
