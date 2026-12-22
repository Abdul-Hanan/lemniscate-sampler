import numpy as np
import cv2


def generate_synthetic_image(width=600, height=600):
    """Generates a vibrant radial gradient test image with geometric rings."""
    img = np.zeros((height, width, 3), dtype=np.uint8)
    center_x, center_y = width // 2, height // 2

    y_coords, x_coords = np.ogrid[:height, :width]
    dist_from_center = np.sqrt(
        (x_coords - center_x) ** 2 + (y_coords - center_y) ** 2
    )

    # Create smooth shifting color gradients
    img[:, :, 0] = (
        np.sin(dist_from_center / 30.0) * 127 + 128
    ).astype(np.uint8)  # Blue
    img[:, :, 1] = (
        np.cos(x_coords / 40.0) * 127 + 128
    ).astype(np.uint8)  # Green
    img[:, :, 2] = (
        np.sin(y_coords / 40.0) * 127 + 128
    ).astype(np.uint8)  # Red

    # Draw some concentric circles to make color variations distinct
    for r in range(50, 300, 50):
        cv2.circle(img, (center_x, center_y), r, (255 - r, r, 150), 3)

    return img


def extract_lemniscate_pixels(image, num_samples=1000):
    """Extracts pixels along a Bernoulli's lemniscate path centered in the image."""
    height, width, _ = image.shape
    center_x, center_y = width / 2.0, height / 2.0

    # Scale factor for the lemniscate size relative to the image dimensions
    a = min(width, height) * 0.35

    t = np.linspace(0, 2 * np.pi, num_samples)
    denominator = 1.0 + np.sin(t) ** 2

    # Parametric equations for Bernoulli's lemniscate
    x = center_x + (a * np.cos(t)) / denominator
    y = center_y + (a * np.sin(t) * np.cos(t)) / denominator

    # Clip coordinates to stay strictly within image boundaries
    x = np.clip(x, 0, width - 1)
    y = np.clip(y, 0, height - 1)

    # Sample pixels using nearest-neighbor coordinates
    sample_indices_x = np.round(x).astype(int)
    sample_indices_y = np.round(y).astype(int)

    sampled_pixels = image[sample_indices_y, sample_indices_x]

    # Draw the path on a copy of the image for visualization
    annotated_image = image.copy()
    points = np.column_stack((sample_indices_x, sample_indices_y)).astype(
        np.int32
    )
    cv2.polylines(
        annotated_image, [points], isClosed=True, color=(0, 255, 255), thickness=2
    )

    return sampled_pixels, annotated_image


def main():
    print("Generating synthetic test image...")
    image = generate_synthetic_image(width=600, height=600)
    cv2.imwrite("original_image.png", image)

    print("Extracting pixels along the lemniscate path...")
    num_samples = 1200
    sampled_pixels, annotated_image = extract_lemniscate_pixels(
        image, num_samples=num_samples
    )
    cv2.imwrite("annotated_path.png", annotated_image)

    # Reshape the sampled 1D pixel array into a 2D image row (stretching horizontally)
    profile_height = 100
    color_profile = np.tile(sampled_pixels, (profile_height, 1, 1))

    cv2.imwrite("lemniscate_profile.png", color_profile)
    print("Processing complete. Saved outputs:")
    print(" - original_image.png")
    print(" - annotated_path.png")
    print(" - lemniscate_profile.png")


if __name__ == "__main__":
    main()