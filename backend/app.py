from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
import os

from room_manager import RoomManager
from utils import validate_username, validate_room_id

BUILD_PATH = "../frontend/build"

app = Flask(__name__, static_folder=BUILD_PATH)  # Adjust the path
CORS(app)

room_manager = RoomManager()

@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify({"message": "Hello from Flask!"})

@app.route('/api/joinRoom', methods=['POST'])
def join_room():
    data = request.get_json()
    
    try:

        validate_username(data['username'])
        validate_room_id(data['roomID'])

        room_manager.join_room(data['roomID'], data['username'])

    except ValueError as e:
        print(str(e))
        return jsonify({"error": str(e)}), 400

    return jsonify({"status": "Joined room successfully!"})

# Serve React static files
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_react_app(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True)