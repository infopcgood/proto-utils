import pyvirtualcam as pvcam
from picamera2 import Picamera2
import cv2
import numpy as np

import time

picam2 = Picamera2()
config = picam2.create_video_configuration({"size": (640, 360), "format": "RGB888"})
picam2.align_configuration(config)
print(config['main'])
picam2.configure(config)
picam2.start()
time.sleep(1)

with pvcam.Camera(760, 1040, 24) as cam:
    print(f'Virtual camera {cam.device}')
    frame = np.zeros((cam.height, cam.width, 3), np.uint8)
    while True:
        array = picam2.capture_array("main")
        frame[199:839,199:559,:] = cv2.rotate(array, cv2.ROTATE_90_COUNTERCLOCKWISE)
        cam.send(frame)
        cam.sleep_until_next_frame()
