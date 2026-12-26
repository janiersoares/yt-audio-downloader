from yt_dlp import YoutubeDL

TEST_VIDEO_URL = "https://youtu.be/nHXXyKfzcV8?si=0fwSRfNmCQC-5VkG"

options = {
    'format': 'bestaudio/best',
    'outtmpl': 'downloads/%(title)s.%(ext)s',
    'download_archive': 'downloads/archive.txt',
    'playlistend': 10,
    'ignoreerrors': True,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]
}

with YoutubeDL(options) as ydl:
    ydl.download([TEST_VIDEO_URL])