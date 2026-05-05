import os
import shutil
import random

# ===== PATH =====
base_path = r"C:\Users\hp\OneDrive\Desktop\sortx\sortex_project\sortex_dataset"

train_path = os.path.join(base_path, "train")
val_path = os.path.join(base_path, "val")

classes = ["red", "blue", "yellow", "black"]

split_ratio = 0.2   # 20% for validation

for cls in classes:
    train_cls_path = os.path.join(train_path, cls)
    val_cls_path = os.path.join(val_path, cls)

    os.makedirs(val_cls_path, exist_ok=True)

    images = os.listdir(train_cls_path)

    random.shuffle(images)

    split_count = int(len(images) * split_ratio)

    val_images = images[:split_count]

    print(f"\nClass: {cls}")
    print(f"Moving {len(val_images)} images to val")

    for img in val_images:
        src = os.path.join(train_cls_path, img)
        dst = os.path.join(val_cls_path, img)

        shutil.move(src, dst)

print("\n✅ Dataset split completed!")