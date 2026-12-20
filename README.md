# ⬇️ Downloader

A lightweight **Python 3** command-line file downloader that fetches remote files over HTTP/HTTPS with optional custom output naming.

## ✨ What It Does

* **CLI File Downloads:** Downloads files from a specified URL (`-u` / `--url`).

* **Automatic Filenames:** Derives the output filename from the URL when `-o` is omitted.

* **Custom Output Paths:** Lets you specify an exact output filename or destination (`-o` / `--output`).

## 🛠️ Requirements

* **🐍 Python:** Python 3

* **📦 Dependencies:** Install required packages from `requirements.txt`

```
pip install -r requirements.txt

```

## 🚀 Usage

Download a file using its URL-derived name or specify a custom output filename:

```
python3 downloader.py -u https://example.com/file.zip
python3 downloader.py -u https://example.com/file.zip -o myfile.zip

```

| Flag | Option | Description | 
| ----- | ----- | ----- | 
| 🌐 `-u` | `--url` | URL of the file to download | 
| 💾 `-o` | `--output` | Output filename (optional; derived from the URL by default) | 

## 📝 Notes

* 🔒 **Trusted Sources Only:** Verify URLs and checksums before executing or extracting downloaded archives.