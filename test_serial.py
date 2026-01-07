from serial_send import send_lines

send_lines([
    "G21",
    "G90",
    "G0 X20",
    "G0 Y20",
    "G0 X0",
    "G0 Y0"
])
