from flask import Flask, request
from flask_cors import CORS

from controllers.upload_controller import upload_file
from controllers.query_controller import ask_question

from controllers.session_controller import (create_chat,fetch_sessions,fetch_messages)

app = Flask(__name__)

# Enable CORS for React Frontend
CORS(
    app,
    resources={
        r"/*": {
            "origins": "*"
        }
    }
)

# ==========================================
# Health Check
# ==========================================

@app.route("/", methods=["GET"])
def home():
    return {
        "success": True,
        "message": "CSV ChatBot API Running"
    }


# ==========================================
# Upload CSV
# ==========================================

@app.route("/upload", methods=["POST"])
def upload():
    return upload_file(request)


# ==========================================
# Ask Question
# ==========================================

@app.route("/query", methods=["POST"])
def query():
    return ask_question(request)


@app.route("/sessions",methods=["POST"])
def create_new_chat():
    return create_chat()


@app.route("/sessions",methods=["GET"])
def get_all_chats():
    return fetch_sessions()


@app.route("/sessions/<int:session_id>/messages",methods=["GET"])
def get_chat_messages(session_id):
    return fetch_messages(session_id)

# ==========================================
# Run Server
# ==========================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000,
        debug=True
    )