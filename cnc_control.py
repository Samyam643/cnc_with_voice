# cnc_control.py

# ---- MOCK SERIAL ----
class MockSerial:
    def write(self, data):
        print("MOCK SEND:", data.decode().strip())

ser = MockSerial()

# ---- FUNCTIONS ----
def send_gcode(lines):
    for line in lines:
        line = line.strip()
        if line:
            ser.write((line + "\n").encode())

def text_to_gcode(mode, text):
    if mode == "WRITING":
        return [
            "G21",        # mm mode
            "G90",        # absolute positioning
            "G0 X10 Y10"  # start position
        ]
    elif mode == "DRAWING":
        return [
            "G21",
            "G90",
            "G1 X50 Y50 F1500"  # draw move
        ]
    return []
