from flask import Flask, request, jsonify, send_from_directory
from backend.order_tracker import OrderTracker
from backend.in_memory_storage import InMemoryStorage

app = Flask(__name__, static_folder='../frontend')
in_memory_storage = InMemoryStorage()
order_tracker = OrderTracker(in_memory_storage)

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/orders', methods=['POST'])
def add_order_api():
    order_data = request.get_json()
    if not isinstance(order_data, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400

    required_fields = ("order_id", "item_name", "quantity", "customer_id")
    missing_fields = [field for field in required_fields if field not in order_data]
    if missing_fields:
        return jsonify({"error": f"Missing required fields: {', '.join(missing_fields)}."}), 400

    status = order_data.get("status", "pending")
    try:
        order_tracker.add_order(
            order_data["order_id"],
            order_data["item_name"],
            order_data["quantity"],
            order_data["customer_id"],
            status=status,
        )
    except ValueError as error:
        status_code = 409 if "already exists" in str(error) else 400
        return jsonify({"error": str(error)}), status_code

    order = {
        "order_id": order_data["order_id"],
        "item_name": order_data["item_name"],
        "quantity": order_data["quantity"],
        "customer_id": order_data["customer_id"],
        "status": status,
    }
    return jsonify(order), 201

@app.route('/api/orders/<string:order_id>', methods=['GET'])
def get_order_api(order_id):
    try:
        order = order_tracker.get_order_by_id(order_id)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    if order is None:
        return jsonify({"error": f"Order with ID '{order_id}' was not found."}), 404
    return jsonify(order), 200

@app.route('/api/orders/<string:order_id>/status', methods=['PUT'])
def update_order_status_api(order_id):
    request_data = request.get_json()
    if not isinstance(request_data, dict) or "new_status" not in request_data:
        return jsonify({"error": "Request body must include 'new_status'."}), 400

    try:
        order = order_tracker.update_order_status(order_id, request_data["new_status"])
    except ValueError as error:
        status_code = 404 if "does not exist" in str(error) else 400
        return jsonify({"error": str(error)}), status_code
    return jsonify(order), 200

@app.route('/api/orders', methods=['GET'])
def list_orders_api():
    if "status" not in request.args:
        return jsonify(order_tracker.list_all_orders()), 200

    try:
        orders = order_tracker.list_orders_by_status(request.args["status"])
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    return jsonify(orders), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
