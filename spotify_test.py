from dotenv import load_dotenv
import os
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
        scope="user-read-currently-playing user-read-playback-state"
    )
)

current = sp.current_user_playing_track()

if current and current["is_playing"]:
    track = current["item"]["name"]
    artist = current["item"]["artists"][0]["name"]

    image_url = current["item"]["album"]["images"][0]["url"]

    print(f"Track : {track}")
    print(f"Artist: {artist}")
    print(f"Album Art URL: {image_url}")

    img = requests.get(image_url)

    with open("album_art.jpg", "wb") as f:
        f.write(img.content)

    print("Album art downloaded!")
else:
    print("Nothing is currently playing.")