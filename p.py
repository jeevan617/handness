import os

ROOT = "/Users/karthikm/Downloads/handW2/dataset"  # CHANGE THIS

allowed_ext = [".png", ".jpg", ".jpeg"]

for root, dirs, files in os.walk(ROOT):
    images = [f for f in files if os.path.splitext(f)[1].lower() in allowed_ext]

    if not images:
        continue

    print(f"Renaming in: {root} ({len(images)} files)")

    images.sort()  # Sort to keep order stable

    count = 1
    for img in images:
        ext = os.path.splitext(img)[1].lower()
        new_name = f"{count}{ext}"      # 1.png, 2.jpg, ...
        old_path = os.path.join(root, img)
        new_path = os.path.join(root, new_name)

        # If name exists, remove first
        if os.path.exists(new_path):
            os.remove(new_path)

        os.rename(old_path, new_path)
        count += 1

print("✔ DONE — All files renamed!")