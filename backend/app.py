from flask import Flask, request, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# -----------------------------
# Database connection
# -----------------------------
def get_db_connection():
    return mysql.connector.connect(
        host="127.0.0.1",      # change to your server IP if remote DB
        port=3306,
        user="tunewave_admin",
        password="Admin@123",
        database="tunewave_aiqc"
    )

# -----------------------------
# Test DB connection
# -----------------------------
@app.route("/testdb", methods=["GET"])
def testdb():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT NOW()")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return f"✅ Database connection works! Current DB time: {result[0]}"
    except Exception as e:
        return f"❌ Database connection failed: {str(e)}"

# -----------------------------
# Debug: Which DB are we using?
# -----------------------------
@app.route("/whichdb", methods=["GET"])
def whichdb():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE()")
        db_name = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return f"ℹ️ Flask is connected to database: {db_name}"
    except Exception as e:
        return f"❌ Error checking DB: {str(e)}"

# -----------------------------
# Signup route
# -----------------------------
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    print("📩 Signup data received:", data)  # Debug log

    name, email, password = data.get("name"), data.get("email"), data.get("password")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # ✅ Ensure table exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(120) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL
            )
        """)

        # Check duplicate email
        cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({"message": "Email already exists!"}), 400

        # Insert new user
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )
        conn.commit()   # ✅ commit insert
        print(f"✅ Inserted user: {name}, {email}")  # Debug log

        cursor.close()
        conn.close()
        return jsonify({"message": "Signup successful!"}), 200

    except Exception as e:
        print("❌ Signup error:", str(e))  # Debug log
        return jsonify({"message": f"Error: {str(e)}"}), 500

# -----------------------------
# Login route
# -----------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    print("🔑 Login data received:", data)  # Debug log

    email, password = data.get("email"), data.get("password")

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, name, email FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            print(f"✅ Login successful for {email}")  # Debug log
            return jsonify({
                "message": "Login successful!",
                "user": user
            }), 200
        else:
            print(f"❌ Invalid login for {email}")  # Debug log
            return jsonify({"message": "Invalid email or password!"}), 401

    except Exception as e:
        print("❌ Login error:", str(e))  # Debug log
        return jsonify({"message": f"Error: {str(e)}"}), 500

# -----------------------------
# Run app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
