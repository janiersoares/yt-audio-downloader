from yt_dlp import YoutubeDL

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

def ask_url():
    url = input("Enter the YouTube video URL: ").strip()
    return url

url = ask_url()

with YoutubeDL(options) as ydl:
    ydl.download([url])