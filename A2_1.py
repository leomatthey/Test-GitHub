from flask import Flask, request, jsonify
from langdetect import detect
import os

app = Flask(__name__)

# Endpoint 0: home
@app.route('/')
def home():
    return 'Language detection and instance info API'


# Endpoint 1: Language detection
@app.route('/language')
def language():
    text = request.args.get('text')
    if not text:
        return 'Missing text parameter', 400
    lang = detect(text)
    return f'Detected language: {lang}'


# Endpoint 2: Instance info
@app.route('/instance')
def instance():
    try:
        dirs = os.listdir('/var/lib/cloud/instances/')
        return dirs[0]
    except Exception as e:
        return f'Error accessing instance info: {e}', 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


# These are the nex features