from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# Connect to this service's own MongoDB
client = MongoClient("mongodb://admin:password@users-db:27017/")
db = client["users_db"]
users = db["users"]

# Health check
@app.route("/users/health")
def health():
    return jsonify({"status": "users service is running"}), 200

# Create a user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "name and email are required"}), 400
    
    # Check if email already exists
    if users.find_one({"email": data["email"]}):
        return jsonify({"error": "email already exists"}), 409
    
    user = {
        "name": data["name"],
        "email": data["email"]
    }
    result = users.insert_one(user)
    return jsonify({"message": "user created", "id": str(result.inserted_id)}), 201

# Get all users
@app.route("/users", methods=["GET"])
def get_users():
    all_users = []
    for user in users.find():
        user["_id"] = str(user["_id"])
        all_users.append(user)
    return jsonify(all_users), 200

# Get single user by ID
@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    try:
        user = users.find_one({"_id": ObjectId(user_id)})
        if not user:
            return jsonify({"error": "user not found"}), 404
        user["_id"] = str(user["_id"])
        return jsonify(user), 200
    except:
        return jsonify({"error": "invalid user id"}), 400

# Delete a user
@app.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    try:
        result = users.delete_one({"_id": ObjectId(user_id)})
        if result.deleted_count == 0:
            return jsonify({"error": "user not found"}), 404
        return jsonify({"message": "user deleted"}), 200
    except:
        return jsonify({"error": "invalid user id"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)