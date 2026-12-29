def ask_url():
    while True:
        url = input("Enter the YouTube video URL: ").strip()
        if "youtube.com" in url or "youtu.be" in url:    
            return url
        print("Invalid URL. Please enter a valid YouTube video URL.")