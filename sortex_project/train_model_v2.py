from ultralytics import YOLO

model = YOLO("yolov8n-cls.pt")

model.train(
    data=r"C:\Users\hp\OneDrive\Desktop\sortx\sortex_project\sortex_dataset",  # 🔥 FIXED PATH
    epochs=60,
    imgsz=224,
    batch=16,
    name="sortex_v2",
    patience=10
)'=;