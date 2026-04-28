from flask import Flask, request, jsonify

app = Flask(__name__)

# Mock database of user profiles
profiles = {
    "1": {
        "name": "Alice",
        "secret_note": "Alice's Private Key: 12345"
    },
    "2": {
        "name": "Bob",
        "secret_note": "Bob's Private Key: Hello World"
    }
}

@app.route('/api/profile/<user_id>')
def get_profile(user_id):
    # SIMULATED IDOR: Checks for user token, but doesn't verify if the token belongs to the requested user_id
    auth_token = request.headers.get("Authorization")

    if not auth_token:
        return jsonify({"error": "Unauthorized"}), 401
    
    return jsonify(profiles.get(user_id, {"error": "User not found"}))

if __name__ == '__main__':
    app.run(port=5000)
