from flask import Flask, jsonify, request
from flask_cors import CORS
import sys
import os

# باش السيرفر يلقى الملفات ديال المشروع
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.api import AnimeAPI

app = Flask(__name__)
CORS(app) # ضروري باش المتصفح يسمح للموقع ديالك يتواصل مع السيرفر

# إنشاء نسخة من المحرك
api = AnimeAPI()

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify({"error": "Missing query parameter"}), 400
    
    results = api.search_anime(query)
    return jsonify([r.__dict__ for r in results])

@app.route('/api/anime/<anime_id>', methods=['GET'])
def get_anime(anime_id):
    details = api.get_anime_details(anime_id)
    return jsonify(details.__dict__)

@app.route('/api/episodes/<anime_id>', methods=['GET'])
def get_episodes(anime_id):
    episodes = api.get_episodes(anime_id)
    return jsonify([e.__dict__ for e in episodes])

@app.route('/api/stream/<anime_id>/<ep_num>', methods=['GET'])
def get_stream(anime_id, ep_num):
    streams = api.get_streaming_servers(anime_id, ep_num)
    if not streams:
        return jsonify({"error": "Streams not found"}), 404
    return jsonify(streams)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
