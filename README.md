# Ubuntu Image Fetcher

Ubuntu Image Fetcher is a Python tool for mindfully collecting images from the web.  
It allows you to fetch one or more image URLs at once while taking safety precautions such as verifying file type, avoiding duplicates, and skipping overly large files.

## Features

- Download multiple images at once (comma-separated URLs).
- Validates HTTP headers before saving:
  - Ensures the content is an image (`Content-Type`).
  - Skips files larger than 10 MB (`Content-Length` check).
- Prevents duplicate downloads using SHA256 hash comparison.
- Saves all images into a `Fetched_Images` directory.
- Uses a `.hashes` file to track previously downloaded images.
- Handles errors gracefully (connection issues, invalid URLs, etc.).

## Requirements

- Python 3.7 or higher
- The following Python libraries:
  - `requests`

Install dependencies with:

```bash
pip install requests
