# AI Air Canvas

AI Air Canvas is a real-time computer vision application that allows users to draw in the air using hand gestures without touching the screen or using a physical pen. The project uses hand tracking technology to detect finger movements and convert them into digital drawings on a virtual canvas.

## Features

* Real-time hand tracking
* Draw using finger gestures
* Multiple drawing colors
* Eraser mode
* Smooth drawing experience
* Interactive virtual canvas
* Gesture-based controls
* Webcam-based input

## Technologies Used

* Python
* OpenCV
* MediaPipe
* Computer Vision

## Project Structure

```text
AI-Air-Canvas/
│
├── main.py
├── hand_detector.py
├── drawing_utils.py
├── config.py
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Anotherone204/AI-Air-Canvas.git
```

Navigate to the project directory:

```bash
cd AI-Air-Canvas
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## How It Works

1. The webcam captures live video input.
2. Hand landmarks are detected in real time.
3. Finger gestures are interpreted as drawing commands.
4. The virtual canvas updates according to hand movement.
5. Users can switch colors, erase drawings, and continue drawing seamlessly.

## Future Improvements

* Shape drawing mode
* Save canvas as image
* Gesture customization
* Undo and redo functionality
* Brush size adjustment
* AI-based gesture recognition

## Author

Mahwish Abid
