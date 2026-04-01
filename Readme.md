# 🚗 Car Colour Detection & Traffic Analyzer (AI Project)

An AI-powered computer vision application that detects and analyzes real-time traffic using **YOLOv8 + OpenCV + Tkinter GUI**.

This project identifies and counts:

* 🚘 Cars (including **Red Cars**)
* 🚌 Buses
* 🚛 Trucks
* 🚶 People

It provides a **visual interface** to upload images/videos or use a webcam for real-time traffic analysis.

---

## 📸 Demo

### 🔹 Application Interface

![App UI](assets/ui.png)

### 🔹 Detection Output

![Detection Output](assets/output.png)

---

## 🚀 Features

* ✅ Real-time object detection using **YOLOv8**
* 🎨 Color detection (Red Car identification using OpenCV)
* 📊 Live traffic statistics:

  * Total Cars
  * Red Cars
  * Buses
  * Trucks
  * People Count
* 🖥️ Interactive GUI (Tkinter)
* 📂 Supports:

  * Image upload
  * Video upload
  * Webcam live feed
* 💾 Save processed output

---

## 🧠 Tech Stack

* **Python 3.x**
* **YOLOv8 (Ultralytics)**
* **OpenCV**
* **NumPy**
* **Tkinter (GUI)**
* **Pillow (Image Processing)**

---

## 📁 Project Structure

```
📦 Traffic-Analyzer
 ┣ 📜 app.py              # GUI Application
 ┣ 📜 detector.py         # YOLO + Detection Logic
 ┣ 📂 assets             # Screenshots for README
 ┣ 📂 output             # Saved results
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/traffic-analyzer.git
cd traffic-analyzer
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install ultralytics opencv-python pillow numpy
```

---

## ▶️ Usage

### Run the application

```bash
python app.py
```

### Options inside the app:

* Upload Image 📷
* Upload Video 🎥
* Start Webcam 📹
* Stop ⛔
* Save Output 💾

---

## 📊 Output Example

```
Cars: 10 | Red Cars: 3 | Buses: 2 | Trucks: 1 | People: 4
```

---

## 🧪 Dataset Used

This project was tested using **high-resolution traffic videos (4K/HD)** from:

* Pexels (Free 4K Videos)
* Pixabay
* YouTube (Real-world traffic footage)

> Note: Red car detection is performed using color segmentation, not dataset labels.

---

## ⚡ Performance Optimization

* Frames resized for faster processing
* Confidence threshold filtering applied
* Efficient HSV-based color detection

---

## 🔥 Future Enhancements

* 🚦 Vehicle Tracking (No duplicate counting)
* 📈 Traffic Density Analytics Dashboard
* 🧾 Export data to CSV/Excel
* 🌐 Web App Deployment (Streamlit)
* 🎯 Custom-trained YOLO model

---

## 💼 Use Cases

* Smart Traffic Monitoring Systems
* Urban Planning & Analytics
* Surveillance Systems
* AI-based Transportation Solutions

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork the repo and submit a PR.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**SUNIL**
AI / ML Enthusiast | Computer Vision Developer

---

## ⭐ If you like this project

Give it a ⭐ on GitHub — it helps a lot!
