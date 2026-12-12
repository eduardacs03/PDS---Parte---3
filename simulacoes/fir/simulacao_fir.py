import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000
fc = 20
ordem = 50

b_fir = signal.firwin(ordem + 1, fc, fs=fs, window="hamming")
a_fir = [1]

impulso = np.zeros(100)
impulso[0] = 1
h_fir = signal.lfilter(b_fir, a_fir, impulso)

plt.figure(figsize=(10, 4.5))
plt.stem(h_fir)
plt.title("Resposta ao Impulso do Filtro FIR")
plt.xlabel("Amostras")
plt.ylabel("Amplitude")
plt.grid(True)
plt.savefig("figura6_impulso_fir.png", dpi=300, bbox_inches="tight")
plt.show()
