from io import BytesIO

import cv2
import numpy as np
from PIL import Image, ImageOps

MAX_DIMENSION = 960


def analyze_image(raw):
    with Image.open(BytesIO(raw)) as image:
        image = ImageOps.exif_transpose(image).convert("RGB")
        width, height = image.size
        if min(width, height) < 128:
            raise ValueError("Please upload an image that is at least 128 pixels wide and tall.")
        image.thumbnail((MAX_DIMENSION, MAX_DIMENSION), Image.Resampling.LANCZOS)
        rgb = np.asarray(image)

    h, w = rgb.shape[:2]
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    output = bgr.copy()

    # Restrict lane evidence to bright white or yellow markings in the road ROI.
    hls = cv2.cvtColor(bgr, cv2.COLOR_BGR2HLS)
    white = cv2.inRange(hls, (0, 180, 0), (179, 255, 120))
    yellow = cv2.inRange(hls, (12, 80, 70), (40, 255, 255))
    marking_mask = cv2.bitwise_or(white, yellow)
    roi = np.zeros((h, w), np.uint8)
    cv2.fillPoly(roi, [np.array([(int(.04*w), h-1), (int(.38*w), int(.48*h)),
                                  (int(.62*w), int(.48*h)), (int(.96*w), h-1)], np.int32)], 255)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)
    edges = cv2.bitwise_and(edges, cv2.dilate(marking_mask, np.ones((5, 5), np.uint8)))
    edges = cv2.bitwise_and(edges, roi)
    segments = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=max(20, w//35),
                               minLineLength=max(20, w//20), maxLineGap=max(12, w//35))
    left, right = [], []
    if segments is not None:
        for x1, y1, x2, y2 in segments[:, 0]:
            dx, dy = int(x2)-int(x1), int(y2)-int(y1)
            if abs(dy) < 10 or abs(dx) < 2:
                continue
            slope = dy / dx
            if not .45 <= abs(slope) <= 5:
                continue
            a = dx / dy
            b = x1 - a*y1
            bottom_x = a*(h-1) + b
            length = float(np.hypot(dx, dy))
            if slope < 0 and 0 <= bottom_x < .55*w:
                left.append((a, b, length))
            elif slope > 0 and .45*w < bottom_x < w:
                right.append((a, b, length))

    def fit(items):
        if not items or sum(item[2] for item in items) < .10*w:
            return None
        weights = np.array([item[2] for item in items])
        return (float(np.average([item[0] for item in items], weights=weights)),
                float(np.average([item[1] for item in items], weights=weights)))

    lf, rf = fit(left), fit(right)
    lane_found = False
    if lf and rf:
        yb, yt = int(.96*h), int(.58*h)
        lb, lt = lf[0]*yb+lf[1], lf[0]*yt+lf[1]
        rb, rt = rf[0]*yb+rf[1], rf[0]*yt+rf[1]
        if (0 <= lb < rb < w and 0 <= lt < rt < w and
                .25*w < rb-lb < .95*w and .04*w < rt-lt < .65*w and
                rt-lt < rb-lb):
            cv2.line(output, (round(lb), yb), (round(lt), yt), (45, 220, 70), max(3, w//250), cv2.LINE_AA)
            cv2.line(output, (round(rb), yb), (round(rt), yt), (45, 220, 70), max(3, w//250), cv2.LINE_AA)
            lane_found = True

    # Dark patches are candidates, not confirmed potholes; no trained model was supplied.
    road = gray[int(.48*h):, :]
    smooth = cv2.GaussianBlur(road, (5, 5), 0)
    kernel_size = max(19, min(45, (min(h, w)//22) | 1))
    background = cv2.morphologyEx(smooth, cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size)))
    response = cv2.subtract(background, smooth)
    _, mask = cv2.threshold(response, 26, 255, cv2.THRESH_BINARY)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    candidates = []
    y_offset = int(.48*h)
    for contour in contours:
        area = cv2.contourArea(contour)
        if not max(180, w*h*.0008) <= area <= w*h*.045:
            continue
        x, y, bw, bh = cv2.boundingRect(contour)
        if bw < .02*w or bh < .01*h or max(bw, bh)/max(1, min(bw, bh)) > 5:
            continue
        # Reject regions at the extreme sides where sky and roadside objects are common.
        center_x = x + bw/2
        center_y = y + y_offset + bh/2
        road_half_width = w*(.14 + .36*(center_y/h-.48)/.52)
        if abs(center_x-w/2) > road_half_width:
            continue
        candidates.append((x, y+y_offset, bw, bh))
    candidates = sorted(candidates, key=lambda box: box[2]*box[3], reverse=True)[:20]
    for x, y, bw, bh in candidates:
        cv2.rectangle(output, (x, y), (min(w-1, x+bw), min(h-1, y+bh)), (0, 60, 255), max(2, w//350))

    return rgb, cv2.cvtColor(output, cv2.COLOR_BGR2RGB), len(candidates), lane_found
