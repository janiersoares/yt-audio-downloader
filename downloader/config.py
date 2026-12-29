from pathlib import Path

DOWNLOADS_DIR = Path(__file__).parent.parent / 'downloads'

OPTIONS = {
    'format': 'bestaudio/best',
    'outtmpl': f"{DOWNLOADS_DIR}/%(title)s.%(ext)s",
    'download_archive': f"{DOWNLOADS_DIR}/archive.txt",
    'playlistend': 10,
    'ignoreerrors': True,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]
}