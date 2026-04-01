import os
import cv2
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

from detector import TrafficAnalyzer


class CarColorDetectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Colour Detection and Traffic Analyzer")
        self.root.geometry("1400x800")
        self.root.configure(bg="#f0f0f0")

        os.makedirs("output", exist_ok=True)

        self.analyzer = TrafficAnalyzer()

        self.cap = None
        self.running = False
        self.current_frame = None
        self.processed_frame = None

        self.setup_ui()

    # ---------------- UI ---------------- #
    def setup_ui(self):
        title = tk.Label(
            self.root,
            text="Car Colour Detection + Vehicle Counting + People Counting",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0"
        )
        title.pack(pady=10)

        # -------- Buttons -------- #
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Upload Image", bg="#4CAF50", fg="white",
                  width=15, command=self.load_image).grid(row=0, column=0, padx=8)

        tk.Button(btn_frame, text="Upload Video", bg="#2196F3", fg="white",
                  width=15, command=self.load_video).grid(row=0, column=1, padx=8)

        tk.Button(btn_frame, text="Start Webcam", bg="#FF9800", fg="white",
                  width=15, command=self.start_webcam).grid(row=0, column=2, padx=8)

        tk.Button(btn_frame, text="Stop", bg="#F44336", fg="white",
                  width=15, command=self.stop_video).grid(row=0, column=3, padx=8)

        tk.Button(btn_frame, text="Save Output", bg="#9C27B0", fg="white",
                  width=15, command=self.save_output).grid(row=0, column=4, padx=8)

        # -------- Preview Panels -------- #
        preview_frame = tk.Frame(self.root, bg="#f0f0f0")
        preview_frame.pack(pady=10, fill="both", expand=True)

        # LEFT PANEL (Input)
        left_frame = tk.Frame(preview_frame, bg="white", bd=2, relief="solid")
        left_frame.pack(side="left", padx=10, pady=10, fill="both", expand=True)

        tk.Label(left_frame, text="Input Preview",
                 font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        self.input_label = tk.Label(left_frame, bg="white")
        self.input_label.pack(fill="both", expand=True, padx=10, pady=10)

        # RIGHT PANEL (Output)
        right_frame = tk.Frame(preview_frame, bg="white", bd=2, relief="solid")
        right_frame.pack(side="right", padx=10, pady=10, fill="both", expand=True)

        tk.Label(right_frame, text="Processed Output",
                 font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        self.output_label = tk.Label(right_frame, bg="white")
        self.output_label.pack(fill="both", expand=True, padx=10, pady=10)

        # -------- STATS -------- #
        stats_frame = tk.Frame(self.root, bg="#f0f0f0")
        stats_frame.pack(pady=10)

        self.cars_var = tk.StringVar(value="Cars: 0")
        self.red_cars_var = tk.StringVar(value="Red Cars: 0")
        self.bus_var = tk.StringVar(value="Buses: 0")
        self.truck_var = tk.StringVar(value="Trucks: 0")
        self.people_var = tk.StringVar(value="People: 0")

        style = {"font": ("Arial", 14, "bold"), "bg": "#f0f0f0"}

        tk.Label(stats_frame, textvariable=self.cars_var, **style).grid(row=0, column=0, padx=20)
        tk.Label(stats_frame, textvariable=self.red_cars_var, **style).grid(row=0, column=1, padx=20)
        tk.Label(stats_frame, textvariable=self.bus_var, **style).grid(row=0, column=2, padx=20)
        tk.Label(stats_frame, textvariable=self.truck_var, **style).grid(row=0, column=3, padx=20)
        tk.Label(stats_frame, textvariable=self.people_var, **style).grid(row=0, column=4, padx=20)

    # ---------------- UPDATE ---------------- #
    def update_stats(self, stats):
        self.cars_var.set(f"Cars: {stats['cars']}")
        self.red_cars_var.set(f"Red Cars: {stats['red_cars']}")
        self.bus_var.set(f"Buses: {stats['buses']}")
        self.truck_var.set(f"Trucks: {stats['trucks']}")
        self.people_var.set(f"People: {stats['people']}")

    def display_image(self, frame, label):
        if frame is None:
            return

        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        img.thumbnail((600, 500))

        imgtk = ImageTk.PhotoImage(img)
        label.configure(image=imgtk)
        label.image = imgtk

    # ---------------- IMAGE ---------------- #
    def load_image(self):
        self.stop_video()

        path = filedialog.askopenfilename()
        if not path:
            return

        frame = cv2.imread(path)
        processed, stats = self.analyzer.process_frame(frame)

        self.display_image(frame, self.input_label)
        self.display_image(processed, self.output_label)
        self.update_stats(stats)

    # ---------------- VIDEO ---------------- #
    def load_video(self):
        self.stop_video()

        path = filedialog.askopenfilename()
        if not path:
            return

        self.cap = cv2.VideoCapture(path)
        self.running = True
        threading.Thread(target=self.video_loop, daemon=True).start()

    def start_webcam(self):
        self.stop_video()
        self.cap = cv2.VideoCapture(0)
        self.running = True
        threading.Thread(target=self.video_loop, daemon=True).start()

    def video_loop(self):
        while self.running and self.cap is not None:
            ret, frame = self.cap.read()
            if not ret:
                break

            processed, stats = self.analyzer.process_frame(frame)

            self.root.after(0, self.display_image, frame, self.input_label)
            self.root.after(0, self.display_image, processed, self.output_label)
            self.root.after(0, self.update_stats, stats)

        self.stop_video()

    def stop_video(self):
        self.running = False
        if self.cap:
            self.cap.release()
            self.cap = None

    # ---------------- SAVE ---------------- #
    def save_output(self):
        if self.processed_frame is None:
            messagebox.showwarning("Warning", "No output to save")
            return

        path = filedialog.asksaveasfilename(defaultextension=".jpg")
        if path:
            cv2.imwrite(path, self.processed_frame)

    def on_close(self):
        self.stop_video()
        self.root.destroy()


# ---------------- RUN ---------------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = CarColorDetectionApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()