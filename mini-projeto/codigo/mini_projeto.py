import os
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Garante que a pasta de destino exista ao rodar o script
os.makedirs("../figuras", exist_ok=True)

# 1. Parâmetros e construção do sinal
fs = 1000
duracao = 2
t = np.arange(0, duracao, 1 / fs)
rng = np.random.default_rng(42)

sinal_util = np.sin(2 * np.pi * 5 * t)
interferencia = 0.5 * np.sin(2 * np.pi * 100 * t)
ruido = 0.1 * rng.normal(size=len(t))
x = sinal_util + interferencia + ruido

def espectro_sinal(s):
    n = len(s)
    f = np.fft.rfftfreq(n, 1 / fs)
    S = np.abs(np.fft.rfft(s)) / n * 2
    return f, S

# 2. Projeto dos filtros FIR e IIR
fc = 20
ordem_fir = 50
b_fir = signal.firwin(ordem_fir + 1, fc, fs=fs, window="hamming")
a_fir = [1]

ordem_iir = 4
b_iir, a_iir = signal.butter(ordem_iir, fc, fs=fs, btype="low")

# 3. Aplicação dos filtros
y_fir = signal.lfilter(b_fir, a_fir, x)
y_iir = signal.lfilter(b_iir, a_iir, x)

# --- FIGURA 8: Comparação Temporal ---
plt.figure(figsize=(11, 5))
plt.plot(t, x, alpha=0.35, label="Sinal original")
plt.plot(t, y_fir, label="Sinal filtrado FIR")
plt.plot(t, y_iir, label="Sinal filtrado IIR")
plt.xlim(0, 0.5)
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.title("Comparação dos Sinais Original e Filtrados")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura8_sinais_filtrados.png", dpi=300, bbox_inches="tight")
plt.show()

# --- FIGURA 9: Comparação Espectral (FFT) ---
f, X = espectro_sinal(x)
_, Y_fir = espectro_sinal(y_fir)
_, Y_iir = espectro_sinal(y_iir)

plt.figure(figsize=(11, 5))
plt.plot(f, X, alpha=0.5, label="Sinal Original (Entrada)")
plt.plot(f, Y_fir, linewidth=2, label="Saída FIR (Ordem 50)")
plt.plot(f, Y_iir, "--", linewidth=2, label="Saída IIR Butterworth (Ordem 4)")
plt.xlim(0, 150)
plt.xlabel("Frequência (Hz)")
plt.ylabel("Magnitude")
plt.title("Comparação dos Espectros de Magnitude (FFT)")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura9_espectros.png", dpi=300, bbox_inches="tight")
plt.show()

# --- FIGURA 4: Resposta em Magnitude ---
wf, hf = signal.freqz(b_fir, a_fir, worN=2048, fs=fs)
wi, hi = signal.freqz(b_iir, a_iir, worN=2048, fs=fs)

plt.figure(figsize=(11, 5))
plt.plot(wf, 20 * np.log10(np.maximum(np.abs(hf), 1e-12)), label="FIR - Ordem 50")
plt.plot(wi, 20 * np.log10(np.maximum(np.abs(hi), 1e-12)), label="IIR Butterworth - Ordem 4")
plt.axvline(fc, color="red", linestyle="--", label="Frequência de corte")
plt.xlim(0, 150)
plt.xlabel("Frequência (Hz)")
plt.ylabel("Magnitude (dB)")
plt.title("Comparação da Resposta em Magnitude FIR e IIR")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura4_comparacao_magnitude.png", dpi=300, bbox_inches="tight")
plt.show()

# --- FIGURA 10: Resposta de Fase ---
plt.figure(figsize=(11, 5))
plt.plot(wf, np.unwrap(np.angle(hf)), label="FIR (Ordem 50 - Fase Linear)")
plt.plot(wi, np.unwrap(np.angle(hi)), label="IIR Butterworth (Ordem 4 - Fase Não Linear)")
plt.axvline(fc, color="red", linestyle="--", label="Frequência de corte (20 Hz)")
plt.xlim(0, 150)
plt.xlabel("Frequência (Hz)")
plt.ylabel("Fase Desenrolada (rad)")
plt.title("Comparação da Resposta de Fase dos Filtros")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura10_fase_filtros.png", dpi=300, bbox_inches="tight")
plt.show()

# --- FIGURA 11: Polos e Zeros do IIR ---
z, p, k = signal.tf2zpk(b_iir, a_iir)
theta = np.linspace(0, 2 * np.pi, 400)

plt.figure(figsize=(6, 6))
plt.plot(np.cos(theta), np.sin(theta), "--", color="gray", label="Círculo unitário (|z| = 1)")
plt.scatter(z.real, z.imag, facecolors="none", edgecolors="blue", s=100, linewidths=2, label="Zeros (4 em z = -1)")
plt.scatter(p.real, p.imag, marker="x", color="red", s=100, linewidths=2, label="Polos IIR")
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.axis("equal")
plt.xlabel("Parte Real")
plt.ylabel("Parte Imaginária")
plt.title("Diagrama de Polos e Zeros do Filtro IIR (Butterworth Ordem 4)")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura11_polos_zeros_iir.png", dpi=300, bbox_inches="tight")
plt.show()

# --- FIGURA 12: Atraso de Grupo ---
gd_f = signal.group_delay((b_fir, a_fir), fs=fs)
gd_i = signal.group_delay((b_iir, a_iir), fs=fs)

plt.figure(figsize=(11, 5))
plt.plot(gd_f[0], gd_f[1], label="FIR (Ordem 50)")
plt.plot(gd_i[0], gd_i[1], label="IIR Butterworth (Ordem 4)")
plt.axvline(5, color="green", linestyle=":", label="Sinal útil (5 Hz)")
plt.axvline(fc, color="red", linestyle="--", label="Frequência de corte (20 Hz)")
plt.xlim(0, 150)
plt.ylim(0, 35)
plt.xlabel("Frequência (Hz)")
plt.ylabel("Atraso de Grupo (amostras)")
plt.title("Atraso de Grupo dos Filtros do Mini Projeto")
plt.legend()
plt.grid(True)
plt.savefig("../figuras/figura12_atraso_grupo_mp.png", dpi=300, bbox_inches="tight")
plt.show()
