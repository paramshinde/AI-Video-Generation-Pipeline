import os
import pickle
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.http
from google.auth.transport.requests import Request

def upload_video(title, description, tags):

    scopes = ["https://www.googleapis.com/auth/youtube.upload"]
    credentials = None

    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            credentials = pickle.load(token)

    if not credentials or not credentials.valid:
        flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
            "client_secret.json", scopes
        )
        credentials = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(credentials, token)

    youtube = googleapiclient.discovery.build(
        "youtube", "v3", credentials=credentials
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "tags": tags,
                "categoryId": "22"
            },
            "status": {
                "privacyStatus": "unlisted"
            }
        },
        media_body=googleapiclient.http.MediaFileUpload(
            "final_video.mp4", resumable=True
        )
    )

    response = request.execute()
    video_id = response["id"]

    print(" Video Uploaded:", video_id)

    # Upload Thumbnail
    youtube.thumbnails().set(
        videoId=video_id,
        media_body="thumbnail.jpg"
    ).execute()

    print(" Thumbnail Uploaded")

    # Upload Subtitles
    youtube.captions().insert(
        part="snippet",
        body={
            "snippet": {
                "videoId": video_id,
                "language": "en",
                "name": "English"
            }
        },
        media_body=googleapiclient.http.MediaFileUpload(
            "subtitles.srt"
        )
    ).execute()

    print(" Subtitles Uploaded")
