#!/usr/bin/env python3

import argparse
import requests
import os


def get_arguments():
    parser = argparse.ArgumentParser(description="Download a file from a URL")
    parser.add_argument("-u", "--url", dest="url", required=True, help="URL to download")
    parser.add_argument("-o", "--output", dest="output", help="Output filename (default: derived from URL)")
    return parser.parse_args()


def download(url, output=None):
    print(f"[+] Downloading: {url}")
    try:
        response = requests.get(url, stream=True, timeout=15)
        response.raise_for_status()

        if not output:
            output = url.split("/")[-1] or "downloaded_file"

        with open(output, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        size = os.path.getsize(output)
        print(f"[+] Saved to '{output}' ({size} bytes)")

    except requests.exceptions.RequestException as e:
        print(f"[-] Download failed: {e}")


if __name__ == "__main__":
    options = get_arguments()
    download(options.url, options.output)
