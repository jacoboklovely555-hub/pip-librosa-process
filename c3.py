#C3

import numpy as np
from scipy.io import wavfile

sample_rate, data = wavfile.read("normalized.wav")

threshold = 0.02
mask = np.abs(data) > threshold
trimmed = data[mask]

print("ก่อน:", len(data))
print("หลัง:", len(trimmed))

wavfile.write("normalized.wav", sample_rate, trimmed.astype(np.float32))
