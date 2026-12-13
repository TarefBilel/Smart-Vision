from pathlib import Path

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
from src.cli import get_args, update_configs
from src.image_processor import process_image
from src.video_processor import process_video
from src.feature_matcher import feature_matcher
from src.config import load_config


if __name__ == '__main__':
     args = get_args()
     config = load_config(args.config_path)
     config = update_configs(config, args)
     process_image(config["image_processing"]["input_path"], config)
     process_video(config["video_processing"]["input_path"], config)
     frame_prefix = config["video_processing"]["output_frames"]
     i = 0
     while True:
          frame_path = f"{frame_prefix}{i}.jpg"
          if not Path(frame_path).is_file():
               break
          feature_matcher(config["image_processing"]["input_path"], frame_path, config, i)
          i += 1
