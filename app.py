from flask import Flask, request, render_template_string, send_from_directory, redirect, url_for
import os

app = Flask(__name__)

folder = "/sdcard/Download"
playlist = []

html = """
<!DOCTYPE html>
<html>
<head>
<title>Sri Music</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
body {
    margin: 0;
    font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(135deg, #1e1e1e, #121212);
    color: white;
}

header {
    background: #000;
    padding: 15px;
    text-align: center;
    font-size: 24px;
    color: #1DB954;
    font-weight: bold;
}

.search-box {
    text-align: center;
    padding: 15px;
}

input {
    padding: 10px;
    width: 70%;
    border-radius: 25px;
    border: none;
    outline: none;
}

button {
    background: #1DB954;
    border: none;
    padding: 8px 15px;
    color: white;
    border-radius: 20px;
    cursor: pointer;
    margin-left: 5px;
}

button:hover {
    background: #17a44c;
}

.container {
    padding: 10px;
}

.song-card {
    background: #222;
    padding: 15px;
    margin: 10px 0;
    border-radius: 15px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.song-name {
    font-size: 14px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    width: 60%;
}

.playlist {
    background: #111;
    padding: 15px;
    margin-top: 20px;
}

.playlist h3 {
    color: #1DB954;
}

.player {
    position: fixed;
    bottom: 0;
    width: 100%;
    background: #000;
    padding: 10px;
}
</style>
</head>

<body>

<header>🎵 Sri Music Player</header>

<div class="search-box">
<form method="POST">
<input type="text" name="search" placeholder="Search your favorite song...">
<button type="submit">Search</button>
</form>
</div>

<div class="container">
{% for song in songs %}
<div class="song-card">
<div class="song-name">{{ song }}</div>
<div>
<a href="/play/{{ song }}"><button>▶</button></a>
<a href="/add/{{ song }}"><button>＋</button></a>
</div>
</div>
{% endfor %}
</div>

<div class="playlist">
<h3>📂 Playlist</h3>
{% for p in playlist %}
<div class="song-card">
<div class="song-name">{{ p }}</div>
<a href="/play/{{ p }}"><button>▶</button></a>
</div>
{% endfor %}
</div>

<div class="player">
<audio controls autoplay style="width:100%">
{% if current_song %}
<source src="/music/{{ current_song }}" type="audio/mpeg">
{% endif %}
</audio>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    songs = [f for f in os.listdir(folder) if f.endswith(".mp3")]
    
    if request.method == "POST":
        search = request.form["search"].lower()
        songs = [s for s in songs if search in s.lower()]
    
    return render_template_string(html, songs=songs, playlist=playlist)

@app.route("/play/<filename>")
def play_song(filename):
    songs = [f for f in os.listdir(folder) if f.endswith(".mp3")]
    return render_template_string(html, songs=songs, playlist=playlist, current_song=filename)

@app.route("/add/<filename>")
def add_playlist(filename):
    if filename not in playlist:
        playlist.append(filename)
    return redirect(url_for("home"))

@app.route("/music/<filename>")
def music(filename):
    return send_from_directory(folder, filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
