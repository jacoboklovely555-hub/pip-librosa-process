#C2

import numpy as np
from scipy.io import wavfile

sample_rate, data = wavfile.read("C:/Users/user/Downloads/showster__loop35.wav")
data = data.astype(np.float32)

def rms(x):
    return np.sqrt(np.mean(x**2))

peak = np.max(np.abs(data))
normalized = data / peak

print("RMS ก่อน:", rms(data))
print("RMS หลัง:", rms(normalized))

wavfile.write("showster__loop35.wav", sample_rate, normalized.astype(np.float32))


