from PIL import Image
import numpy as np
import sys


def runs(mask, minlen):
    out = []
    start = None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= minlen:
                out.append((start, i))
            start = None
    if start is not None and len(mask) - start >= minlen:
        out.append((start, len(mask)))
    return out


def card_boxes(path, rows_y, minw=0.10, minh=0.08):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    a = np.asarray(im).astype(int)
    light = (a[:, :, 0] > 195) & (a[:, :, 1] > 195) & (a[:, :, 2] > 195)
    boxes = []
    for yf in rows_y:
        y = int(yf * H)
        for (x0, x1) in runs(light[y], int(minw * W)):
            xc = (x0 + x1) // 2
            col = light[:, xc]
            y0 = y
            while y0 > 0 and col[y0]:
                y0 -= 1
            y1 = y
            while y1 < H - 1 and col[y1]:
                y1 += 1
            if (y1 - y0) > minh * H:
                boxes.append([round(x0 / W * 100, 1), round(y0 / H * 100, 1),
                              round(x1 / W * 100, 1), round(y1 / H * 100, 1)])
    uniq = []
    for b in boxes:
        if not any(abs(b[0] - u[0]) < 3 and abs(b[1] - u[1]) < 3 for u in uniq):
            uniq.append(b)
    return sorted(uniq, key=lambda b: (round(b[1] / 5), b[0]))


if __name__ == '__main__':
    path = sys.argv[1]
    ys = [float(v) for v in sys.argv[2].split(',')]
    boxes = card_boxes(path, ys)
    print(path, len(boxes))
    for b in boxes:
        print('  ', b)
