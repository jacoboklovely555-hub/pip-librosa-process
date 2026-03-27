#C1

import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt

sample_rate, data = wavfile.read("zuluonedrop__wafb.wav")

if len(data.shape) == 1:
    channels = 1
else:
    channels = data.shape[1]
    
# คำนวณความยาวเสียง
duration = len(data) / sample_rate

print("Sample Rate:", sample_rate, "Hz")
print("Channels:", channels)
print("Duration:", duration, "seconds")

plt.figure(figsize=(10,4))

if len(data.shape) == 2:
    data = data[:, 0]

time = np.linspace(0, duration, len(data))

plt.plot(time, data)
plt.title("Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.show()


