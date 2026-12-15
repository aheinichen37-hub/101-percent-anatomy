"""Undo the label build's white cover boxes where they sit on the drawing. Version 1.0.0.

The shipped card picture is a crop of an OpenStax figure with white boxes over label text.
Where a box overlaps the drawing it leaves a white notch. This finds where the picture sits in
the full figure (ORB features, similarity transform), then puts back the figure's pixels
wherever the picture is pure white but the figure has coloured drawing there (label text is
neutral grey, so it stays covered).
"""
import cv2
import numpy as np


def locate(q, fig):
    g1 = cv2.cvtColor(q, cv2.COLOR_RGB2GRAY)
    g2 = cv2.cvtColor(fig, cv2.COLOR_RGB2GRAY)
    orb = cv2.ORB_create(4000)
    k1, d1 = orb.detectAndCompute(g1, None)
    k2, d2 = orb.detectAndCompute(g2, None)
    if d1 is None or d2 is None:
        return None
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d1, d2)
    if len(m) < 12:
        return None
    src = np.float32([k2[x.trainIdx].pt for x in m])
    dst = np.float32([k1[x.queryIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=3)
    if M is None or inl.sum() < 12:
        return None
    return M


def restore(q, fig):
    M = locate(q, fig)
    if M is None:
        return q, False
    H, W = q.shape[:2]
    warped = cv2.warpAffine(fig, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255))
    hsv = cv2.cvtColor(warped, cv2.COLOR_RGB2HSV)
    white_q = q.min(-1) >= 246
    drawing = warped.min(-1) < 238
    text = (hsv[..., 1] < 45) & (hsv[..., 2] < 150)
    coloured = drawing & ~cv2.dilate(text.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    fix = white_q & coloured
    fix = cv2.morphologyEx(fix.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    out = q.copy()
    out[fix] = warped[fix]
    return out, True
