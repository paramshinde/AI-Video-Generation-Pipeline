from metadata_generator import generate_metadata
from subtitle_generator import generate_subtitles
from thumbnail import create_thumbnail
from script_generator import generate_script
from voice_generator import create_voice
from image_fetcher import fetch_images
from video_creator import create_video
from youtube_upload import upload_video


topic = input("Enter Topic: ")

print("Generating Script...")
script = generate_script(topic)

with open("script.txt", "w", encoding="utf-8") as f:
    f.write(script)

print("Generating Voice...")
create_voice(script)

print("Fetching Images...")
fetch_images(topic)

print("Creating Video...")
create_video()

print("Generating SEO Metadata...")
metadata = generate_metadata(topic)

print("Generating Subtitles...")
generate_subtitles()

print("Creating Thumbnail...")
create_thumbnail(metadata["title"])

print("Uploading to YouTube...")
upload_video(
    title=metadata["title"],
    description=metadata["description"],
    tags=metadata["tags"]
)

