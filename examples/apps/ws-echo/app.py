from flask import Flask
from flask_sock import Sock

app = Flask(__name__)
sock = Sock(app)


# echoes every message back, on any path under /ws/
@sock.route("/ws/<path:name>")
def echo(ws, name):
    while True:
        ws.send("echo: " + ws.receive())
