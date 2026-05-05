from Arm_Lib import Arm_Device
from ultralytics import YOLO
import cv2
import time
from collections import Counter

# ================= ARM =================
Arm = Arm_Device()

GRIP_OPEN = 90
GRIP_CLOSE = 140   # 🔥 adjusted (avoid over-tight)

HOME = [90, 90, 90, 90, 90, GRIP_OPEN]

DETECTION_POS = [90, 50, 45, 15, 90, GRIP_OPEN]

PICK_ARM = [90, 50, 40, 30, 90, GRIP_OPEN]
LIFT = [90, 70, 60, 30, 90, GRIP_CLOSE]

RED_BASE = 150
BLACK_BASE = 40
YELLOW_BASE = 120
BLUE_BASE = 70


# ================= MOVEMENT =================
def move_arm(pos, delay=2):
    Arm.Arm_serial_servo_write6_array(pos, 1200)   # 🔥 slower & smoother
    time.sleep(delay)


def pick_object():
    print("Picking...")

    move_arm(PICK_ARM, 2)

    # 🔥 Strong & reliable grip
    Arm.Arm_serial_servo_write(6, GRIP_CLOSE, 500)
    time.sleep(2)

    # reinforce grip
    Arm.Arm_serial_servo_write(6, GRIP_CLOSE, 500)
    time.sleep(1)

    move_arm(LIFT, 2)


def drop_object(base):
    print("Dropping...")

    move_arm([base, 70, 60, 30, 90, GRIP_CLOSE], 2)

    Arm.Arm_serial_servo_write(6, GRIP_OPEN, 500)
    time.sleep(2)

    move_arm(HOME, 2)


# ================= CAMERA FIX =================
def flush_camera(cap, n=8):
    for _ in range(n):
        cap.read()


def get_stable_detection(cap, model, tries=5, conf_th=0.8):
    detections = []

    flush_camera(cap, 10)

    for _ in range(tries):
        ret, frame = cap.read()
        if not ret:
            continue

        results = model(frame)
        probs = results[0].probs

        cls_id = probs.top1
        conf = probs.top1conf.item()

        if conf >= conf_th:
            detections.append(results[0].names[cls_id])

        time.sleep(0.2)

    if not detections:
        return None

    return Counter(detections).most_common(1)[0][0]


# ================= LOAD MODEL =================
print("Loading model...")
model = YOLO("sortex_v2_best.pt")
print("Model loaded")


# ================= CAMERA =================
cap = cv2.VideoCapture("/dev/video0")

if not cap.isOpened():
    print("CAMERA_ERROR")
    exit()

print("SORTEX_READY")


# ================= MAIN LOOP =================
last_detected = None

while True:

    print("\n--- NEW CYCLE ---")

    move_arm(DETECTION_POS, 2)

    waste = get_stable_detection(cap, model)

    if waste is None:
        print("NO_DETECTION")
        continue

    # 🔥 Avoid repeating same detection
    if waste == last_detected:
        print("RECHECKING SAME OBJECT...")
        waste = get_stable_detection(cap, model)

        if waste == last_detected:
            print("SKIPPED SAME OBJECT")
            continue

    last_detected = waste

    print(f"DETECTED: {waste}")

    # ================= PICK =================
    pick_object()

    # ================= DROP =================
    if waste == "red":
        print("BIN: RED")
        drop_object(RED_BASE)

    elif waste == "black":
        print("BIN: BLACK")
        drop_object(BLACK_BASE)

    elif waste == "yellow":
        print("BIN: YELLOW")
        drop_object(YELLOW_BASE)

    elif waste == "blue":
        print("BIN: BLUE")
        drop_object(BLUE_BASE)

    else:
        print("UNKNOWN OBJECT")

    # 🔥 Stabilization delay
    time.sleep(2)