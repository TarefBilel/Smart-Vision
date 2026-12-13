import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
from src.image_processor import process_image
from src.video_processor import process_video


def feature_matcher(query_path, train_path, config, frame_index):

    query_img = process_image(query_path, config)
    train_img = cv.imread(train_path)

    train_img_bw = cv.cvtColor(train_img, cv.COLOR_BGR2GRAY)

    orb = cv.ORB_create()

    queryKeypoints, queryDescriptors = orb.detectAndCompute(query_img, None)
    trainKeypoints, trainDescriptors = orb.detectAndCompute(train_img_bw, None)

    matcher = cv.BFMatcher()
    matches = matcher.match(queryDescriptors, trainDescriptors)

    final_img = cv.drawMatches(query_img, queryKeypoints, train_img, trainKeypoints, matches[:20], None)

    plt.figure(figsize=(10, 6))
    plt.imshow(cv.cvtColor(final_img, cv.COLOR_BGR2RGB))
    plt.title("Feature Matches")
    plt.axis('off')
    plt.show()

    cv.imwrite(f"{config['output_path']}{frame_index}.jpg", final_img)


