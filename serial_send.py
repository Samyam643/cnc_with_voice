import time
import serial

ser = None

def connect():
    global ser
    try:
        ser = serial.Serial("COM3", 115200, timeout=1)
        time.sleep(2)
        print("✅ Arduino connected on COM3")
        return True
    except Exception as e:
        print("❌ Serial error:", e)
        ser = None
        return False

def send_lines(lines):
    global ser

    if ser is None:
        if not connect():
            print("⚠️ Running in simulation mode:", lines)
            return

    for line in lines:
        print("→", line)
        ser.write((line + "\n").encode())
        time.sleep(0.1)
