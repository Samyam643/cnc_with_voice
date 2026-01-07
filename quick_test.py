import serial
import time

ser = serial.Serial("COM3", 115200)
time.sleep(2)

ser.write(b"G91\n")
ser.write(b"G0 X10\n")
ser.write(b"G90\n")
