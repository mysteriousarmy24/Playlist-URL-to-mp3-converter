import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# 1. Authenticate with Spotify
auth_manager = SpotifyClientCredentials(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"), 
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
)
sp = spotipy.Spotify(auth_manager=auth_manager)

# 2. Define the playlist ID
playlist_id = os.getenv("SPOTIFY_PLAYLIST_ID")

# 3. Fetch the data and extract songs directly as strings
results = sp.playlist_items(playlist_id, fields="items(track(name))")
song_strings = [item['track']['name'] for item in results['items'] if item['track']]

# 4. See your clean list of strings
print(song_strings)