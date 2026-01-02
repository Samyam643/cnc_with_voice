import serial
import time

ser = serial.Serial("COM5", 115200, timeout=1)
time.sleep(2)

def send_gcode(lines):
    for line in lines:
        print("Sending:", line)
        ser.write((line + "\n").encode())
        time.sleep(0.1)

