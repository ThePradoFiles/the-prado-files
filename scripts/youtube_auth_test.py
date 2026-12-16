
import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly"
]

CLIENT_SECRET_FILE = os.path.join(
    "credentials", "client_secret.json"
)

TOKEN_FILE = "token.json"

def main():
    print("Starting YouTube authorization...")

    flow = InstalledAppFlow.from_client_secrets_file(
        CLIENT_SECRET_FILE,
        SCOPES
    )

    credentials = flow.run_local_server(
        port=0,
        prompt="consent"
    )

    with open(TOKEN_FILE, "w", encoding="utf-8") as token:
        token.write(credentials.to_json())

    print("\nYouTube authorization successful!")
    print("Token saved locally as token.json")
    print("Your credentials have not been uploaded.")

if __name__ == "__main__":
    main()
