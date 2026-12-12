# PDS---Parte---3

# Estudo Dirigido – Parte 3: Filtragem Digital, Filtros FIR e IIR

* **Disciplina:** Processamento Digital de Sinais (PDS)
* **Integrantes:** Maria Eduarda Correia Sousa
* **Período / Ano:** 2026

---

## Descrição do Problema
Este repositório contém as simulações computacionais, os scripts de projeto e o relatório técnico referentes à **Parte 3 do Estudo Dirigido de Processamento Digital de Sinais**. O objetivo é investigar o comportamento de filtros digitais FIR (Finite Impulse Response) e IIR (Infinite Impulse Response) quanto à resposta ao impulso, localização de polos e zeros no plano-$z$, estabilidade BIBO, magnitude, fase e atraso de grupo.

No **Mini Projeto Integrador**, aborda-se o problema de extrair um sinal útil senoidal de baixa frequência ($5\text{ Hz}$, amplitude $1,0$) contaminado por uma interferência senoidal de alta frequência ($100\text{ Hz}$, amplitude $0,5$) e ruído gaussiano ($\sigma = 0,1$), amostrado a $f_s = 1000\text{ Hz}$ durante $2\text{ segundos}$. Para solucionar o problema, foram projetados e comparados dois filtros passa-baixas com frequência de corte $f_c = 20\text{ Hz}$:
* **Filtro FIR:** Ordem $50$ ($51$ coeficientes) projetado pelo método das janelas (Janela de Hamming).
* **Filtro IIR:** Ordem $4$ utilizando a aproximação Butterworth.

---

## Ferramenta Computacional Utilizada
* **Linguagem:** Python 3.10+
* **Bibliotecas:**
  * `numpy` (manipulação vetorial e Transformada Rápida de Fourier - FFT)
  * `scipy.signal` (projeto de filtros `firwin` e `butter`, filtragem `lfilter`, resposta em frequência `freqz`, polos/zeros `tf2zpk` e atraso de grupo `group_delay`)
  * `matplotlib` (visualização gráfica no domínio do tempo, frequência e plano-$z$)

---

## Organização dos Arquivos

```text
PDS-Parte-3/
├── relatorio/
│   └── PDS_Estudo_Dirigido_Parte_3_2026.pdf
├── simulacoes/
│   ├── resposta-frequencia/
│   │   ├── magnitude_configuracoes.py
│   │   └── figura2_magnitude.png
│   ├── fir/
│   │   ├── simulacao_fir.py
│   │   └── figura6_impulso_fir.png
│   ├── iir/
│   │   ├── simulacao_iir.py
│   │   └── figura7_impulso_iir.png
│   ├── polos-zeros/
│   │   ├── polos_zeros_configuracoes.py
│   │   └── figura1_plano_z.png
│   ├── fase/
│   │   ├── fase_configuracoes.py
│   │   └── figura3_fase.png
│   └── atraso-grupo/
│       ├── atraso_grupo_comparacao.py
│       └── figura5_atraso_grupo.png
├── mini-projeto/
│   ├── codigo/
│   │   └── mini_projeto.py
│   ├── dados/
│   │   └── coeficientes_e_metricas.txt
│   └── figuras/
│       ├── figura4_comparacao_magnitude.png
│       ├── figura8_sinais_filtrados.png
│       ├── figura9_espectros.png
│       ├── figura10_fase_filtros.png
│       ├── figura11_polos_zeros_iir.png
│       └── figura12_atraso_grupo_mp.png
├── resultados/
│   └── tabela_10_8_resultados.csv
└── README.md
