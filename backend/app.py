from flask import Flask, jsonify, request
from db import get_db_connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# ---------------- HOME ----------------

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "E-commerce API is running!"
    })


# ---------------- CUSTOMERS ----------------

@app.route("/customers", methods=["GET"])
def get_customers():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM customers")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/customers", methods=["POST"])
def add_customer():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO customers
        (customer_name, email, city)
        VALUES (%s, %s, %s)""",
        (data["customer_name"], data["email"], data.get("city"))
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Customer added", "customer_id": new_id}), 201


# ---------------- ADDRESSES ----------------

@app.route("/addresses", methods=["GET"])
def get_addresses():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM addresses")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/addresses", methods=["POST"])
def add_address():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO addresses
        (customer_id, street, city, pincode)
        VALUES (%s, %s, %s, %s)""",
        (data["customer_id"], data["street"],
         data["city"], data["pincode"])
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Address added", "address_id": new_id}), 201


# ---------------- CATEGORIES ----------------

@app.route("/categories", methods=["GET"])
def get_categories():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM categories")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/categories", methods=["POST"])
def add_category():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO categories (category_name) VALUES (%s)",
        (data["category_name"],)
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Category added", "category_id": new_id}), 201


# ---------------- PRODUCTS ----------------

@app.route("/products", methods=["GET"])
def get_products():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM products WHERE product_id = %s",
        (product_id,)
    )
    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(result)


@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO products
        (product_name, category_id, price, stock)
        VALUES (%s, %s, %s, %s)""",
        (data["product_name"], data["category_id"],
         data["price"], data["stock"])
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Product added", "product_id": new_id}), 201


@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """UPDATE products
        SET product_name = %s, category_id = %s,
        price = %s, stock = %s
        WHERE product_id = %s""",
        (data["product_name"], data["category_id"],
         data["price"], data["stock"], product_id)
    )

    connection.commit()
    updated = cursor.rowcount

    cursor.close()
    connection.close()

    if updated == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product updated"})


@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM products WHERE product_id = %s",
        (product_id,)
    )

    connection.commit()
    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product deleted"})


# ---------------- ORDERS ----------------

@app.route("/orders", methods=["GET"])
def get_orders():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM orders")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/orders", methods=["POST"])
def add_order():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO orders
        (customer_id, address_id, total_amount, order_status)
        VALUES (%s, %s, %s, %s)""",
        (data["customer_id"], data["address_id"],
         data["total_amount"], data.get("order_status", "Pending"))
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Order created", "order_id": new_id}), 201


# ---------------- ORDER ITEMS ----------------

@app.route("/order-items", methods=["GET"])
def get_order_items():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT oi.order_item_id, oi.order_id,
               oi.product_id, p.product_name,
               oi.quantity, oi.price
        FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
    """)

    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


# ---------------- PAYMENTS ----------------

@app.route("/payments", methods=["GET"])
def get_payments():
    connection = get_db_connector()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM payments")
    result = cursor.fetchall()

    cursor.close()
    connection.close()
    return jsonify(result)


@app.route("/payments", methods=["POST"])
def add_payment():
    data = request.get_json()

    connection = get_db_connector()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO payments
        (order_id, amount, payment_method, payment_status)
        VALUES (%s, %s, %s, %s)""",
        (data["order_id"], data["amount"],
         data["payment_method"],
         data.get("payment_status", "Pending"))
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({"message": "Payment record added", "payment_id": new_id}), 201


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    app.run(debug=True)