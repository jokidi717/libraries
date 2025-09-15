import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    # Prompt the user for an image URL
    url = input("Enter an image URL: ").strip()

    # Create the "Fetched_Images" directory if it doesn't exist
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)

    # Extract filename from URL
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)

    if not filename:  # Fallback if no filename in URL
        filename = "downloaded_image.jpg"

    filepath = save_dir / filename

    try:
        print(f"⬇️ Downloading image from {url}...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad status

        # Check if the response is an image
        if "image" not in response.headers.get("Content-Type", ""):
            print("❌ The provided URL does not point to an image.")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved successfully as {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to download image. Error: {e}")

if __name__ == "__main__":
    fetch_image()
