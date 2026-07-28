import time

import cv2
import pyfakewebcam
from supercamera import Camera

print("Connecting to Geek Szitman camera...")
try:
    cam = Camera()  # Automatically finds the 2ce3:3828 device
except Exception as e:
    print(f"Could not find the camera. Is it plugged in? Error: {e}")
    exit(1)

# The camera natively outputs 640x480
width, height = 640, 480
fake = pyfakewebcam.FakeWebcam("/dev/video9", width, height)

print("Streaming Geek Camera to /dev/video9... (Keep this running!)")

while True:
    ret, frame = cam.read()
    if not ret:
        time.sleep(0.01)
        continue

    # Pyfakewebcam expects standard RGB, but OpenCV reads in BGR
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Push the frame to the virtual webcam
    fake.schedule_frame(frame_rgb)
