import cv2
import os

# ========================
# CONFIG
# ========================
output_folder = "aruco_markers"
marker_size = 300  # pixels
aruco_dict_type = cv2.aruco.DICT_4X4_50  # must match your detection code

# Rooms and their marker IDs
ROOM_MARKERS = {
    "kitchen": 10,
    "bedroom": 20,
    "bathroom": 30
}

# Create folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Load dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(aruco_dict_type)

# Generate and save markers
for room, marker_id in ROOM_MARKERS.items():
    marker_img = cv2.aruco.generateImageMarker(aruco_dict, marker_id, marker_size)
    filename = os.path.join(output_folder, f"{room}_{marker_id}.png")
    cv2.imwrite(filename, marker_img)
    print(f"✅ Marker saved: {filename}")

print("🎉 All markers generated!")
