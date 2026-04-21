import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time

class GestureRecognition:
    def __init__(self):
        self.mp = mp
        self.python = python
        self.vision = vision
        self.base_options = python.BaseOptions(model_asset_path='c:/Users/mahek/Desktop/CS/ml_project/hand_landmarker.task')
        self.options = vision.HandLandmarkerOptions(
            base_options=self.base_options,
            running_mode=vision.RunningMode.LIVE_STREAM,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5,
            result_callback=self.result_callback
        )
        self.landmarker = vision.HandLandmarker.create_from_options(self.options)
        self.latest_result = None

    def result_callback(self, result, output_image, timestamp_ms):
        self.latest_result = result

    def process_frame(self, frame):
        mp_image = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=frame)
        self.landmarker.detect_async(mp_image, int(time.time() * 1000))

    def get_hand_landmarks(self):
        if self.latest_result and self.latest_result.hand_landmarks:
            return self.latest_result.hand_landmarks[0]
        return None

    def recognize_gesture(self, hand_landmarks):
        if not hand_landmarks:
            return None

        landmarks = hand_landmarks

        # Define finger tips and bases
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        ring_tip = landmarks[16]
        pinky_tip = landmarks[20]

        thumb_base = landmarks[2]
        index_base = landmarks[5]
        middle_base = landmarks[9]
        ring_base = landmarks[13]
        pinky_base = landmarks[17]

        # Simple gesture detection
        # Open palm: all fingers extended
        if (index_tip.y < index_base.y and
            middle_tip.y < middle_base.y and
            ring_tip.y < ring_base.y and
            pinky_tip.y < pinky_base.y):
            return 'open_palm'

        # Fist: all fingers curled
        if (index_tip.y > index_base.y and
            middle_tip.y > middle_base.y and
            ring_tip.y > ring_base.y and
            pinky_tip.y > pinky_base.y):
            return 'fist'

        # Point: only index finger extended
        if (index_tip.y < index_base.y and
            middle_tip.y > middle_base.y and
            ring_tip.y > ring_base.y and
            pinky_tip.y > pinky_base.y):
            return 'point'

        # Thumb up: thumb extended up
        if thumb_tip.y < thumb_base.y:
            return 'thumb_up'

        # Thumb down: thumb extended down
        if thumb_tip.y > thumb_base.y:
            return 'thumb_down'

        # Pinch: thumb and index close
        distance = ((thumb_tip.x - index_tip.x)**2 + (thumb_tip.y - index_tip.y)**2)**0.5
        if distance < 0.05:  # Adjust threshold
            return 'pinch'

        return None

    def draw_landmarks(self, frame, hand_landmarks):
        if hand_landmarks:
            # Draw landmarks manually or use drawing utils if available
            for landmark in hand_landmarks:
                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)