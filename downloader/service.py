from yt_dlp import YoutubeDL

from downloader.config import OPTIONS


def download(url):
    with YoutubeDL(OPTIONS) as ydl:
        ydl.download([url])