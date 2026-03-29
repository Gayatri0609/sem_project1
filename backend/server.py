from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sqlite3
from datetime import datetime
import hashlib
import os
from urllib.parse import urlparse, parse_qs

# Try to import PyMongo
try:
    from pymongo import MongoClient
    PYMONGO_AVAILABLE = True
except ImportError:
    MongoClient = None
    PYMONGO_AVAILABLE = False
    print("⚠️ PyMongo not installed - MongoDB features disabled")

class EaserootsHandler(BaseHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        self.users_db = 'users.db'
        self.bookings_db = 'bookings.db'
        self.init_databases()

        if PYMONGO_AVAILABLE:
            try:
                self.mongo_client = MongoClient("mongodb://localhost:27017/")
                self.mongo_db = self.mongo_client["event_planning"]
                self.users_collection = self.mongo_db.users
                self.bookings_collection = self.mongo_db.bookings
                self.vendors_collection = self.mongo_db.vendors
                print("✅ MongoDB connected successfully!")
            except Exception as e:
                print("❌ MongoDB connection failed:", e)
        else:
            print("⚠️ MongoDB not available - using SQLite only")

        super().__init__(*args, **kwargs)

    def init_databases(self):
        conn = sqlite3.connect(self.users_db)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mobile TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()

        conn = sqlite3.connect(self.bookings_db)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                date TEXT NOT NULL,
                location TEXT NOT NULL,
                details TEXT,
                vendors TEXT,
                user_mobile TEXT,
                user_email TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'confirmed'
            )
        """)
        conn.commit()
        conn.close()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    def send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Credentials", "true")

    def send_json_response(self, data, status_code=200):
        self.send_response(status_code)
        self.send_header("Content-type", "application/json")
        self.send_cors_headers()
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def read_json_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length > 0:
            return json.loads(self.rfile.read(length).decode())
        return {}

    def do_GET(self):
        if self.path == "/":
            self.serve_html()
        elif self.path.startswith("/static/"):
            self.serve_static()
        elif self.path == "/api/vendors":
            self.get_vendors()
        elif self.path == "/api/categories":
            self.get_categories()
        elif self.path == "/api/features":
            self.get_features()
        elif self.path == "/api/health":
            self.health_check()
        else:
            self.send_json_response({"success": False, "error": "Endpoint not found"}, 404)

    def do_POST(self):
        if self.path == "/api/register":
            self.register_user()
        elif self.path == "/api/login":
            self.login_user()
        elif self.path == "/api/book":
            self.book_event()
        elif self.path == "/api/feature-select":
            self.feature_select()
        else:
            self.send_json_response({"success": False, "error": "Endpoint not found"}, 404)

    def serve_html(self):
        try:
            with open("templates/index.html", "r", encoding="utf-8") as f:
                html = f.read()

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(html.encode())
        except FileNotFoundError:
            self.send_json_response({"success": False, "error": "Frontend not found"}, 404)

    def serve_static(self):
        try:
            path = self.path[1:]
            if os.path.exists(path):
                with open(path, "rb") as f:
                    content = f.read()

                self.send_response(200)
                if path.endswith(".png"):
                    self.send_header("Content-type", "image/png")
                elif path.endswith(".jpg") or path.endswith(".jpeg"):
                    self.send_header("Content-type", "image/jpeg")
                else:
                    self.send_header("Content-type", "application/octet-stream")

                self.send_cors_headers()
                self.end_headers()
                self.wfile.write(content)

            else:
                self.send_json_response({"success": False, "error": "File not found"}, 404)

        except Exception as e:
            self.send_json_response({"success": False, "error": str(e)}, 500)

    def get_vendors(self):
        data = [
            {"id": 1, "name": "Catering", "category": "Catering", "img": "/static/images/caterers.png"},
            {"id": 2, "name": "Decor", "category": "Decor", "img": "/static/images/decoraters.png"},
            {"id": 3, "name": "DJ Beats", "category": "Sound-DJs", "img": "/static/images/Dj.png"},
            {"id": 4, "name": "Moments Photo", "category": "Photographers", "img": "/static/images/Photographers.png"},
            {"id": 5, "name": "Glam Artists", "category": "Makeup-Artist", "img": "/static/images/Makeup_Artist.png"},
            {"id": 6, "name": "Fashion House", "category": "Fashion-Designer", "img": "/static/images/Fashion_designer.png"},
            {"id": 7, "name": "Venue", "category": "Venue", "img": "/static/images/Venues.png"}
        ]
        self.send_json_response(data)

    def get_categories(self):
        categories = [
            {"name": "Wedding", "image": "/static/images/wedding.png"},
            {"name": "Birthday Party", "image": "/static/images/birthday.png"},
            {"name": "Corporate Event", "image": "/static/images/corporate_event.png"},
            {"name": "Workshop", "image": "/static/images/workshops.png"},
            {"name": "Festival", "image": "/static/images/festivals.png"},
            {"name": "Concert Party", "image": "/static/images/concert_party.png"},
            {"name": "Fashion Show", "image": "/static/images/fashion_show.png"},
            {"name": "College Fest", "image": "/static/images/college_fest.png"},
        ]
        self.send_json_response(categories)

    def get_features(self):
        feature_data = {
            "local-event": {
                "title": "Local Event Discovery & Venue Selection",
                "description": "Find nearby event spots and halls.",
                "options": ["Nearby Halls", "Outdoor Venues", "Garden Venues"]
            }
        }
        self.send_json_response(feature_data)

    def register_user(self):
        try:
            data = self.read_json_body()
            mobile = data.get("mobile", "").strip()
            email = data.get("email", "").strip()
            password = data.get("password", "").strip()

            if not mobile or not email or not password:
                self.send_json_response({"success": False, "error": "All fields required"}, 400)
                return

            if len(mobile) != 10 or not mobile.isdigit():
                self.send_json_response({"success": False, "error": "Mobile must be 10 digits"}, 400)
                return

            conn = sqlite3.connect(self.users_db)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE mobile = ? OR email = ?", (mobile, email))
            if cursor.fetchone():
                conn.close()
                self.send_json_response({"success": False, "error": "Mobile or Email already registered"}, 400)
                return

            hashed = self.hash_password(password)
            cursor.execute("INSERT INTO users (mobile, email, password) VALUES (?, ?, ?)",
                           (mobile, email, hashed))
            conn.commit()
            conn.close()

            if PYMONGO_AVAILABLE:
                try:
                    self.users_collection.insert_one({
                        "mobile": mobile,
                        "email": email,
                        "password": hashed,
                        "created_at": datetime.now()
                    })
                except Exception as e:
                    print("❌ MongoDB sync failed:", e)

            self.send_json_response({
                "success": True,
                "message": "Account created successfully!"
            }, 201)

        except Exception as e:
            self.send_json_response({"success": False, "error": str(e)}, 500)

    def login_user(self):
        try:
            data = self.read_json_body()
            mobile = data.get("mobile", "").strip()
            email = data.get("email", "").strip()
            password = data.get("password", "").strip()

            if not mobile or not email or not password:
                self.send_json_response({"success": False, "error": "All fields required"}, 400)
                return

            conn = sqlite3.connect(self.users_db)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE mobile = ? AND email = ?", (mobile, email))
            user = cursor.fetchone()
            conn.close()

            if not user or user[3] != self.hash_password(password):
                self.send_json_response({"success": False, "error": "Invalid credentials"}, 401)
                return

            # ✔ FIXED → response must be inside try block
            self.send_json_response({
                "success": True,
                "message": "Login successful",
                "user": {
                    "mobile": user[1],
                    "email": user[2]
                }
            })

        except Exception as e:
            self.send_json_response({"success": False, "error": str(e)}, 500)

    def book_event(self):
        try:
            data = self.read_json_body()

            required = ["type", "date", "location", "details", "vendors"]
            if not all(k in data for k in required):
                self.send_json_response({"success": False, "error": "Missing fields"}, 400)
                return

            conn = sqlite3.connect(self.bookings_db)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO bookings (type, date, location, details, vendors, user_mobile, user_email)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (data["type"], data["date"], data["location"], data["details"],
                  json.dumps(data["vendors"]), data.get("user_mobile", ""), data.get("user_email", "")))
            conn.commit()
            booking_id = cursor.lastrowid
            conn.close()

            if PYMONGO_AVAILABLE:
                try:
                    self.bookings_collection.insert_one({
                        **data,
                        "timestamp": datetime.now(),
                        "status": "confirmed"
                    })
                except Exception as e:
                    print("❌ MongoDB sync failed:", e)

            self.send_json_response({
                "success": True,
                "message": "Event booked successfully!",
                "booking_id": booking_id
            }, 201)

        except Exception as e:
            self.send_json_response({"success": False, "error": str(e)}, 500)

    def feature_select(self):
        try:
            data = self.read_json_body()
            feature = data.get("feature_id")
            option = data.get("option")

            if not feature or not option:
                self.send_json_response({"success": False, "error": "Feature and option required"}, 400)
                return

            self.send_json_response({
                "success": True,
                "message": f"Selected '{option}' for feature {feature}"
            })

        except Exception as e:
            self.send_json_response({"success": False, "error": str(e)}, 500)

    def health_check(self):
        mongo = "connected" if PYMONGO_AVAILABLE else "not available"
        self.send_json_response({
            "status": "healthy",
            "sqlite": "active",
            "mongodb": mongo
        })

def run_server():
    port = 5000
    server = HTTPServer(("localhost", port), EaserootsHandler)
    print(f"🚀 Server running at http://localhost:{port}")
    server.serve_forever()

if __name__ == "__main__":
    run_server()
