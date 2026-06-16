import os
import requests

folder_path = "downloaded_images"
max_images = 50

os.makedirs(folder_path, exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

for i in range(1, max_images + 1):
    img_url = f"https://picsum.photos/800/600?random={i}"
    try:
        img_data = requests.get(img_url, headers=headers, timeout=10).content
        filename = f"IMG{i:02d}.jpg"
        filepath = os.path.join(folder_path, filename)

        with open(filepath, "wb") as f:
            f.write(img_data)

        print(f"Downloaded: {filename}")

    except Exception as e:
        print(f"Failed: {img_url} - {e}")

print(f"\nDone! Downloaded {max_images} images to '{folder_path}'.")