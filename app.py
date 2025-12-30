import cv2
import numpy as np
import speech_recognition as sr
import threading
import time

# =========================
# CONFIG
# =========================
WAKE_WORD = "hey wheelchair"

ROOM_MARKERS = {
    "kitchen": 10,
    "bedroom": 20,
    "bathroom": 30
}

current_destination = None
listening_for_command = False

# =========================
# SPEECH RECOGNITION SETUP
# =========================
recognizer = sr.Recognizer()
mic = sr.Microphone()

def speech_listener():
    """
    Thread to constantly listen for wake word and commands.
    """
    global listening_for_command, current_destination

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)

    while True:
        try:
            with mic as source:
                print("🎤 Listening...")
                audio = recognizer.listen(source, phrase_time_limit=4)

            text = recognizer.recognize_google(audio).lower()
            print("🗣️ Heard:", text)

            # Wake word detection
            if WAKE_WORD in text:
                print("✅ Wake word detected")
                listening_for_command = True
                continue

            # Command after wake word
            if listening_for_command:
                for room in ROOM_MARKERS:
                    if room in text:
                        current_destination = room
                        print(f"🎯 Destination set to: {room}")
                        listening_for_command = False
                        break

        except sr.UnknownValueError:
            pass
        except Exception as e:
            print("Speech Error:", e)

# =========================
# START SPEECH THREAD
# =========================
threading.Thread(target=speech_listener, daemon=True).start()

# =========================
# CAMERA + ARUCO SETUP
# =========================
cap = cv2.VideoCapture(1)
if not cap.isOpened():
    print("❌ Cannot open camera")
    exit()

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
aruco_params = cv2.aruco.DetectorParameters()
aruco_detector = cv2.aruco.ArucoDetector(aruco_dict, aruco_params)

print("🚀 Wheelchair system started")

# =========================
# MAIN LOOP
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    corners, ids, _ = aruco_detector.detectMarkers(gray)

    if ids is not None:
        cv2.aruco.drawDetectedMarkers(frame, corners, ids, borderColor=(0, 255, 0))

        for i, marker_id in enumerate(ids.flatten()):
            if current_destination:
                target_id = ROOM_MARKERS[current_destination]

                # Destination reached
                if marker_id == target_id:
                    cv2.putText(
                        frame,
                        f"Reached {current_destination.upper()}",
                        (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        3
                    )
                    print("🏁 Destination reached")
                    current_destination = None
                else:
                    # Basic navigation hint based on marker position
                    marker_corner = corners[i][0]
                    center_x = int(marker_corner[:, 0].mean())
                    frame_center = frame.shape[1] // 2

                    if center_x < frame_center - 50:
                        direction = "Turn Left"
                    elif center_x > frame_center + 50:
                        direction = "Turn Right"
                    else:
                        direction = "Move Forward"

                    cv2.putText(
                        frame,
                        f"Navigating to {current_destination}: {direction}",
                        (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 0, 255),
                        2
                    )
                    print(f"➡️ {direction}")

    cv2.imshow("Wheelchair Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("🛑 Exiting...")
        break

cap.release()
cv2.destroyAllWindows()
