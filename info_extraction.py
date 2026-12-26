import cv2, os
import numpy as np

#TODO: make it dynamic (should be able to work for different set ups)

#this is for my own set up
kill_box_location = [87, 1405, 371, 494]

def extract_frame(file: str, sample_rate: int):
    #check errors here
    video = cv2.VideoCapture(file)

    fps = video.get(cv2.CAP_PROP_FPS)
    os.makedirs("frames", exist_ok=True)

    i = 0
    while True:
        ret, frame = video.read()

        if not ret:
            break

        if i % round(fps) == 0:
            cv2.imwrite(f"frames/{i//round(fps):05d}.png", frame)
        i += 1

    video.release()

def extract_kill_box(img: np.ndarray):

    y,x,h,w = kill_box_location

    kill_box = img[y:y+h, x:x+w].copy()
    cv2.imshow("killbox", kill_box)
    cv2.waitKey(0)
