import cv2
import math

from hand_detector import HandDetector
from drawing_utils import Drawer
import config as cfg

cap = cv2.VideoCapture(0)

detector = HandDetector()
drawer = Drawer()

# 🎯 STATE
color = cfg.DEFAULT_COLOR
mode = "DRAW"

SMOOTHING = 0.2
THRESHOLD = 2.5

prev_x, prev_y = None, None


# ✋ index finger up
def is_index_finger_up(handLms):
    return handLms.landmark[8].y < handLms.landmark[6].y


# ✊ fist detection
def is_fist(handLms):
    fingers = [8, 12, 16, 20]
    return all(
        handLms.landmark[tip].y > handLms.landmark[tip - 2].y
        for tip in fingers
    )


# 🎨 COLOR PALETTE CLICK AREA
def draw_color_palette(img):
    colors = list(cfg.COLORS.values())

    for i, c in enumerate(colors):
        x1 = i * 80
        x2 = x1 + 80

        cv2.rectangle(img, (x1, 90), (x2, 160), c, -1)
        cv2.rectangle(img, (x1, 90), (x2, 160), (255, 255, 255), 2)

    return img


def check_color_click(x, y):
    global color

    if 90 < y < 160:
        index = x // 80
        colors_list = list(cfg.COLORS.values())

        if index < len(colors_list):
            color = colors_list[index]


while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    if drawer.canvas is None:
        drawer.init_canvas(frame.shape)

    results = detector.find_hands(frame)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            x = int(handLms.landmark[8].x * w)
            y = int(handLms.landmark[8].y * h)

            cv2.circle(frame, (x, y), 8, cfg.DEFAULT_COLOR, cv2.FILLED)

            # 🧠 FIST = STOP MODE
            if is_fist(handLms):
                mode = "STOP"
                prev_x, prev_y = None, None
                continue

            # ✋ DRAW MODE
            if is_index_finger_up(handLms):

                mode = "DRAW"

                # 🎨 COLOR SELECTION (click UI)
                check_color_click(x, y)

                if prev_x is None:
                    prev_x, prev_y = x, y
                    continue

                # ✨ SMOOTHING
                sx = int(prev_x + SMOOTHING * (x - prev_x))
                sy = int(prev_y + SMOOTHING * (y - prev_y))

                # 📏 FILTER NOISE
                if math.hypot(sx - prev_x, sy - prev_y) > THRESHOLD:
                    drawer.draw(sx, sy, color, cfg.BRUSH_THICKNESS)
                    prev_x, prev_y = sx, sy

            else:
                drawer.reset()
                prev_x, prev_y = None, None

        detector.draw_hands(frame)

    # 🎨 MERGE LAYERS
    combined = cv2.addWeighted(
        frame,
        cfg.ALPHA,
        drawer.canvas,
        1 - cfg.ALPHA,
        0
    )

    # 🖥️ UI BAR
    cv2.rectangle(combined, (0, 0), (400, 80), (0, 0, 0), -1)

    cv2.putText(combined, f"MODE: {mode}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    cv2.putText(combined, "Index=Draw | Fist=Stop | Tap Colors",
                (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # 🎨 COLOR PALETTE
    combined = draw_color_palette(combined)

    cv2.imshow("AI Air Canvas - FINAL PRO VERSION", combined)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()