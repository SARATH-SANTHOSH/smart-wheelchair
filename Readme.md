Camera (OpenCV)  ──► ArUco Detection ──► Navigation Logic
Microphone       ──► Wake Word        ──► Command Parsing



Kitchen  → ArUco ID 10
Bedroom  → ArUco ID 20
Bathroom → ArUco ID 30


1️⃣ Camera Always On

The program opens a camera window (cv2.imshow("Wheelchair Camera", frame)) that stays on.

It continuously captures frames from the camera you specified (cap = cv2.VideoCapture(0)).

2️⃣ ArUco Marker Detection

Each frame is converted to grayscale (gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)).

ArUco markers in the frame are detected using aruco_detector.detectMarkers(gray).

Detected markers are drawn with green borders on the video feed.

If a marker matches your current destination, it prints “Reached [destination]” on the video and console.

3️⃣ Always Listening for Wake Word

A separate thread runs a speech recognizer continuously:

Listens for the wake word: "hey wheelchair".

When it hears the wake word, it goes into command mode.

Then it listens for a destination like "kitchen", "bedroom", or "bathroom".

Once the destination is recognized, it sets current_destination accordingly.

4️⃣ Navigation Hints (Left / Right / Forward)

When the destination is set and ArUco markers are detected:

The code checks the horizontal position of the target marker in the camera frame.

Compares marker center to frame center:

Left → print "Turn Left"

Right → print "Turn Right"

Center → print "Move Forward"

This does not move the wheelchair yet; it just prints directions to the console and overlays them on the video feed.

5️⃣ Loop / Exit

The camera window updates continuously.

Press q to exit the program safely.