from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Website Flask kamu berhasil jalan di Vercel 🚀"