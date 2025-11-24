import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 800)):

    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)

            img_resized = img.resize(size)
            save_path = os.path.join(output_folder, filename)

            img_resized.save(save_path)
            print(f"Resized: {filename}")


resize_images(
    r"C:\Users\ismai\OneDrive\Documents\Intership_tasks\task7\input_images",
    r"C:\Users\ismai\OneDrive\Documents\Intership_tasks\task7\output_images",
    size=(400, 400)
)
