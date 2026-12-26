from yt_dlp import YoutubeDL

TEST_VIDEO_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

options = {
    'format': 'bestaudio/best',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]
}

with YoutubeDL(options) as ydl:
    ydl.download([TEST_VIDEO_URL])