from serial_send import send_gcode

send_gcode([
    "G21",        # mm mode
    "G90",        # absolute positioning
    "G0 X10 Y10"  # move
])
