import cv2, os

def extract_events(file: str):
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

