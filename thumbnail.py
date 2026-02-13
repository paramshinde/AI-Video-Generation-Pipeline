from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_thumbnail(topic):
    img = Image.open("images/img_0.jpg")
    img = img.resize((1280, 720))

    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype("arial.ttf", 80)

    wrapped_text = textwrap.fill(topic.upper(), width=15)

    draw.text((100, 300), wrapped_text, font=font, fill="white")

    img.save("thumbnail.jpg")
