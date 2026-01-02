from flask import Flask, render_template, request, jsonify
from cnc_control import send_gcode, text_to_gcode

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def command():
    try:
        data = request.get_json()
        mode = data.get("mode")
        command = data.get("command")

        # Convert text → G-code
        gcode = text_to_gcode(mode, command)
        send_gcode(gcode)

        return jsonify({"status": "Command sent to CNC"})
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)}), 500

@app.route("/upload", methods=["POST"])
def upload():
    try:
        file = request.files["gcode"]
        lines = file.read().decode().splitlines()
        send_gcode(lines)
        return jsonify({"status": "G-code executed"})
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
