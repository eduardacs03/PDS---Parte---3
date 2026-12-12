import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000
fc = 20
ordem = 4

b_iir, a_iir = signal.butter(ordem, fc, fs=fs, btype="low")

impulso = np.zeros(100)
impulso[0] = 1
h_iir = signal.lfilter(b_iir, a_iir, impulso)

plt.figure(figsize=(10, 4.5))
plt.stem(h_iir)
plt.title("Resposta ao Impulso do Filtro IIR")
plt.xlabel("Amostras")
plt.ylabel("Amplitude")
plt.grid(True)
plt.savefig("figura7_impulso_iir.png", dpi=300, bbox_inches="tight")
plt.show()
