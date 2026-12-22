# Lemniscate Sampler

Extracts pixel colors along a parametric figure-eight (lemniscate) path from an image and unwraps them into a continuous linear color gradient profile.

## What it Does

1. Generates a synthetic multicolored gradient image.
2. Computes the geometric coordinates of Bernoulli's lemniscate centered in the frame.
3. Samples pixel color values continuously along this figure-eight trajectory.
4. Saves the results to disk without requiring a display server (headless compatible).

## Outputs Generated

- `original_image.png`: The starting synthetic background image.
- `annotated_path.png`: The source image overlaid with the yellow lemniscate sampling path.
- `lemniscate_profile.png`: The extracted pixel values stretched horizontally into a continuous visual ribbon.

## Running the Project

```bash
pip install -r requirements.txt
python main.py
```