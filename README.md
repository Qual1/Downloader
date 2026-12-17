# Downloader

A simple Python 3 file downloader with CLI arguments.

## Requirements

```
pip install -r requirements.txt
```

## Usage

```bash
python3 downloader.py -u https://example.com/file.zip
python3 downloader.py -u https://example.com/file.zip -o myfile.zip
```

| Argument | Description |
|---|---|
| `-u`, `--url` | URL to download |
| `-o`, `--output` | Output filename (optional, derived from URL by default) |
