from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId
import requests

app = Flask(__name__)

# Connect to this service's own MongoDB
client = MongoClient("mongodb://admin:password@orders-db:27017/")
db = client["orders_db"]
orders = db["orders"]

# URLs of the other services (container names work as hostnames)
USERS_SERVICE_URL = "http://users-service:5000"
PRODUCTS_SERVICE_URL = "http://products-service:5001"

# Health check
@app.route("/orders/health")
def health():
    return jsonify({"status": "orders service is running"}), 200

# Create an order
@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    if not data or not data.get("user_id") or not data.get("product_id") or not data.get("quantity"):
        return jsonify({"error": "user_id, product_id and quantity are required"}), 400

    # Step 1 — verify user exists
    try:
        user_response = requests.get(f"{USERS_SERVICE_URL}/users/{data['user_id']}")
        if user_response.status_code == 404:
            return jsonify({"error": "user not found"}), 404
        user = user_response.json()
    except:
        return jsonify({"error": "could not reach users service"}), 503

    # Step 2 — verify product exists
    try:
        product_response = requests.get(f"{PRODUCTS_SERVICE_URL}/products/{data['product_id']}")
        if product_response.status_code == 404:
            return jsonify({"error": "product not found"}), 404
        product = product_response.json()
    except:
        return jsonify({"error": "could not reach products service"}), 503

    # Step 3 — check stock
    if product["stock"] < data["quantity"]:
        return jsonify({"error": "not enough stock"}), 400

    # Step 4 — save the order
    order = {
        "user_id": data["user_id"],
        "user_name": user["name"],
        "product_id": data["product_id"],
        "product_name": product["name"],
        "quantity": data["quantity"],
        "total_price": product["price"] * data["quantity"]
    }
    result = orders.insert_one(order)

    # Step 5 — update product stock
    new_stock = product["stock"] - data["quantity"]
    requests.put(
        f"{PRODUCTS_SERVICE_URL}/products/{data['product_id']}",
        json={"stock": new_stock}
    )

    return jsonify({
        "message": "order created",
        "id": str(result.inserted_id),
        "total_price": order["total_price"]
    }), 201

# Get all orders
@app.route("/orders", methods=["GET"])
def get_orders():
    all_orders = []
    for order in orders.find():
        order["_id"] = str(order["_id"])
        all_orders.append(order)
    return jsonify(all_orders), 200

# Get single order by ID
@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    try:
        order = orders.find_one({"_id": ObjectId(order_id)})
        if not order:
            return jsonify({"error": "order not found"}), 404
        order["_id"] = str(order["_id"])
        return jsonify(order), 200
    except:
        return jsonify({"error": "invalid order id"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)