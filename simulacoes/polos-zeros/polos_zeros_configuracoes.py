import numpy as np
import matplotlib.pyplot as plt

configs = {
    "Configuração A": {"zeros": np.array([1.0, -1.0]), "polos": np.array([])},
    "Configuração B": {"zeros": np.array([]), "polos": 0.9 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))},
    "Configuração C": {"zeros": np.array([]), "polos": 0.5 * np.exp(1j * np.array([np.pi/3, -np.pi/3]))},
    "Configuração D": {"zeros": np.array([]), "polos": np.array([1.05 + 0j])},
}

theta = np.linspace(0, 2 * np.pi, 400)
fig, axs = plt.subplots(2, 2, figsize=(10, 9))
fig.suptitle("Diagramas de Polos e Zeros no Plano-Z")

for ax, (titulo, dados) in zip(axs.flat, configs.items()):
    ax.plot(np.cos(theta), np.sin(theta), "k--", label="Círculo unitário")
    if len(dados["zeros"]) > 0:
        ax.scatter(dados["zeros"].real, dados["zeros"].imag, facecolors="none", edgecolors="blue", s=90, linewidths=2, label="Zeros")
    if len(dados["polos"]) > 0:
        ax.scatter(dados["polos"].real, dados["polos"].imag, marker="x", color="red", s=90, linewidths=2, label="Polos")
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.axvline(0, color="gray", linewidth=0.8)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.set_title(titulo)
    ax.set_xlabel("Parte real")
    ax.set_ylabel("Parte imaginária")
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.savefig("figura1_plano_z.png", dpi=300, bbox_inches="tight")
plt.show()
