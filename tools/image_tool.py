import os
import requests
from dotenv import load_dotenv

load_dotenv()


def search_destination_image(destination: str):
    api_key = os.getenv("UNSPLASH_ACCESS_KEY")

    if not api_key:
        raise ValueError("UNSPLASH_ACCESS_KEY is missing.")

    url = "https://api.unsplash.com/search/photos"

    headers = {
        "Authorization": f"Client-ID {api_key}"
    }

    params = {
        "query": f"{destination} landmark",
        "orientation": "landscape",
        "per_page": 1
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    photos = data.get("results", [])

    if not photos:
        return None

    photo = photos[0]

    return {
        "image_url": photo["urls"]["regular"],
        "photographer": photo["user"]["name"],
        "photographer_url": photo["user"]["links"]["html"],
        "source_url": photo["links"]["html"],
        "download_location": photo["links"]["download_location"],
        "alt": photo.get("alt_description") or destination,
        "provider": "Unsplash"
    }