# Smart Vision

Smart Vision compares a reference image with frames extracted from a video. It uses OpenCV to detect edges in the reference image, preview moving foreground in the video, and draw ORB feature matches between the reference and each saved frame.

The bundled sample contains a book photo and a video of the same scene.

![Book reference photo, Canny edge map, sample video frame, and MOG2 foreground mask](docs/images/sample-processing.png)

*The reference becomes a single-channel edge map. The foreground mask highlights changes detected by the video background model.*

## How it works

```mermaid
flowchart LR
    A["Reference image"] --> B["Resize, blur, and detect edges"]
    B --> C["ORB descriptors"]
    D["Input video"] --> E["Extract and save numbered frames"]
    D --> F["MOG2 foreground preview"]
    E --> G["Grayscale frames and ORB descriptors"]
    C --> H["Brute-force feature matching"]
    G --> H
    H --> I["Match preview and numbered JPEG"]
```

The reference image is resized to 1280 × 720, smoothed with a Gaussian blur, and processed with Canny edge detection. For each saved frame, ORB extracts features from the reference edge map and the grayscale video frame. OpenCV compares the descriptors and draws up to 20 matches.

![ORB matching output with the reference edge map on the left and video frame 10 on the right](docs/images/sample-matches.jpg)

*Sample output for frame 10. Each line connects two keypoints paired by the matcher.*

## Run the sample

Use a Python environment with desktop display support. The video preview uses OpenCV windows, and the match previews use Matplotlib. The sample was verified with Python 3.10.

From the project directory, with your environment activated, install the dependencies and create the output directories.

```bash
python -m pip install opencv-python numpy matplotlib pyyaml
mkdir -p data/output_frames data/output
```

Run the sample using paths relative to the project directory. The explicit arguments override the absolute paths in the bundled YAML.

```bash
python run.py configs/default.yaml \
  --image_path data/input/images/Book_image.jpeg \
  --video_path data/input/videos/Book_video.mp4 \
  --input_frame data/output_frames/Frame \
  --output_path data/output/Match
```

Let the video reach the end, or press **Esc** in the OpenCV preview to stop extracting frames early. Close each Matplotlib match window to save that result and advance to the next frame.

| Files | Contents |
| --- | --- |
| `data/output_frames/Frame0.jpg`, `Frame1.jpg`, … | Extracted frames with the frame number overlaid |
| `data/output/Match0.jpg`, `Match1.jpg`, … | Side-by-side feature match previews |

The matcher starts at frame 0 and stops at the first missing JPEG. For a new video, use a fresh frame prefix or clear the previous run's frames before starting so older files with the same prefix are excluded.

## Configuration

Edit [configs/default.yaml](configs/default.yaml) to set your preferred paths and Canny settings. Once the paths point to your files and the output directories exist, you can run `python run.py configs/default.yaml` without overrides.

| YAML setting | CLI override | Purpose |
| --- | --- | --- |
| `image_processing.input_path` | `--image_path` | Reference image |
| `video_processing.input_path` | `--video_path` | Input video |
| `video_processing.output_frames` | `--input_frame` | Frame filename prefix, such as `data/output_frames/Frame` |
| `output_path` | `--output_path` | Match filename prefix, such as `data/output/Match` |
| `image_processing.kernel_size` | | Gaussian kernel width and height. Use a positive odd integer. The default is 5. |
| `image_processing.t_lower` and `t_upper` | | Lower and upper Canny thresholds. The defaults are 50 and 150. |

The program appends the frame number and `.jpg` directly to each output prefix.
