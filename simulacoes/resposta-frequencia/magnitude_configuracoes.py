import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

w = np.linspace(0, np.pi, 1024)

# Configuração A: Zeros em +1 e -1
_, hA = signal.freqz(np.poly([1.0, -1.0]), [1.0], worN=w)
# Configuração B: Polos complexos raio 0.9, +-pi/3
_, hB = signal.freqz([1.0], np.poly(0.9 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))), worN=w)
# Configuração C: Polos complexos raio 0.5, +-pi/3
_, hC = signal.freqz([1.0], np.poly(0.5 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))), worN=w)
# Configuração D: Polo real em 1.05
_, hD = signal.freqz([1.0], np.poly([1.05]), worN=w)

plt.figure(figsize=(10, 5))
plt.plot(w, np.abs(hA), label="Configuração A")
plt.plot(w, np.abs(hB), label="Configuração B")
plt.plot(w, np.abs(hC), label="Configuração C")
plt.plot(w, np.abs(hD), label="Configuração D")
plt.title("Resposta em Magnitude das Configurações")
plt.xlabel("Frequência angular (rad/amostra)")
plt.ylabel("Magnitude")
plt.grid(True)
plt.legend()
plt.savefig("figura2_magnitude.png", dpi=300, bbox_inches="tight")
plt.show()
