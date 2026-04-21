import pyautogui
import time

class MouseControl:
    def __init__(self, screen_width=1920, screen_height=1080):
        self.screen_width = screen_width
        self.screen_height = screen_height
        pyautogui.FAILSAFE = False
        self.last_action_time = 0
        self.action_cooldown = 0.5  # seconds
        self.dragging = False

    def move_cursor(self, hand_x, hand_y):
        # Map hand position to screen coordinates
        x = int(hand_x * self.screen_width)
        y = int(hand_y * self.screen_height)
        pyautogui.moveTo(x, y)

    def perform_action(self, gesture):
        current_time = time.time()
        if current_time - self.last_action_time < self.action_cooldown:
            return

        if gesture == 'fist':
            pyautogui.click()
            self.last_action_time = current_time
        elif gesture == 'point':
            pyautogui.rightClick()
            self.last_action_time = current_time
        elif gesture == 'thumb_up':
            pyautogui.scroll(10)
            self.last_action_time = current_time
        elif gesture == 'thumb_down':
            pyautogui.scroll(-10)
            self.last_action_time = current_time
        elif gesture == 'pinch':
            if not self.dragging:
                pyautogui.mouseDown()
                self.dragging = True
            else:
                pyautogui.mouseUp()
                self.dragging = False
            self.last_action_time = current_time