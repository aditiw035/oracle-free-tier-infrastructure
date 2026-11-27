from flask import Flask
import socket
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>Hosted on Oracle Cloud Always Free (auto-deployed!)</h1>
    <p>Running inside a Docker container.</p>
    <p>Container ID: {socket.gethostname()}</p>
    <p>Server time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    """
