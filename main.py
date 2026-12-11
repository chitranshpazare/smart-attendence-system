import cv2
import os
import csv
from datetime import datetime
from deepface import DeepFace

DB_PATH = "registered_faces"
ATTENDANCE_FILE = "attendance.csv"

# Agar registered_faces folder nahi hai toh automatically bana dega
if not os.path.exists(DB_PATH):
    os.makedirs(DB_PATH)

# Agar attendance.csv nahi hai toh header ke saath bana dega
if not os.path.exists(ATTENDANCE_FILE):
    with open(ATTENDANCE_FILE, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Student Name", "Date", "Time", "Status"])

def mark_attendance(name):
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    with open(ATTENDANCE_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, date_str, time_str, "Present"])
    print(f"[SUCCESS] Attendance marked for {name} at {time_str}")

cap = cv2.VideoCapture(0)
print("Camera started. Press 's' to scan face for attendance, 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Smart Attendance System (Press 's' to Scan)", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        temp_img = "live_frame.jpg"
        cv2.imwrite(temp_img, frame)
        print("Scanning face and checking liveness...")

        try:
            # Database folder mein face match dhundhta hai + anti-spoofing check karta hai
            results = DeepFace.find(
                img_path=temp_img,
                db_path=DB_PATH,
                model_name="Facenet512",
                anti_spoofing=True,
                enforce_detection=True
            )

            if len(results) > 0 and not results[0].empty:
                matched_path = results[0].iloc[0]["identity"]
                student_name = os.path.splitext(os.path.basename(matched_path))[0]
                mark_attendance(student_name)
            else:
                print("[FAILED] Face not recognized in database.")

        except ValueError as e:
            print(f"[ALERT] Spoof detected or no clear face found: {e}")

        if os.path.exists(temp_img):
            os.remove(temp_img)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()