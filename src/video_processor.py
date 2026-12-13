import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt


def process_video(video_path, config):

    bgSub = cv.createBackgroundSubtractorMOG2()

    cap = cv.VideoCapture(video_path)
    f = 0
    if not cap.isOpened():
        print("could not open the video")
        exit()
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        fgMask = bgSub.apply(frame)
        cv.rectangle(frame,(10,2), (100,20), (255,255,255), -1)
        cv.putText(frame,str(cap.get(cv.CAP_PROP_POS_FRAMES)),(15, 15), cv.FONT_HERSHEY_SIMPLEX, 0.5,(0,0,0,0))

        cv.imwrite(config["video_processing"]["output_frames"] + str(f) + '.jpg', frame)
        f = f+1

        cv.imshow("Video", frame)
        cv.imshow("Forground", fgMask)




        k = cv.waitKey(10) & 0xff
        if k == 27:
            break

    cap.release()
    cv.destroyAllWindows()


