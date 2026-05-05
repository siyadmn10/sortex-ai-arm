import cv2
from ultralytics import YOLO

# ===== LOAD YOUR TRAINED MODEL =====
model = YOLO(r"C:\Users\hp\OneDrive\Desktop\sortx\runs\classify\sortex_v22\weights\best.pt")

# ===== CAMERA =====
cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("Camera not working")
    exit()

print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    # ===== PREDICT =====
    results = model(frame)

    probs = results[0].probs

    cls_id = probs.top1
    conf = probs.top1conf.item()

    label = results[0].names[cls_id]

    # ===== DISPLAY TEXT =====
    text = f"{label} ({conf:.2f})"

    cv2.putText(frame, text, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 0), 2)

    cv2.imshow("Live Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()