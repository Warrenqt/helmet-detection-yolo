import os
import random
import shutil

# ===== PATHS =====
image_dir = "dataset/images"
label_dir = "dataset/labels"

train_img_dir = "dataset/train/images"
train_lbl_dir = "dataset/train/labels"
val_img_dir = "dataset/val/images"
val_lbl_dir = "dataset/val/labels"

# ===== CREATE FOLDERS =====
for folder in [train_img_dir, train_lbl_dir, val_img_dir, val_lbl_dir]:
    os.makedirs(folder, exist_ok=True)

# ===== GET IMAGES =====
images = [f for f in os.listdir(image_dir) if f.endswith((".jpg", ".png", ".jpeg"))]

# shuffle
random.shuffle(images)

# split ratio
split_ratio = 0.8
split_index = int(len(images) * split_ratio)

train_images = images[:split_index]
val_images = images[split_index:]

# ===== MOVE FILES FUNCTION =====
def move_files(image_list, img_dest, lbl_dest):
    for img in image_list:
        label = os.path.splitext(img)[0] + ".txt"

        img_src = os.path.join(image_dir, img)
        lbl_src = os.path.join(label_dir, label)

        # move image
        if os.path.exists(img_src):
            shutil.move(img_src, os.path.join(img_dest, img))

        # move label
        if os.path.exists(lbl_src):
            shutil.move(lbl_src, os.path.join(lbl_dest, label))
        else:
            print(f"⚠️ Missing label for: {img}")

# ===== EXECUTE =====
move_files(train_images, train_img_dir, train_lbl_dir)
move_files(val_images, val_img_dir, val_lbl_dir)

print("✅ Dataset successfully split into train and val!")