from ml_model import interpret_command
from gcode import gcode_for
from serial_send import send_lines

def move_machine(text):
    direction = interpret_command(text)

    if direction == "UNKNOWN":
        return "Unknown command"

    gcode = gcode_for(direction)
    send_lines(gcode)

    return direction
