import cv2
import numpy as np

class Drawer:
    def __init__(self):
        self.canvas = None
        self.prev_x = None
        self.prev_y = None

    def init_canvas(self, shape):
        self.canvas = np.zeros(shape, dtype=np.uint8)

    def draw(self, x, y, color, thickness):

        if self.prev_x is None or self.prev_y is None:
            self.prev_x, self.prev_y = x, y

        cv2.line(
            self.canvas,
            (self.prev_x, self.prev_y),
            (x, y),
            color,
            thickness
        )

        self.prev_x, self.prev_y = x, y

    def reset(self):
        self.prev_x = None
        self.prev_y = None