# -*- coding: utf-8 -*-
"""Confere os modelos dos casos 16 a 19 com valores lidos nas fichas dos fabricantes.

Uso, dentro da pasta simulacoes: python3 scripts/conferir_modelos.py
Grava resultados/Conferencia_dos_modelos.csv. Precisa do ngspice 42 ou mais recente.

As leituras de curva foram feitas a olho nas figuras das fichas e servem so para comparar ordem de grandeza e forma.
"""
import csv
import os
import re
import subprocess
import tempfile

import numpy as np

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LT = os.path.join(BASE, 'LTspice')
SAIDA = os.path.join(BASE, 'resultados', 'Conferencia_dos_modelos.csv')
OPC = {True: '.options rshunt=1e12 reltol=1e-5 abstol=1e-12 vntol=1e-6 itl1=300 method=gear',
       False: '.options rshunt=1e12 reltol=1e-3 method=gear'}


def roda(texto, vetores, ac=False):
    cols = ' '.join(f'real({v}) imag({v})' for v in vetores) if ac else ' '.join(f'v({v})' for v in vetores)
    with tempfile.TemporaryDirectory() as tmp:
        dk, out = os.path.join(LT, '_run_modelo.cir'), os.path.join(tmp, 'out.txt')
        t = re.sub(r'(?m)^\.options .*$', OPC[ac], texto)
        with open(dk, 'w') as f:
            f.write(t + f'.control\nset wr_singlescale\nset wr_vecnames\nrun\nwrdata {out} {cols}\n.endc\n.end\n')
        with open(os.path.join(LT, '.spiceinit'), 'w') as f:
            f.write('set ngbehavior=ltpsa\n')
        try:
            r = subprocess.run(['ngspice', '-b', dk], cwd=LT, capture_output=True, text=True, timeout=600)
        finally:
            os.remove(dk)
            os.remove(os.path.join(LT, '.spiceinit'))
        if not os.path.exists(out):
            raise SystemExit((r.stdout + r.stderr)[-2000:])
        d = np.loadtxt(out, skiprows=1)
    if ac:
        return d[:, 0], [d[:, 1 + 2 * i] + 1j * d[:, 2 + 2 * i] for i in range(len(vetores))]
    return d[:, 0], [d[:, 1 + i] for i in range(len(vetores))]


REGULADOR = """Conferencia do {modelo}
.include "../modelos/funcionais.lib"
.options x
.temp 27
VIN IN 0 {vin}
XU ADJ IN OUT {modelo}
R1 OUT ADJ 120
R2 ADJ 0 840
{carga}
"""

linhas = []


def anota(modelo, grandeza, simulado, ficha, unidade, origem):
    linhas.append([modelo, grandeza, f'{simulado:.4g}', ficha, unidade, origem])


# LM337-N: impedancia de saida (figura 5-10) e degrau de 1,5 A (figura 5-12), com 1 uF de tantalo e 4 ohm de ESR (hipotese)
CAP = 'CL 0 CR 1u\nRC CR OUT 4\n'
f, (z,) = roda(REGULADOR.format(modelo='LM337_FUNC', vin=-15, carga=CAP + 'IL 0 OUT DC 0.5 AC 1\n.ac dec 20 10 1Meg'), ['out'], ac=True)
for f0, lido in ((100, 0.028), (1e3, 0.04), (1e4, 0.13), (1e5, 1.0), (2e5, 1.3), (1e6, 1.2)):
    anota('LM337_FUNC', f'impedancia de saida em {f0:g} Hz', np.interp(f0, f, abs(z)), lido, 'ohm', 'LM337-N, figura 5-10')
t, (v,) = roda(REGULADOR.format(modelo='LM337_FUNC', vin=-15,
                                carga=CAP + 'IL 0 OUT PWL(0 50m 100u 50m 105u 1.55 125u 1.55 130u 50m)\n.tran 20n 160u 0 20n'), ['out'])
v0 = np.interp(95e-6, t, v)
m = (t > 100e-6) & (t < 120e-6)
anota('LM337_FUNC', 'desvio quando entram 1,5 A', np.max(np.abs(v[m] - v0)), 0.5, 'V', 'LM337-N, figura 5-12')

# LM317-N: impedancia de saida sem capacitor (figura 12)
f, (z,) = roda(REGULADOR.format(modelo='LM317_FUNC', vin=15, carga='IL OUT 0 DC 0.5 AC 1\n.ac dec 20 10 1Meg'), ['out'], ac=True)
for f0, lido in ((100, 0.014), (1e3, 0.02), (1e4, 0.2), (1e5, 1.7), (1e6, 5.0)):
    anota('LM317_FUNC', f'impedancia de saida em {f0:g} Hz', np.interp(f0, f, abs(z)), lido, 'ohm', 'LM317-N, figura 12')

# AP64501: exemplo de projeto da ficha (12 V para 5 V, 5 A, 3,6 uH, 45 uF)
f, (vo, ft) = roda("""Exemplo de projeto da ficha do AP64501
.include "../modelos/funcionais.lib"
.options x
.temp 27
VIN VIN_P 0 12
XU VIN_P SWM FB COMP SS VO 0 AP64501_MEDIO LX=3.6u
CSS SS 0 10n
R5 COMP CRC 15.8k
C5 CRC 0 2.7n
C6 COMP 0 33p
L1 SWM VO 3.6u
RC VO CO 1m
CO CO 0 45u
RL VO 0 1
VINJ VO FT DC 0 AC 1
R1 FT FB 115k
C4 FT FB 47p
R2 FB 0 22.1k
.ac dec 200 10 285k
""", ['vo', 'ft'], ac=True)
T = -vo / ft
db, fase = 20 * np.log10(np.abs(T)), np.unwrap(np.angle(T)) * 180 / np.pi
fase -= 360 * np.round((fase[0] + 90) / 360)
k = np.where((db[:-1] > 0) & (db[1:] <= 0))[0][0]
lf = np.interp(0, [-db[k], -db[k + 1]], np.log10(f[[k, k + 1]]))
anota('AP64501_MEDIO', 'frequencia de cruzamento no exemplo de projeto', 10 ** lf / 1e3, 13.8, 'kHz', 'AP64501, figuras 29 e 30')
anota('AP64501_MEDIO', 'margem de fase no exemplo de projeto', 180 + np.interp(lf, np.log10(f), fase), 101.1, 'graus', 'AP64501, figuras 29 e 30')

# Ceramicos: capacitancia com 5 V aplicados
for peca, c0, va, perda in (('C1210C226K3RACTU', 22, 8.80, 24), ('GRM32ER71A476KE15L', 47, 5.875, 42), ('GRM32ER61A107ME20L', 100, 4.615, 54)):
    anota('MLCC_FUNC', f'{peca} com 5 V aplicados', c0 / (1 + (5 / va) ** 2), round(c0 * (1 - perda / 100), 2), 'uF', 'curva de tensao da ficha')

with open(SAIDA, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['modelo', 'grandeza', 'simulacao', 'ficha', 'unidade', 'origem'])
    w.writerows(linhas)
for x in linhas:
    print(' | '.join(str(y) for y in x))
