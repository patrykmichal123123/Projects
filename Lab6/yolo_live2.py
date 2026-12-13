from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

# Wybierz obiekt z bazy COCO: "bottle", "chair", "backpack", "cup", "book"
TARGET_OBJECT = "bottle"

model = YOLO("yolo11n.pt")
camera = Picamera2()
config = camera.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
camera.configure(config)
camera.start()
time.sleep(2)

try:
    while True:
        frame = camera.capture_array()
        results = model(frame, conf=0.5, verbose=False)
        result = results[0]

        found = False
        for box in result.boxes:
            class_id = int(box.cls[0])
            name = model.names[class_id]
            if name == TARGET_OBJECT:
                found = True
                break

        if found:
            print("OBJECT DETECTED")

        cv2.imshow(f"Zadanie 6.4 - Szukam: {TARGET_OBJECT}", result.plot())
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    camera.stop()
    cv2.destroyAllWindows()
