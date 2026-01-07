from flask import Flask, render_template, request, jsonify
from cnc_control import move_machine

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def command():
    data = request.json
    text = data.get("command", "").lower()

    result = move_machine(text)

    return jsonify({
        "status": "ok",
        "action": result
    })

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("gcode")
    if not file:
        return jsonify({"error": "No file"}), 400

    lines = file.read().decode().splitlines()

    from serial_send import send_lines
    send_lines(lines)

    return jsonify({"status": "uploaded"})

if __name__ == "__main__":
    app.run(debug=True)
