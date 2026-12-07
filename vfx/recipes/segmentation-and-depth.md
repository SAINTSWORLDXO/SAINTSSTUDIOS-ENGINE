# Segmentation and depth pass

Use SAM 2.1 Tiny to generate a matte from a point placed inside the subject. Coordinates refer to the source image in pixels, with the origin at the top left. Save the matte as a grayscale PNG and use it as alpha in your compositor.

Depth Anything V2 Small exports relative depth as a normalized 16-bit PNG. It is suitable for graded blur and depth-based effects. Its values are relative within a frame. Keep depth in a linear or non-color channel and avoid applying display gamma.

Run scripts/verify_models.py for examples and scripts/render-smoke for a side-by-side review export.
