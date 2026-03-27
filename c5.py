#C5

import matplotlib.pyplot as plt
from scipy.io import wavfile

sample_rate, data = wavfile.read("normalized.wav")

if len(data.shape) == 2:
    data = data[:, 0]

plt.figure(figsize=(10,6))
plt.specgram(data, Fs=sample_rate)

plt.title("Spectrogram")
plt.xlabel("Time")
plt.ylabel("Frequency")
plt.colorbar(label="Intensity")

plt.savefig("spectrogram.png")
plt.show()


