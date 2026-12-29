# YT Audio Downloader

A small Python command-line tool that downloads the audio from YouTube videos and playlists and converts it to MP3 (192 kbps).

## Features

- Downloads a single video or a playlist (first 10 items)
- Converts the audio to MP3 192 kbps
- Skips videos that were already downloaded
- Continues when a video is private or unavailable

## Requirements

- Python 3.10 or newer
- [FFmpeg](https://ffmpeg.org/)
- [Deno](https://deno.com/)

## Installation

On Windows (PowerShell):

```
git clone https://github.com/janiersoares/yt-audio-downloader.git
cd yt-audio-downloader
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
winget install Gyan.FFmpeg
winget install DenoLand.Deno
```

Restart the terminal after installing FFmpeg and Deno.

## Usage

Run the program from the project folder:

```
venv\Scripts\activate
python main.py
```

Paste a YouTube link and press Enter. The files are saved in the `downloads/` folder.

## Project structure

```
main.py             entry point
downloader/
  cli.py            user input
  service.py        download and conversion
  config.py         download options
```

## What I learned

- Organizing a Python project into modules
- Using the yt-dlp library
- Working with virtual environments, Git and commit messages
- Splitting functions into different files


## Disclaimer

This is a study project. Only download content you have permission to use.