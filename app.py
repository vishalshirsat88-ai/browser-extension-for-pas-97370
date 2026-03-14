import os

from flask import Flask, jsonify

app = Flask(__name__)

port = int(os.environ.get("PORT", 5000))

@app.route('/', methods=['GET'])
def home():
    return jsonify({'message': 'Welcome to AI-powered password management and security browser extension'})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=port)
