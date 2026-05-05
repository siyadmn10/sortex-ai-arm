import cv2
import os

# ===== FULL PATH =====
base_path = r"C:\Users\hp\OneDrive\Desktop\sortx\sortex_project\sortex_dataset\train"

# ===== CAMERA =====
cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("Camera not working")
    exit()

counts = {
    "red": 0,
    "blue": 0,
    "yellow": 0,
    "black": 0
}

print("\nControls:")
print("r = red | b = blue | y = yellow | k = black | q = quit")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    cv2.imshow("Dataset Capture", frame)

    key = cv2.waitKey(1) & 0xFF   # 🔥 FIX: non-blocking

    if key == ord('q'):
        break

    elif key in [ord('r'), ord('b'), ord('y'), ord('k')]:
        
        if key == ord('r'):
            label = "red"
        elif key == ord('b'):
            label = "blue"
        elif key == ord('y'):
            label = "yellow"
        elif key == ord('k'):
            label = "black"

        # create folder
        save_folder = os.path.join(base_path, label)
        os.makedirs(save_folder, exist_ok=True)

        counts[label] += 1

        filename = f"{label}_{counts[label]}.jpg"
        filepath = os.path.join(save_folder, filename)

        cv2.imwrite(filepath, frame)

        print(f"Saved: {filepath}")

cap.release()
cv2.destroyAllWindows()