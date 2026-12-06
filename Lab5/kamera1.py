import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.3
)

with HandLandmarker.create_from_options(options) as landmarker:

    print("Wczytywanie zdjęcia...")

    image = mp.Image.create_from_file("test_ok.jpg")

    print("Rozmiar:", image.width, "x", image.height)

    result = landmarker.detect(image)

    print("Wynik detekcji:")
    print(result)

    if not result.hand_landmarks:
        print("Nie wykryto dłoni.")
    
    else:

        print("\nWykryto dłoń!")

        hand = result.hand_landmarks[0]

        # stany wyprostowania palców
        index_finger_up = hand[8].y < hand[6].y
        middle_finger_up = hand[12].y < hand[10].y
        ring_finger_up = hand[16].y < hand[14].y
        pinky_finger_up = hand[20].y < hand[18].y

        if index_finger_up:
            print ("Palec wskazujący jest wyprostowany.")
        else:
            print ("Palec wskazujący jest zgięty.")

        if middle_finger_up:
            print ("Palec środkowy jest wyprostowany.")
        else:
            print ("Palec środkowy jest zgięty.")


        # sprawdzanie OK czy NOK
        thumb_up = hand[4].y < hand[3].y < hand[2].y and hand[4].y < hand[5].y
        thumb_down = hand[4].y > hand[3].y > hand[2].y and hand[4].y > hand[5].y

        if thumb_up and not index_finger_up and not middle_finger_up and not ring_finger_up and not pinky_finger_up:
            print("Gest OK")
        elif thumb_down and not index_finger_up and not middle_finger_up and not ring_finger_up and not pinky_finger_up:
            print("Gest NOK")
        else:
            print("Nie rozpoznano gestu OK ani NOK.")

