import os
import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

# Optional Troubleshooting Step - Check for browser.json before doing anything else
if not os.path.exists("browser.json"):
    print("browser.json not found.")
    print("You need to authenticate with YouTube Music first.")
    print("Run one of these commands in your terminal from this project folder:\n")
    print("  Mac:     pbpaste | ytmusicapi browser")
    print("  Windows: ytmusicapi browser\n")
    print("Copy the request headers from Firefox first.")
    print("This will create browser.json.")
    exit()

# Scraping Bakeboard Hot 100
date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")

url = f"https://appbrewery.github.io/bakeboard-hot-100/{date}"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")
song_names = [tag.getText().strip() for tag in soup.select("h3.chart-entry__title")]
# print(song_names)

yt = YTMusic("browser.json")

# Verify authentication works
playlists = yt.get_library_playlists()
print(f"Found {len(playlists)} playlists in your library.")

playlist_name = f"{date} Billboard 100"
print(playlist_name)

for playlist in playlists:
    if playlist["title"] == playlist_name:
        playlist_id = playlist["playlistId"]
        print("playlist already exists!")
        break
else:
    playlist_id = yt.create_playlist(title=playlist_name,
                       description="Top 100 songs from billboard",
                       privacy_status="PRIVATE")
    print("Playlist created successfully!")
    print(playlist_id)

video_ids = []
for song in song_names:
    result = yt.search(song,filter="songs",limit=1)
    if result:
        video_ids.append(result[0]["videoId"])
#print(video_ids)

yt.add_playlist_items(playlist_id,video_ids)
print(playlist_id)
print(type(playlist_id))
print("Songs added successfully!")