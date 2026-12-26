from yt_dlp import YoutubeDL

OPTIONS = {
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

def download(url):
    with YoutubeDL(OPTIONS) as ydl:
        ydl.download([url])

def main():
    url = ask_url()
    download(url)

if __name__ == "__main__":
    main()