import argparse



def get_args():
 parser = argparse.ArgumentParser(description='Arguments to the user inputs ')
 parser.add_argument('config_path', type=str,help='the configuration yaml file path')
 parser.add_argument('--image_path', default="")
 parser.add_argument('--video_path',default="")
 parser.add_argument('--input_frame', default="")
 parser.add_argument('--output_path', default="")
 return parser.parse_args()

def update_configs(config,args):
 if args.image_path:
  config["image_processing"]["input_path"] = args.image_path
 if args.video_path:
  config["video_processing"]["input_path"] = args.video_path
 if args.input_frame:
  config["video_processing"]["output_frames"] = args.input_frame
 if args.output_path:
  config["output_path"] = args.output_path

 return config



