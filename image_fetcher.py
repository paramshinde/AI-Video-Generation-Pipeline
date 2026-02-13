import requests
import os
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")


def fetch_images(topic):

    if not os.path.exists("images"):
        os.makedirs("images")

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    count = 0

    # Fetch 3 pages (total ~30 images)
    for page in range(1, 4):
        url = f"https://api.pexels.com/v1/search?query={topic}&per_page=10&page={page}"

        response = requests.get(url, headers=headers)
        data = response.json()

        if "photos" not in data:
            print("No images found")
            return

        for photo in data["photos"]:
            img_url = photo["src"]["portrait"]

            img_data = requests.get(img_url).content

            with open(f"images/img_{count}.jpg", "wb") as f:
                f.write(img_data)

            count += 1

    print(f"Downloaded {count} images")
