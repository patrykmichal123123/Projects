from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

CONF_THRESHOLD = 0.7
     
model = YOLO("yolo11n.pt")
     
camera = Picamera2()
     
config = camera.create_preview_configuration(
    main={
        "size": (640, 480),
        "format": "RGB888"
    }
)
     
camera.configure(config)
camera.start()
time.sleep(2)
    
while True:
     persons = 0
     frame = camera.capture_array()
  
     results = model(
         frame,
         conf=0.5,
          verbose=False
    )
    
     for box in results[0].boxes:
         name = model.names[int(box.cls[0])]
         confidence = float(box.conf[0])
         if name == "person" and confidence >= CONF_THRESHOLD:
            persons += 1
            print("WYKRYTO CZLOWIEKA! Liczba osob:", persons)
            

     annotated_frame = results[0].plot()
     
     cv2.imshow(
        "YOLO - Raspberry Pi",
        annotated_frame
    )
     
     if cv2.waitKey(1) & 0xFF == ord("q"):
        break
   
camera.stop()
cv2.destroyAllWindows()
