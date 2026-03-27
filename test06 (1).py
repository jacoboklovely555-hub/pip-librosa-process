#6

import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# อ่านไฟล์เสียงจากเครื่อง
filename = "332786__be_a_hero_not_a_patriot__four-small-dogs-barking-heavy-close-up-village-poland-stereo.wav"

sample_rate, data = wavfile.read(filename)

# ถ้าเป็น stereo ให้เลือก channel เดียว
if len(data.shape) == 2:
    data = data[:, 0]

# สร้างแกนเวลา
duration = len(data) / sample_rate
time = np.linspace(0, duration, len(data))

# วาดกราฟ
plt.figure(figsize=(12, 4))
plt.plot(time, data)
plt.xlabel("Time (s)")
plt.ylabel("Sound (Amplitude)")
plt.title(" 4 Dogs Barking Sound")
plt.show()


