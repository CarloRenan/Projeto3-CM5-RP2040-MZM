# -*- coding: utf-8 -*-
"""Calcula, a partir dos CSV de resultados/, os valores dos casos 13 e 16 a 19 citados no relatorio.

Uso:  python3 scripts/medidas.py      (depois de ngspice/rodar_ngspice.py)
Cada caso ganha um arquivo NN_..._medidas.csv com as colunas caso, medida, valor e unidade.
"""
import csv, math, os
import numpy as np

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'resultados')
MODO = {1: 'sem tela', 2: 'A', 3: 'B', 4: 'C', 5: 'A+B', 6: 'A+C'}
AJUSTE = ', R204 = 39k e C208 = 4,7n'


def le(nome):
    linhas = list(csv.reader(open(os.path.join(R, nome + '.csv'))))
    d = np.array([[float(x) for x in l] for l in linhas[1:]])
    return {k: d[:, i] for i, k in enumerate(linhas[0])}


def janela(d, no, a, b, f):
    """f aplicada ao no entre a e b, em milissegundos."""
    m = (d['time'] >= a * 1e-3) & (d['time'] <= b * 1e-3)
    return float(f(d[no][m]))


def integral(t, y):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(t)))


def grava(nome, linhas):
    with open(os.path.join(R, nome + '_medidas.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['caso', 'medida', 'valor', 'unidade'])
        w.writerows([c, m, f'{v:.6g}', u] for c, m, v, u in linhas)
    print(nome, len(linhas), 'medidas')


def caso13():
    d = le('13_Buck_PWM_potencia')
    v, i = 'v(v5sys)', 'l200#branch'
    cinco = 5 / 570
    grava('13_Buck_PWM_potencia', [
        ('1 A', 'media do +5V_SYS de 0,8 a 1,0 ms', janela(d, v, 0.8, 1.0, np.mean), 'V'),
        ('1 A', 'ondulacao em cinco ciclos de chaveamento', 1e3 * janela(d, v, 0.95, 0.95 + cinco, np.ptp), 'mVpp'),
        ('1 A', 'variacao em 200 us, com o resto da oscilacao do LC', 1e3 * janela(d, v, 0.8, 1.0, np.ptp), 'mVpp'),
        ('1 A', 'ondulacao da corrente em L200', janela(d, i, 0.95, 0.95 + cinco, np.ptp), 'App'),
        ('2 A', 'media do +5V_SYS de 1,8 a 2,0 ms', janela(d, v, 1.8, 2.0, np.mean), 'V'),
        ('2 A', 'minimo no degrau', janela(d, v, 1.0, 1.3, np.min), 'V')])


def caso16():
    n, saida = 'v(reg_n11)', []
    for s, rot in ((1, 'V2.1, ESR 6 ohm'), (2, 'V2.1, ESR 0,6 ohm'), (3, 'V2.0, ceramico'), (4, 'V2.1, F201 aberto')):
        d = le(f'16_Partida_menos_11V_SEL{s}')
        saida += [(rot, 'maximo do REG_N11 na partida (0 a 15 ms)', janela(d, n, 0, 15, np.max), 'V'),
                  (rot, 'minimo do REG_N11 na partida (0 a 15 ms)', janela(d, n, 0, 15, np.min), 'V'),
                  (rot, 'REG_N11 em regime (18 a 19,9 ms)', janela(d, n, 18, 19.9, np.mean), 'V'),
                  (rot, 'maximo do REG_N11 no desligamento (40 a 80 ms)', janela(d, n, 40, 80, np.max), 'V')]
        if s == 4:
            continue
        reg, com = janela(d, n, 18, 19.9, np.mean), janela(d, n, 24, 24.9, np.mean)
        saida += [(rot, 'REG_N11 com a carga extra de 85 mA', com, 'V'),
                  (rot, 'desvio quando a carga entra', 1e3 * (janela(d, n, 20, 20.09, np.max) - com), 'mV'),
                  (rot, 'desvio quando a carga sai', 1e3 * (janela(d, n, 25, 25.09, np.min) - reg), 'mV')]
        m = (d['time'] > 20.001e-3) & (d['time'] < 20.1e-3)
        x = d[n][m] - com
        fora = np.where(np.abs(x) > 5e-3)[0]
        saida += [(rot, 'tempo ate ficar a menos de 5 mV depois da carga',
                   1e6 * (d['time'][m][fora[-1]] - 20e-3) if len(fora) else 0.0, 'us'),
                  (rot, 'corrente maxima em F201 na partida', 1e3 * janela(d, 'vif201#branch', 0, 15, lambda q: np.max(np.abs(q))), 'mA'),
                  (rot, 'I2t em F201 na partida', 1e6 * integral(d['time'][d['time'] < 5e-3], d['vif201#branch'][d['time'] < 5e-3] ** 2), 'uA2s')]
    grava('16_Partida_menos_11V', saida)


def margem(d):
    """Frequencia de cruzamento e margem de fase de T = -V(BUCK_5V)/V(FB_TOP)."""
    T = -(d['real(buck_5v)'] + 1j * d['imag(buck_5v)']) / (d['real(fb_top)'] + 1j * d['imag(fb_top)'])
    f = d['frequency']
    db, fase = 20 * np.log10(np.abs(T)), np.unwrap(np.angle(T)) * 180 / np.pi
    fase -= 360 * np.round((fase[0] + 90) / 360)
    k = np.where((db[:-1] > 0) & (db[1:] <= 0))[0][0]
    lf = np.interp(0, [-db[k], -db[k + 1]], [math.log10(f[k]), math.log10(f[k + 1])])
    return 10 ** lf, 180 + np.interp(lf, np.log10(f), fase), f, db, fase


def caso17():
    saida = []
    grupo = {0: 'tipica', 1: '-20%', 2: '+20%'}
    for s in range(1, 37):
        fc, mf = margem(le(f'17_Malha_5V_telas_AC_SEL{s}'))[:2]
        rot = f'{MODO[(s - 1) % 6 + 1]}, capacitancia {grupo[(s - 1) // 6 % 3]}' + (AJUSTE if s > 18 else '')
        saida += [(rot, 'frequencia de cruzamento', fc, 'Hz'), (rot, 'margem de fase', mf, 'graus')]
    grava('17_Malha_5V_telas_AC', saida)


def caso18():
    v, saida = 'v(cm5_5v)', []
    for s in range(1, 17):
        d = le(f'18_Linha_5V_telas_SEL{s}')
        rot = {13: 'sem tela, CM5 ate 0,9 A', 14: 'sem tela, capacitancia -20%', 15: 'sem tela, capacitancia -20%' + AJUSTE,
               16: 'C, limite de 544 mA e capacitancia +20%'}.get(s) or MODO[(s - 1) % 6 + 1] + ('' if s < 7 else AJUSTE)
        t = d['time']
        sobe = t < 6e-3
        saida += [(rot, 'maximo no CM5 na partida', janela(d, v, 0, 7.9, np.max), 'V'),
                  (rot, 'instante em que o CM5 chega a 4,75 V', 1e3 * float(t[np.argmax(d[v] >= 4.75)]), 'ms'),
                  (rot, 'maior recuo da tensao durante a subida',
                   1e3 * float(np.max(np.maximum.accumulate(d[v][sobe][:np.argmax(d[v][sobe]) + 1]) - d[v][sobe][:np.argmax(d[v][sobe]) + 1])), 'mV'),
                  (rot, 'minimo no CM5 ao ligar as chaves', janela(d, v, 8, 13.9, np.min), 'V'),
                  (rot, 'minimo no CM5 quando as telas puxam corrente', janela(d, v, 14, 19.9, np.min), 'V'),
                  (rot, 'CM5 antes do degrau', janela(d, v, 19, 19.9, np.mean), 'V'),
                  (rot, 'minimo no CM5 quando ele sobe de 0,4 A', janela(d, v, 20, 25.9, np.min), 'V'),
                  (rot, 'CM5 em regime com a carga maxima', janela(d, v, 25.3, 25.9, np.mean), 'V'),
                  (rot, 'maximo no CM5 quando ele volta a 0,4 A', janela(d, v, 26, 31.9, np.max), 'V'),
                  (rot, 'maximo no CM5 quando as telas desligam', janela(d, v, 32, 38, np.max), 'V'),
                  (rot, 'corrente media maxima em L200', janela(d, 'l200#branch', 0, 38, np.max), 'A')]
        for no, i, nome in (('v(a_5v_lim)', 'viu1200#branch', 'U1200'), ('v(dsi_5v)', 'viu1202#branch', 'U1202'),
                            ('v(usb_host_5v)', 'viu1203#branch', 'U1203')):
            fim = float(np.interp(13.5e-3, t, d[no]))
            if fim > 1:
                m = t > 8e-3
                k = np.argmax(d[no][m] >= 0.95 * fim)
                saida += [(rot, f'corrente maxima em {nome} ao ligar', janela(d, i, 8, 13.9, np.max), 'A'),
                          (rot, f'tempo de {nome} ate 95% da saida', 1e3 * float(t[m][k]) - 8.0, 'ms')]
    grava('18_Linha_5V_telas', saida)


def caso19():
    v, saida = 'v(cm5_5v)', []
    for s in (1, 5, 6, 7, 12):
        rm = MODO[(s - 1) % 6 + 1] + (AJUSTE if s > 6 else '')
        d = le(f'19_Conversor_5V_ciclo_a_ciclo_SEL{s}')
        saida += [(rm, 'minimo no CM5 no degrau de subida', janela(d, v, 2, 4.98, np.min), 'V'),
                  (rm, 'maximo no CM5 no degrau de descida', janela(d, v, 5, 8, np.max), 'V')]
        for a, b, rot in ((1.98, 1.99999, 'com o CM5 em 0,4 A'), (4.98, 4.99999, 'com o CM5 em 1,75 A')):
            for no, nome, k, u in (('v(buck_5v)', 'saida do U200', 1e3, 'mVpp'), ('v(v5sys)', '+5V_SYS junto do banco', 1e3, 'mVpp'),
                                   ('l200#branch', 'corrente em L200', 1, 'App')):
                m = (d['time'] >= a * 1e-3) & (d['time'] <= b * 1e-3)
                x, t = d[no][m], d['time'][m]
                x = x - np.polyval(np.polyfit(t, x, 1), t)      # tira a variacao lenta da media
                saida.append((rm, f'ondulacao, {nome}, {rot}', k * float(np.ptp(x)), u))
    grava('19_Conversor_5V_ciclo_a_ciclo', saida)


if __name__ == '__main__':
    for f in (caso13, caso16, caso17, caso18, caso19):
        f()
