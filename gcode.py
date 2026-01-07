STEP = 10  # mm

def gcode_for(direction):
    if direction == "LEFT":
        return ["G91", f"G0 X-{STEP}", "G90"]

    if direction == "RIGHT":
        return ["G91", f"G0 X{STEP}", "G90"]

    if direction == "UP":
        return ["G91", f"G0 Y{STEP}", "G90"]

    if direction == "DOWN":
        return ["G91", f"G0 Y-{STEP}", "G90"]

    if direction == "HOME":
        return ["$H"]

    return []
