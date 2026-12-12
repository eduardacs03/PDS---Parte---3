import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000
fc = 20
b_fir = signal.firwin(51, fc, fs=fs, window="hamming")
a_fir = [1]
b_iir, a_iir = signal.butter(4, fc, fs=fs, btype="low")

gd_fir = signal.group_delay((b_fir, a_fir), fs=fs)
gd_iir = signal.group_delay((b_iir, a_iir), fs=fs)

plt.figure(figsize=(10, 5))
plt.plot(gd_fir[0], gd_fir[1], label="FIR - Ordem 50")
plt.plot(gd_iir[0], gd_iir[1], label="IIR Butterworth - Ordem 4")
plt.title("Comparação do Atraso de Grupo")
plt.xlabel("Frequência (Hz)")
plt.ylabel("Atraso (amostras)")
plt.xlim(0, 150)
plt.grid(True)
plt.legend()
plt.savefig("figura5_atraso_grupo.png", dpi=300, bbox_inches="tight")
plt.show()
