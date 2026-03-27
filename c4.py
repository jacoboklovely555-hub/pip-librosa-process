#C4

import numpy as np
from scipy.io import wavfile

sample_rate, data = wavfile.read("zuluonedrop__wafb.wav")

if len(data.shape) == 2:
    data = data[:, 0]

data = data.astype(np.float32)

frame_size = int(0.02 * sample_rate)  # 20 ms
threshold = 0.01

segments = []

for i in range(0, len(data), frame_size):
    frame = data[i:i+frame_size]
    
    if len(frame) == 0:
        continue
    
    energy = np.sum(frame**2)
    
    if energy > threshold:
        segments.append((i, i+frame_size))

print("ช่วงที่มีเสียง:")
for s in segments[:10]:
    print(s)



