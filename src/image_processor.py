import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt

def process_image(path, config):
    img = cv.imread(path)
    if img is not None:
        resized_img = cv.resize(img,[1280, 720])
        resized_img = cv.cvtColor(resized_img, cv.COLOR_BGR2RGB)
        kernel_size = config['image_processing']['kernel_size']
        gauss_img = cv.GaussianBlur(resized_img, (kernel_size, kernel_size), sigmaX=0)
        canny_img = cv.Canny(gauss_img,config['image_processing']['t_lower'], config['image_processing']['t_upper'])

        print(f"The original image shape is {img.shape}")
        print(f"The output image shape is {canny_img.shape}")

        return canny_img






