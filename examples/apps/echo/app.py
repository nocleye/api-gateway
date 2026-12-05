from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.sort_keys = False  # keep the fields in the order below
app.json.compact = False    # pretty print, easier to read with curl

METHODS = ["GET", "POST", "PUT", "PATCH", "DELETE"]


# answers every path with what it received
@app.route("/", defaults={"path": ""}, methods=METHODS)
@app.route("/<path:path>", methods=METHODS)
def echo(path):
    return jsonify(
        method=request.method,
        path=request.path,
        query=request.query_string.decode(),
        headers=dict(request.headers),
        body=request.get_data(as_text=True),
    )
