
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = "token.json"

def main():
    print("Connecting to YouTube Data API...")

    credentials = Credentials.from_authorized_user_file(
        TOKEN_FILE
    )

    youtube = build(
        "youtube",
        "v3",
        credentials=credentials
    )

    response = youtube.channels().list(
        part="snippet",
        mine=True
    ).execute()

    channels = response.get("items", [])

    if not channels:
        print("No YouTube channel found.")
        return

    channel = channels[0]
    print("\nYouTube API connection successful!")
    print("Channel name:", channel["snippet"]["title"])
    print("Channel ID:", channel["id"])

if __name__ == "__main__":
    main()
