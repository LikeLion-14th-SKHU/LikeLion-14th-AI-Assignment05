# 히스토그램을 화면에 그리기
# -*- coding: utf-8 -*-
import numpy as np, cv2, time

def draw_histo(hist, shape=(200, 256)):
    hist_img = np.full(shape, 255, np.uint8)
    cv2.normalize(hist, hist, 0, shape[0], cv2.NORM_MINMAX)
    gap = hist_img.shape[1] / hist.shape[0]

    for i, h in enumerate(hist):
        x = int(round(i * gap))
        w = int(round(gap))
        roi = (x, 0, w, int(h))
        cv2.rectangle(hist_img, roi, 0, cv2.FILLED)

    return cv2.flip(hist_img, 0)

def make_palate(rows):
    hue = [round(i * 180 / rows) for i in range(rows)]
    hsv = [[(h, 255, 255)] for h in hue]
    hsv = np.array(hsv, np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

# 색상으로 히스토그램 그리기
def draw_histo_hue(hist, shape=(200, 256, 3)):
    hsv_palate = make_palate(hist.shape[0])
    hist_img = np.full(shape, 255, np.uint8)
    cv2.normalize(hist, hist, 0, shape[0], cv2.NORM_MINMAX)
    gap = hist_img.shape[1] / hist.shape[0]

    for i, h in enumerate(hist):
        x, w = int(round(i * gap)), int(round(gap))
        if h > 0:
            color = tuple(map(int, hsv_palate[i][0]))
            cv2.rectangle(hist_img, (x, 0, w, int(h)), color, cv2.FILLED)

    return cv2.flip(hist_img, 0)