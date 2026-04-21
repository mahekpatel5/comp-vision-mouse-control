import tkinter as tk
from tkinter import ttk
from settings import Settings

class SettingsUI:
    def __init__(self, settings):
        self.settings = settings
        self.root = tk.Tk()
        self.root.title("Gesture Mouse Control Settings")
        self.create_widgets()

    def create_widgets(self):
        # Camera index
        ttk.Label(self.root, text="Camera Index:").grid(row=0, column=0, padx=10, pady=5)
        self.camera_var = tk.IntVar(value=self.settings.get('camera_index'))
        ttk.Entry(self.root, textvariable=self.camera_var).grid(row=0, column=1, padx=10, pady=5)

        # Gesture sensitivity
        ttk.Label(self.root, text="Gesture Sensitivity:").grid(row=1, column=0, padx=10, pady=5)
        self.sensitivity_var = tk.DoubleVar(value=self.settings.get('gesture_sensitivity'))
        ttk.Scale(self.root, from_=0.1, to=1.0, variable=self.sensitivity_var, orient=tk.HORIZONTAL).grid(row=1, column=1, padx=10, pady=5)

        # Screen width
        ttk.Label(self.root, text="Screen Width:").grid(row=2, column=0, padx=10, pady=5)
        self.width_var = tk.IntVar(value=self.settings.get('screen_width'))
        ttk.Entry(self.root, textvariable=self.width_var).grid(row=2, column=1, padx=10, pady=5)

        # Screen height
        ttk.Label(self.root, text="Screen Height:").grid(row=3, column=0, padx=10, pady=5)
        self.height_var = tk.IntVar(value=self.settings.get('screen_height'))
        ttk.Entry(self.root, textvariable=self.height_var).grid(row=3, column=1, padx=10, pady=5)

        # Save button
        ttk.Button(self.root, text="Save", command=self.save_settings).grid(row=4, column=0, columnspan=2, pady=10)

    def save_settings(self):
        self.settings.set('camera_index', self.camera_var.get())
        self.settings.set('gesture_sensitivity', self.sensitivity_var.get())
        self.settings.set('screen_width', self.width_var.get())
        self.settings.set('screen_height', self.height_var.get())
        tk.messagebox.showinfo("Settings", "Settings saved successfully!")

    def run(self):
        self.root.mainloop()