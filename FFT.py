import matplotlib.pyplot as plt
from scipy.fft import fft, ifft
import pandas as pd
import numpy as np

df = pd.read_csv("Leeuwarden/LeeuwardenSummaryTable.csv",sep=";")
x  =df["mean"]
x = x.interpolate(method="linear").bfill().ffill().to_numpy()

x_centered = x-np.mean(x)
print(x_centered)

sr = 365
X = fft(x_centered)
N = len(X)
n = np.arange(N)
T = N/sr
freq = n/T 
ts = 1.0/sr
t = np.arange(0,1,ts)

plt.figure(figsize = (12, 6))
plt.subplot(121)

plt.stem(freq, np.abs(X), 'b', \
         markerfmt=" ", basefmt="-b")
plt.xlabel('Freq (Hz)')
plt.ylabel('FFT Amplitude |X(freq)|')

plt.subplot(122)
plt.plot(n/365, ifft(X), 'r')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.tight_layout()

plt.savefig("FFT Leuwarden Data")