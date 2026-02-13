from moviepy.editor import *
import os
import random


W, H = 1080, 1920

def create_video():
    image_files = sorted(os.listdir("images"))

    audio = AudioFileClip("voice.mp3")

    # target ~45-60 sec: cap duration per image
    dur = min(1.6, max(1.1, audio.duration / max(1, len(image_files))))

    clips = []

    for img in image_files:
        clip = ImageClip(f"images/{img}").set_duration(dur)

        # make vertical
        clip = clip.resize(height=H)
        clip = clip.crop(width=W, height=H, x_center=clip.w/2, y_center=clip.h/2)

        # aggressive zoom (Ken Burns)
        clip = clip.resize(lambda t: 1 + 0.10*t)

        # tiny crossfade for smoothness
        clip = clip.crossfadein(0.1)

        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")

    # background music (low)
    try:
        bg = AudioFileClip("bg.mp3").volumex(0.08).audio_fadein(1).audio_fadeout(1)
        final_audio = CompositeAudioClip([audio, bg])
    except:
        final_audio = audio

    final = video.set_audio(final_audio)

    final.write_videofile(
        "final_video.mp4",
        fps=30,
        codec="libx264",
        audio_codec="aac"
    )
