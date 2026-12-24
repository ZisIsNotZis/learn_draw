"""Teacher only. Check which fork is visible and how far the lining extends."""
from PIL import Image, ImageDraw
import sys

teacher = Image.open(sys.argv[1]).convert("RGB")
for seed in ((460, 580), (582, 640)):
    for threshold in (30, 50, 70):
        plate = teacher.copy()
        marker = (255, 0, 255)
        assert marker not in plate.get_flattened_data()
        ImageDraw.floodfill(plate, seed, marker, thresh=threshold)
        mask = Image.new("1", plate.size)
        mask.putdata([pixel == marker for pixel in plate.get_flattened_data()])
        print(seed, threshold, mask.getbbox(), sum(mask.get_flattened_data()))
