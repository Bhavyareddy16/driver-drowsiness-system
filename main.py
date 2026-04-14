import cv2
import mediapipe as mp
import numpy as np
from scipy.spatial import distance as dist
import time
from logger import DrowsinessLogger
from audio_alert import AudioAlertSystem

# --- Configuration ---
EAR_THRESHOLD = 0.22  # The threshold below which eye is considered closed
CONSECUTIVE_FRAMES = 20  # Number of consecutive frames the eye must be closed to trigger the alarm

# Initialize components
logger = DrowsinessLogger()
audio_alert = AudioAlertSystem()

def compute_ear(eye_points):
    """
    Computes the Eye Aspect Ratio (EAR) based on 6 landmark points.
    eye_points format: [(x1,y1), ..., (x6,y6)]
    """
    # Compute Euclidean distances between the two sets of vertical eye landmarks
    A = dist.euclidean(eye_points[1], eye_points[5])
    B = dist.euclidean(eye_points[2], eye_points[4])

    # Compute Euclidean distance between horizontal eye landmarks
    C = dist.euclidean(eye_points[0], eye_points[3])

    # Calculate EAR
    ear = (A + B) / (2.0 * C)
    return ear

def get_landmark_coords(face_landmarks, indices, image_width, image_height):
    """ Extracts normalized landmarks and convers them to pixel coordinates """
    return [(int(face_landmarks.landmark[i].x * image_width), 
             int(face_landmarks.landmark[i].y * image_height)) for i in indices]

def main():
    # --- MediaPipe Initialization ---
    import mediapipe.python.solutions.face_mesh as mp_face_mesh
    face_mesh = mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    # --- EAR Landmark Indices (MediaPipe Face Mesh 468 points) ---
    # Left Eye: 33, 160, 158, 133, 153, 144
    LEFT_EYE_INDICES = [33, 160, 158, 133, 153, 144]
    
    # Right Eye: 362, 385, 387, 263, 373, 380
    RIGHT_EYE_INDICES = [362, 385, 387, 263, 373, 380]

    # --- Webcam Initialization ---
    cap = cv2.VideoCapture(0)

    frame_counter = 0
    drowsy_state = False

    print("Starting Stream. Press 'q' to quit.")

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            break
        
        # Mirror image for more natural viewing, convert to RGB
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame with Face Mesh
        results = face_mesh.process(rgb_frame)

        h, w, _ = frame.shape
        ear = 0.0

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Extract left and right eye coordinates
                left_eye_points = get_landmark_coords(face_landmarks, LEFT_EYE_INDICES, w, h)
                right_eye_points = get_landmark_coords(face_landmarks, RIGHT_EYE_INDICES, w, h)

                # Compute EAR
                left_ear = compute_ear(left_eye_points)
                right_ear = compute_ear(right_eye_points)
                ear = (left_ear + right_ear) / 2.0

                # Draw eye points (Visual feedback)
                for pt in left_eye_points:
                    cv2.circle(frame, pt, 2, (0, 255, 0), -1)
                for pt in right_eye_points:
                    cv2.circle(frame, pt, 2, (0, 255, 0), -1)

                # Drowsiness detection logic
                if ear < EAR_THRESHOLD:
                    frame_counter += 1
                    
                    if frame_counter >= CONSECUTIVE_FRAMES:
                        if not drowsy_state:
                            drowsy_state = True
                            logger.log_event(ear, "Drowsy_Warning")
                            audio_alert.play_alarm()

                        # --- Visual Steering Feedback Simulation ---
                        cv2.rectangle(frame, (0, 0), (w, h), (0, 0, 255), 10) # Red flash border
                        cv2.putText(frame, "!!! DROWSINESS DETECTED !!!", (w//2 - 250, h//2), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
                        cv2.putText(frame, "APPLYING STEERING VIBRATION", (w//2 - 260, h//2 + 50), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 165, 255), 3)
                else:
                    # Reset
                    frame_counter = 0
                    if drowsy_state:
                        drowsy_state = False
                        audio_alert.stop_alarm()
                        logger.log_event(ear, "Awake_Recovery")

        # Overlay EAR to screen
        cv2.putText(frame, f"EAR: {ear:.2f}", (30, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        cv2.putText(frame, f"Frames closed: {frame_counter}", (30, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        # Show feed
        cv2.imshow('Driver Monitoring System', frame)

        # Quit gracefully
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up
    cap.release()
    cv2.destroyAllWindows()
    audio_alert.stop_alarm()

if __name__ == "__main__":
    main()
