from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# Connect to this service's own MongoDB
client = MongoClient("mongodb://admin:password@products-db:27017/")
db = client["products_db"]
products = db["products"]

# Health check
@app.route("/products/health")
def health():
    return jsonify({"status": "products service is running"}), 200

# Create a product
@app.route("/products", methods=["POST"])
def create_product():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("price"):
        return jsonify({"error": "name and price are required"}), 400

    product = {
        "name": data["name"],
        "price": data["price"],
        "stock": data.get("stock", 0)
    }
    result = products.insert_one(product)
    return jsonify({"message": "product created", "id": str(result.inserted_id)}), 201

# Get all products
@app.route("/products", methods=["GET"])
def get_products():
    all_products = []
    for product in products.find():
        product["_id"] = str(product["_id"])
        all_products.append(product)
    return jsonify(all_products), 200

# Get single product by ID
@app.route("/products/<product_id>", methods=["GET"])
def get_product(product_id):
    try:
        product = products.find_one({"_id": ObjectId(product_id)})
        if not product:
            return jsonify({"error": "product not found"}), 404
        product["_id"] = str(product["_id"])
        return jsonify(product), 200
    except:
        return jsonify({"error": "invalid product id"}), 400

# Update product stock
@app.route("/products/<product_id>", methods=["PUT"])
def update_product(product_id):
    try:
        data = request.get_json()
        result = products.update_one(
            {"_id": ObjectId(product_id)},
            {"$set": data}
        )
        if result.matched_count == 0:
            return jsonify({"error": "product not found"}), 404
        return jsonify({"message": "product updated"}), 200
    except:
        return jsonify({"error": "invalid product id"}), 400

# Delete a product
@app.route("/products/<product_id>", methods=["DELETE"])
def delete_product(product_id):
    try:
        result = products.delete_one({"_id": ObjectId(product_id)})
        if result.deleted_count == 0:
            return jsonify({"error": "product not found"}), 404
        return jsonify({"message": "product deleted"}), 200
    except:
        return jsonify({"error": "invalid product id"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)