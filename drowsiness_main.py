import os
import cv2
import dlib
import imutils
import winsound
import threading
from scipy.spatial import distance as dist
from imutils import face_utils

# -------------------------------
# Function to calculate EAR
# -------------------------------
def eye_aspect_ratio(eye):
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    C = dist.euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)

# -------------------------------
# Continuous beep function
# -------------------------------
def beep_alarm():
    while ALARM_ON:
        winsound.Beep(1000, 500)   # frequency, duration in ms

# -------------------------------
# Thresholds and counters
# -------------------------------
EYE_AR_THRESH = 0.25
EYE_AR_CONSEC_FRAMES = 20
COUNTER = 0
ALARM_ON = False

# -------------------------------
# Load detector and predictor
# -------------------------------
detector = dlib.get_frontal_face_detector()
base_path = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_path, "shape_predictor_68_face_landmarks.dat")
predictor = dlib.shape_predictor(model_path)

# -------------------------------
# Eye landmark indexes
# -------------------------------
(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

# -------------------------------
# Start webcam
# -------------------------------
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = imutils.resize(frame, width=640)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = detector(gray, 0)

    for rect in rects:
        shape = predictor(gray, rect)
        shape = face_utils.shape_to_np(shape)

        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]

        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)
        ear = (leftEAR + rightEAR) / 2.0

        leftEyeHull = cv2.convexHull(leftEye)
        rightEyeHull = cv2.convexHull(rightEye)
        cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)

        if ear < EYE_AR_THRESH:
            COUNTER += 1

            if COUNTER >= EYE_AR_CONSEC_FRAMES:
                cv2.putText(frame, "DROWSINESS ALERT!", (10, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                if not ALARM_ON:
                    ALARM_ON = True
                    t = threading.Thread(target=beep_alarm)
                    t.daemon = True
                    t.start()
        else:
            COUNTER = 0
            ALARM_ON = False

        cv2.putText(frame, f"EAR: {ear:.2f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.imshow("Drowsiness Detection - Continuous Beep", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

ALARM_ON = False
cap.release()
cv2.destroyAllWindows()