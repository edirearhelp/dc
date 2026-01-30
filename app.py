from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

YOUTUBE_API_KEY = "AIzaSyAFiGsGLLv7sAidR0Ka5cpxsE8yCuXKc10"
SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

@app.route("/search")
def search():
    query = request.args.get("q")
    params = {
        "part": "snippet",
        "q": query,
        "key": YOUTUBE_API_KEY,
        "maxResults": 10,
        "type": "video"
    }
    response = requests.get(SEARCH_URL, params=params)
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True)