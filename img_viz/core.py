import os
import random
import matplotlib.pyplot as plt
from PIL import Image

def visualize_random_images(dataset_path, num_images=5):
    """
    Recursively finds all images in dataset_path and displays random samples.
    
    Args:
        dataset_path (str): Path to the root dataset directory.
        num_images (int): Number of random images to display.
    """
    if not dataset_path or not os.path.exists(dataset_path):
        print(f"❌ Error: Path '{dataset_path}' does not exist.")
        return

    print(f"🔍 Scanning '{dataset_path}' for images...")
    
    # 1. Recursively find all valid image files
    all_images = []
    valid_exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}
    
    for root, dirs, files in os.walk(dataset_path):
        for file in files:
            if os.path.splitext(file)[1].lower() in valid_exts:
                full_path = os.path.join(root, file)
                all_images.append(full_path)
    
    if not all_images:
        print("❌ No images found! Check your path structure.")
        return

    print(f"✅ Found {len(all_images)} total images. Showing {num_images} random samples:")

    # 2. Pick random images
    samples = random.sample(all_images, min(num_images, len(all_images)))

    # 3. Plot them
    plt.figure(figsize=(15, 5))
    for i, img_path in enumerate(samples):
        try:
            # Get label from parent folder name
            label = os.path.basename(os.path.dirname(img_path))
            
            img = Image.open(img_path)
            plt.subplot(1, num_images, i + 1)
            plt.imshow(img)
            plt.title(f"Label: {label}\n{os.path.basename(img_path)}", fontsize=9)
            plt.axis("off")
        except Exception as e:
            print(f"Could not load {img_path}: {e}")
            
    plt.tight_layout()
    plt.show()
