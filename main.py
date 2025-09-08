import requests
import os
import hashlib
from urllib.parse import urlparse

SAVE_DIR = "Fetched_Images"

def is_duplicate(content, save_dir):
    """Check if an image with the same content already exists (via hash)."""
    file_hash = hashlib.sha256(content).hexdigest()
    hash_file = os.path.join(save_dir, ".hashes")

    # Create hash file if missing
    if not os.path.exists(hash_file):
        with open(hash_file, "w") as f:
            f.write("")

    with open(hash_file, "r+") as f:
        hashes = set(line.strip() for line in f.readlines())
        if file_hash in hashes:
            return True
        f.write(file_hash + "\n")

    return False


def fetch_image(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}  # pretend to be a browser
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # --- Precautions ---
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type.lower():
            print(f"✗ Skipped (not an image): {url}")
            return

        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 10_000_000:  # 10 MB safety check
            print(f"✗ Skipped (file too large): {url}")
            return

        # --- Prevent duplicates ---
        if is_duplicate(response.content, SAVE_DIR):
            print(f"✗ Skipped duplicate: {url}")
            return

        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join(SAVE_DIR, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Saved: {filename} → {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Error saving {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for safely collecting images\n")

    os.makedirs(SAVE_DIR, exist_ok=True)

    # Get multiple URLs from user
    urls = input("Enter one or more image URLs (comma separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nDone. Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()