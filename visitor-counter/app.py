from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host="redis", port=6379)

@app.route("/")
def home():
    count = r.incr("visits")
    return f"You are visitor number {count}\n"

app.run(host="0.0.0.0", port=5002)
