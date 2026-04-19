from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
import json, os

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

waitlist = []

@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/waitlist', methods=['POST'])
def join_waitlist():
    data = request.get_json()
    email = data.get('email', '').strip()
    if not email or '@' not in email:
        return jsonify({"status": "error", "message": "Invalid email"}), 400
    if email in waitlist:
        return jsonify({"status": "error", "message": "Already on the waitlist!"}), 409
    waitlist.append(email)
    print(f"[Waitlist] New signup: {email} | Total: {len(waitlist)}")
    return jsonify({"status": "success", "message": "You're on the list!", "count": len(waitlist)})

@app.route('/waitlist/count')
def count():
    return jsonify({"count": len(waitlist)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
