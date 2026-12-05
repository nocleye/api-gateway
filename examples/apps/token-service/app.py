import os
import time

import click
import jwt
from flask import Flask, request

app = Flask(__name__)

# JWT_SECRET wins over the key file, to sign with another secret on purpose
SECRET = os.environ.get("JWT_SECRET") or open("/keys/hs256.key").read().strip()


def make_token(sub, plan, ttl):
    now = int(time.time())
    claims = {"sub": sub, "plan": plan, "iat": now, "exp": now + ttl}
    return jwt.encode(claims, SECRET, algorithm="HS256")


# a stand-in for a login service: POST {"sub": "alice", "plan": "pro", "ttl": 300}, answers the bare token
@app.post("/token")
def token():
    data = request.get_json()
    return make_token(data["sub"], data.get("plan", "free"), int(data.get("ttl", 300))) + "\n", {"Content-Type": "text/plain"}


# the same from the command line: flask issue alice pro --ttl 300
@app.cli.command("issue")
@click.argument("sub")
@click.argument("plan")
@click.option("--ttl", default=300, help="Seconds, negative for an expired token.")
def issue(sub, plan, ttl):
    print(make_token(sub, plan, ttl))
