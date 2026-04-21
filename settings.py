import json
import os

class Settings:
    def __init__(self):
        self.config_file = 'settings.json'
        self.default_settings = {
            'camera_index': 0,
            'gesture_sensitivity': 0.7,
            'screen_width': 1920,
            'screen_height': 1080,
            'gestures': {
                'move': 'open_palm',
                'left_click': 'fist',
                'right_click': 'point',
                'scroll_up': 'thumb_up',
                'scroll_down': 'thumb_down',
                'drag': 'pinch'
            }
        }
        self.settings = self.load_settings()

    def load_settings(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        else:
            return self.default_settings.copy()

    def save_settings(self):
        with open(self.config_file, 'w') as f:
            json.dump(self.settings, f, indent=4)

    def get(self, key):
        return self.settings.get(key, self.default_settings.get(key))

    def set(self, key, value):
        self.settings[key] = value
        self.save_settings()