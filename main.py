from downloader.cli import ask_url
from downloader.service import download


def main():
    url = ask_url()
    download(url)

if __name__ == "__main__":
    main()