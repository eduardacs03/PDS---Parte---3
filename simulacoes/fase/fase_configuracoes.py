import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

w = np.linspace(0, np.pi, 1024)

_, hA = signal.freqz(np.poly([1.0, -1.0]), [1.0], worN=w)
_, hB = signal.freqz([1.0], np.poly(0.9 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))), worN=w)
_, hC = signal.freqz([1.0], np.poly(0.5 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))), worN=w)
_, hD = signal.freqz([1.0], np.poly([1.05]), worN=w)

plt.figure(figsize=(10, 5))
plt.plot(w, np.angle(hA), label="Configuração A")
plt.plot(w, np.angle(hB), label="Configuração B")
plt.plot(w, np.angle(hC), label="Configuração C")
plt.plot(w, np.angle(hD), label="Configuração D")
plt.title("Resposta em Fase das Configurações")
plt.xlabel("Frequência angular (rad/amostra)")
plt.ylabel("Fase (rad)")
plt.grid(True)
plt.legend()
plt.savefig("figura3_fase.png", dpi=300, bbox_inches="tight")
plt.show()
