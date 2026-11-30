import numpy as np
from sklearn.datasets import load_digits

digits = load_digits()
image = digits.images[7] / 16              # a handwritten 7
kernel = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]])            # dark on the right

def convolve(image, kernel):
    k = len(kernel)
    n = len(image) - k + 1                 # 6 places a side
    out = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            patch = image[i:i + k, j:j + k]
            out[i, j] = (patch * kernel).sum()
    return out

def max_pool(fmap):
    n = len(fmap) // 2
    out = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            out[i, j] = fmap[2*i:2*i + 2, 2*j:2*j + 2].max()
    return out

fmap = np.maximum(convolve(image, kernel), 0)   # ReLU
print("feature map, 6 x 6:")
print(fmap.round(1))
print("after max pooling, 3 x 3:")
print(max_pool(fmap).round(1))
