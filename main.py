import cv2
import sys
import threading
from camera import Camera
from gesture_recognition import GestureRecognition
from mouse_control import MouseControl
from settings import Settings
from ui import SettingsUI

def main():
    settings = Settings()

    # Check if settings mode
    if len(sys.argv) > 1 and sys.argv[1] == '--settings':
        ui = SettingsUI(settings)
        ui.run()
        return

    # Initialize components
    camera = Camera(settings.get('camera_index'))
    gesture_recog = GestureRecognition()
    mouse_ctrl = MouseControl(settings.get('screen_width'), settings.get('screen_height'))

    try:
        camera.start()
        print("Starting gesture mouse control. Press 'q' to quit.")

        while True:
            frame = camera.read_frame()
            if frame is None:
                continue

            gesture_recog.process_frame(frame)
            hand_landmarks = gesture_recog.get_hand_landmarks()

            if hand_landmarks:
                # Get hand center for cursor movement
                wrist = hand_landmarks[0]
                hand_x = wrist.x
                hand_y = wrist.y

                # Move cursor
                mouse_ctrl.move_cursor(hand_x, hand_y)

                # Recognize gesture
                gesture = gesture_recog.recognize_gesture(hand_landmarks)
                if gesture:
                    mouse_ctrl.perform_action(gesture)
                    print(f"Gesture detected: {gesture}")

                # Draw landmarks for feedback
                gesture_recog.draw_landmarks(frame, hand_landmarks)

            # Display frame
            cv2.imshow('Gesture Mouse Control', frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except Exception as e:
        print(f"Error: {e}")
    finally:
        camera.stop()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()