import os
import requests
from dotenv import load_dotenv
from PIL import Image
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
        scope="user-read-currently-playing"
    )
)

track = sp.current_user_playing_track()

if track:
    song = track["item"]["name"]
    artist = track["item"]["artists"][0]["name"]

    print(f"Track : {song}")
    print(f"Artist: {artist}")
    album = track["item"]["album"]["name"]
    print(f"Album : {album}")

    image_url = track["item"]["album"]["images"][0]["url"]

    response = requests.get(image_url)

    with open("album_art.jpg", "wb") as f:
        f.write(response.content)

    print("Album art downloaded!")

    img = Image.open("album_art.jpg")

    target_ratio = 240 / 320
    width, height = img.size

    current_ratio = width / height

    if current_ratio > target_ratio:
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        img = img.crop((left, 0, left + new_width, height))

    elif current_ratio < target_ratio:
        new_height = int(width / target_ratio)
        top = (height - new_height) // 2
        img = img.crop((0, top, width, top + new_height))

    img = img.resize((240, 320))

    img.save("album_art_240x320.jpg")

    print("Album art cropped and resized!")
else:
    print("Nothing currently playing.")