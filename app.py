from flask import Flask, jsonify, send_from_directory
import psutil, time

app = Flask(__name__, static_folder="static")

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

@app.route("/api/stats")
def stats():
    mem = psutil.virtual_memory()
    return jsonify(
        cpu=psutil.cpu_percent(interval=0.3),
        mem=mem.percent,
        mem_used=round(mem.used / 1048576),
        mem_total=round(mem.total / 1048576),
        disk=psutil.disk_usage("/").percent,
        uptime=round((time.time() - psutil.boot_time()) / 3600, 1),
    )
