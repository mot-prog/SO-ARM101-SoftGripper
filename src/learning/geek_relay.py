import sys
import time

import cv2
import pyfakewebcam
from supercamera import Camera

# Read the port from the command line, default to video9 if none provided
target_port = sys.argv[1] if len(sys.argv) > 1 else "/dev/video9"

print("Connecting to Geek Szitman camera...")
try:
    cam = Camera()  # Automatically finds the 2ce3:3828 device
except Exception as e:
    print(f"Could not find the camera. Is it plugged in? Error: {e}")
    exit(1)

width, height = 640, 480
fake = pyfakewebcam.FakeWebcam(target_port, width, height)

print(f"Streaming Geek Camera to {target_port}... (Running in background)")

while True:
    ret, frame = cam.read()
    if not ret:
        time.sleep(0.01)
        continue

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    fake.schedule_frame(frame_rgb)
