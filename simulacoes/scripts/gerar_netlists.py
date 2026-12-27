# -*- coding: utf-8 -*-
"""Gera os netlists LTspice (.cir) da V2.1 a partir dos valores dos esquematicos.

Valores conferidos em hardware/altium (Conectividade_pinos.csv e BOM_PCB.csv, V2.8).
Os arquivos ficam em ASCII, como na V1.1, para abrir sem problemas de codificacao.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'LTspice')

HDR = """* Projeto CM5 V2.1 (revisao de projeto V2.8), entrada de 12 V no borne J200.
.include "../modelos/OPA380_TI.lib"
.include "../modelos/OPAx197_TI.lib"
.include "../modelos/funcionais.lib"
.options reltol=1e-5 abstol=1e-12 vntol=1e-6 itl1=300 method=gear
.temp 27
"""

def alim(vp='11', vn='-11', vrefa='2.5', vrefd='2.5'):
    return f"""V5 AVDD5 0 5
V33 MCU_3V3 0 3.3
VP P11 0 {vp}
VN N11 0 {vn}
VSYS V5SYS 0 5.0714932127
VREFA REF_ADC_RAW 0 {vrefa}
R400 REF_ADC_RAW REF_ADC 1m
C400 REF_ADC 0 1u
C401 REF_ADC 0 100n
VREFD REF_DAC 0 {vrefd}
C603 REF_DAC 0 150n
"""

def tia(jp='step', opa='OPA380', opb='OPAx197'):
    """TIA (U500), VDARK (U501), Sallen-Key (U502) e RC do ADC. JP500 seleciona o ganho."""
    if jp == 'step':
        j = """* JP500: SEL=1 -> pinos 1-2 (47 kohm // 470 pF); SEL=2 -> 3-4 (220 kohm // 100 pF); SEL=3 -> 5-6 (1 Mohm // 22 pF)
RJP12 FB_LOW TIA_OUT {if(SEL==1,10m,1T)}
RJP34 FB_NOM TIA_OUT {if(SEL==2,10m,1T)}
RJP56 FB_HIGH TIA_OUT {if(SEL==3,10m,1T)}
"""
    else:  # posicao fixa 3-4 (220 kohm)
        j = """* JP500 em 3-4: ganho nominal de 220 kohm. As outras redes ficam abertas.
RJP12 FB_LOW TIA_OUT 1T
RJP34 FB_NOM TIA_OUT 10m
RJP56 FB_HIGH TIA_OUT 1T
"""
    return f"""R506 PD_RAW PD_K 1k
C510 PD_RAW 0 15p
R507 PD_K FB_LOW 47.0k
C508 PD_K FB_LOW 470p
R500 PD_K FB_NOM 220k
C500 PD_K FB_NOM 100p
R508 PD_K FB_HIGH 1.00Meg
C509 PD_K FB_HIGH 22p
{j}C501 AVDD5 0 1u
R501 REF_ADC VDARK_DIV 90.9k
R502 VDARK_DIV 0 10.0k
C502 VDARK_DIV 0 1u
C503 AVDD5 0 100n
XU501 VDARK_DIV VDARK AVDD5 0 VDARK {opb}
XU500 VDARK PD_K AVDD5 0 TIA_OUT {opa}
R503 TIA_OUT SK_A 10.0k
R504 SK_A SK_B 10.0k
C504 SK_A SK_OUT 100n
C505 SK_B 0 47n
C506 AVDD5 0 100n
XU502 SK_B SK_OUT AVDD5 0 SK_OUT {opb}
R505 SK_OUT PHOTO_ADC 100
C507 PHOTO_ADC 0 10n
"""

def mid(op='OPAx197'):
    return f"""R602 REF_DAC MID_DIV 10.0k
R603 MID_DIV 0 10.0k
C604 MID_DIV 0 1u
C605 AVDD5 0 100n
XU601 MID_DIV VMID_DAC AVDD5 0 VMID_DAC {op}
C1100 AVDD5 0 100n
XU1100 REF_ADC REF_BUF AVDD5 0 REF_BUF {op}
"""

CH = {'I': ('7', '1110', '1111', '1112', '1110'),
      'Q': ('8', '1114', '1115', '1116', '1111'),
      'PHI': ('9', '1118', '1119', '1120', '1112')}

def canal(c, load='10k', op='OPAx197', cabo=None):
    p, ra, rb, rc, cm = CH[c]
    s = f"""R{p}00 VMID_DAC INV_{c} 10.0k
R{p}01 DRV_{c} INV_{c} 60.4k
C{p}03 DRV_{c} INV_{c} 3.3n
R{p}02 DAC_{c} NONINV_{c} 10.0k
R{p}03 NONINV_{c} 0 60.4k
C{p}04 NONINV_{c} 0 3.3n
XU{p}00 NONINV_{c} INV_{c} P11 N11 DRV_{c} {op}
C{p}01 P11 0 100n
C{p}02 N11 0 100n
R{p}04 DRV_{c} BIAS_F_{c} 22
C{p}00 BIAS_F_{c} 0 47n
SK{p}00NO BIAS_F_{c} BIAS_OUT_{c} ENABLE 0 CONTATO
BK{p}00NC CTL_NC_{c} 0 V={{3.3-V(ENABLE)}}
SK{p}00NC SAFE_R_{c} BIAS_OUT_{c} CTL_NC_{c} 0 CONTATO
R{p}05 SAFE_R_{c} 0 1k
R{p}06 BIAS_OUT_{c} 0 1Meg
RLOAD_{c} BIAS_OUT_{c} 0 {load}
R{ra} BIAS_F_{c} MON_{c} 80.6k
R{rb} REF_BUF MON_{c} 20.0k
R{rc} MON_{c} 0 26.7k
C{cm} MON_{c} 0 1n
"""
    if cabo:
        s += f"CCABO_{c} BIAS_OUT_{c} 0 {cabo}\n"
    return s

def janela():
    return """R1100 REF_BUF VHI 11.0k
R1101 VHI VLO 78.7k
R1102 VLO 0 11.0k
C1115 VHI 0 10n
C1116 VLO 0 10n
R1103 REF_BUF VRAIL 10.0k
R1104 VRAIL 0 15.0k
C1117 VRAIL 0 10n
R1006 P11 RAIL_POS 56.0k
R1007 RAIL_POS 0 10.0k
C1113 RAIL_POS 0 10n
R1008 N11 RAIL_NEG 113k
R1009 REF_BUF RAIL_NEG 10.0k
C1114 RAIL_NEG 0 10n
R1004 MCU_3V3 FAULT_N 10k
XU1101_1 VHI MON_I FAULT_N 0 CMP_OC
XU1101_2 MON_I VLO FAULT_N 0 CMP_OC
XU1101_3 VHI MON_Q FAULT_N 0 CMP_OC
XU1101_4 MON_Q VLO FAULT_N 0 CMP_OC
XU1102_1 VHI MON_PHI FAULT_N 0 CMP_OC
XU1102_2 MON_PHI VLO FAULT_N 0 CMP_OC
XU1102_3 RAIL_POS VRAIL FAULT_N 0 CMP_OC
XU1102_4 VRAIL RAIL_NEG FAULT_N 0 CMP_OC
"""

def mon_only(c):
    p, ra, rb, rc, cm = CH[c]
    return f"""R{ra} BIAS_F_{c} MON_{c} 80.6k
R{rb} REF_BUF MON_{c} 20.0k
R{rc} MON_{c} 0 26.7k
C{cm} MON_{c} 0 1n
"""

def pwl_steps(levels, t0=0.125, dt=0.025):
    """Patamares: nivel 0 ate t0; nivel k de t0+dt*(k-1) ate t0+dt*k."""
    pts = [(0, levels[0]), (t0 - 1e-5, levels[0])]
    for k, v in enumerate(levels[1:], start=1):
        ts = t0 + dt * (k - 1)
        pts += [(ts, v), (ts + dt - 1e-5, v)]
    pts.append((t0 + dt * (len(levels) - 1), levels[-1]))
    return 'PWL(' + ' '.join(f'{t:.5g} {v:.6g}' for t, v in pts) + ')', t0 + dt * (len(levels) - 1)

def g(v):
    return f'{v:.12g}'

GAIN = 60.4 / 10.0          # ganho do driver
DAC_M25 = 1.25 - 2.5 / GAIN  # DAC para -2,5 V no driver
DAC_P25 = 1.25 + 2.5 / GAIN
TOM = 0.02 / GAIN            # 20 mV de pico no driver

files = {}

# 01 ---------------------------------------------------------------------
lv = [k * 0.04 for k in range(26)]
pw, tend = pwl_steps(lv)
files['01_TIA_curva_estatica.cir'] = f"""TIA: curva estatica por patamares de corrente nos tres ganhos de JP500
* Fotodiodo representado por corrente ideal em J500 (PD_RAW); capacidade e fuga do detector nao modeladas.
* R506 (1 kohm) e C510 (15 pF) formam o filtro de RF da entrada.
* Patamares de 25 ms apos 100 ms de acomodacao; curva amostrada aos 90% de cada patamar. Nao e uma analise .dc.
* NORM vai de 0 a 1 em 25 patamares; IMAX e a corrente do ultimo patamar em cada ganho.
{HDR}{alim()}{tia('step')}.param IMAX={{if(SEL==1,100u,if(SEL==2,21u,4.6u))}}
VNORM NORM 0 {pw}
BIPD PD_RAW 0 I={{IMAX*V(NORM)}}
.step param SEL list 1 2 3
.tran 100u {g(tend)} 0 100u
.end
"""

# 02 ---------------------------------------------------------------------
files['02_TIA_bancada_17Hz.cir'] = f"""TIA e filtro: ensaio com gerador e resistor externo (17 Hz)
* Gerador de funcoes com resistor externo de 100 kohm ligado a J500; JP500 em 3-4 (220 kohm).
* Fontes estabilizadas e ADC de alta impedancia; nao simula SPI nem amostragem interna.
{HDR}{alim()}{tia('fixo')}VGER GER 0 SINE(0 0.1 17)
REXT GER PD_RAW 100k
.tran 100u 300m 0 100u
.meas tran MEDIA_TIA AVG V(TIA_OUT) FROM=0.1 TO=0.2764705882
.meas tran VPP_TIA PP V(TIA_OUT) FROM=0.1 TO=0.2764705882
.meas tran VPP_FILTRO PP V(PHOTO_ADC) FROM=0.1 TO=0.2764705882
.end
"""

# 03 ---------------------------------------------------------------------
files['03_TIA_filtro_AC.cir'] = f"""TIA e filtro: resposta em frequencia nos tres ganhos de JP500
* Analise de pequeno sinal em torno de 2 uA; sem parasitas de PCB, cabo ou fotodiodo.
* A faixa vai ate 100 MHz para mostrar o polo de R506 com C510 (cerca de 10,6 MHz).
{HDR}{alim()}{tia('step')}IPD PD_RAW 0 DC 2u AC 1u
.step param SEL list 1 2 3
.ac dec 100 1 100Meg
.end
"""

# 04 ---------------------------------------------------------------------
lv = [round(0.05 * k, 4) for k in range(51)]
pw, tend = pwl_steps(lv)
files['04_BIAS_I_curva_estatica.cir'] = f"""Canal I: curva estatica por patamares de DAC
* DAC substituido por fonte analogica ideal; contato de rele funcional; carga externa de 10 kohm.
* Patamares de 25 ms apos 100 ms de acomodacao; curva amostrada aos 90% de cada patamar. Nao e uma analise .dc.
{HDR}{alim()}{mid()}{canal('I')}VDAC DAC_I 0 {pw}
VEN ENABLE 0 3.3
.tran 100u {g(tend)} 0 100u
.end
"""

# 05 ---------------------------------------------------------------------
files['05_BIAS_tres_canais.cir'] = f"""Tres canais: I, Q e PHI com pequeno tom de 17 Hz
* DAC e contatos funcionais; os valores de comando nao sao limites autorizados para o MZM fisico.
* I = -2,5 V, Q = 0 V e PHI = +2,5 V no driver, cada um com tom de 20 mV de pico.
{HDR}{alim()}{mid()}VEN ENABLE 0 3.3
{canal('I')}VDAC_I DAC_I 0 SINE({g(DAC_M25)} {g(TOM)} 17)
{canal('Q')}VDAC_Q DAC_Q 0 SINE(1.25 {g(TOM)} 17)
{canal('PHI')}VDAC_PHI DAC_PHI 0 SINE({g(DAC_P25)} {g(TOM)} 17)
.tran 100u 300m 0 100u
.end
"""

# 06 ---------------------------------------------------------------------
files['06_BIAS_comparacao_cargas.cir'] = f"""Efeito da carga: sem carga externa, 10 kohm e 50 ohm
* I = sem carga externa; Q = 10 kohm; PHI = 50 ohm. Todos incluem 1 Mohm e a rede de monitoramento.
* Degrau do DAC de 1,25 V para o codigo de -2,5 V no driver aos 5 ms.
{HDR}{alim()}{mid()}VEN ENABLE 0 3.3
{canal('I', load='1e12')}VDAC_I DAC_I 0 PWL(0 1.25 5m 1.25 5.01m {g(DAC_M25)})
{canal('Q', load='10k')}VDAC_Q DAC_Q 0 PWL(0 1.25 5m 1.25 5.01m {g(DAC_M25)})
{canal('PHI', load='50')}VDAC_PHI DAC_PHI 0 PWL(0 1.25 5m 1.25 5.01m {g(DAC_M25)})
.tran 10u 30m 0 10u
.end
"""

# 07 ---------------------------------------------------------------------
files['07_BIAS_desarme.cir'] = f"""Canal I: abertura do rele e caminho de repouso
* Contatos ideais com Ron = 0,1 ohm; sem atraso mecanico nem rebote.
* CCABO_I representa cerca de 1 m de cabo coaxial (100 pF) entre J700 e a carga.
{HDR}{alim()}{mid()}{canal('I', cabo='100p')}VDAC DAC_I 0 {g(DAC_M25)}
VEN ENABLE 0 PWL(0 3.3 100m 3.3 100.001m 0)
.tran 20u 150m 0 20u
.end
"""

# 08 ---------------------------------------------------------------------
files['08_Protecao_janela_DC.cir'] = f"""Comparadores: janela de BIAS dos tres canais
* LM339B representado por comparador ideal com coletor aberto; offset, atraso e histerese nao modelados.
* U1100 ideal neste teste logico; rede resistiva preservada. Os filtros de 10 nF nao afetam a analise DC.
{HDR}{alim()}C1100 AVDD5 0 100n
E_REFBUF REF_BUF 0 REF_ADC 0 1
{mon_only('I')}{mon_only('Q')}{mon_only('PHI')}{janela()}VBI BIAS_F_I 0 0
VBQ BIAS_F_Q 0 0
VBP BIAS_F_PHI 0 0
.dc VBI -9 9 0.005
.end
"""

# 09 ---------------------------------------------------------------------
files['09_Protecao_alimentacoes.cir'] = f"""Comparadores: perda das alimentacoes analogicas
* Quedas impostas por fontes PWL; nao representam a dinamica fisica dos reguladores.
* +11VA e supervisionada por R1006/R1007; -11VA por R1008/R1009; ambas contra VRAIL = 1,5 V.
{HDR}{alim(vp='PWL(0 11 50m 11 80m 8 110m 11 200m 11)', vn='PWL(0 -11 120m -11 150m -8 180m -11 200m -11)')}C1100 AVDD5 0 100n
E_REFBUF REF_BUF 0 REF_ADC 0 1
{mon_only('I')}{mon_only('Q')}{mon_only('PHI')}{janela()}VBI BIAS_F_I 0 0
VBQ BIAS_F_Q 0 0
VBP BIAS_F_PHI 0 0
.tran 50u 200m 0 50u
.end
"""

# 10 ---------------------------------------------------------------------
hbc = 'PWL(0 0 ' + ' '.join(f'{t}m 0 {t}.001m 3.3 {t+10}m 3.3 {t+10}.001m 0' for t in range(100, 500, 100)) + ' 500m 0 500.001m 3.3)'
files['10_Watchdog_heartbeat.cir'] = f"""Watchdog: perda de bordas com heartbeat do CM5 travado em nivel alto
* Modelo funcional do CD74HCT123 (U1000), da trava U1002 e da porta AND U1001.
* tW nominal = 0,45 x 330 kohm x 3,3 uF = 0,49 s. Nao executa firmware nem valida tolerancias.
* Transicoes suavizadas apenas para convergencia; nao sao atrasos de datasheet.
{HDR}{alim()}{mid()}{canal('I')}VHBM MCU_HEARTBEAT 0 PULSE(0 3.3 100m 1u 1u 10m 100m)
VHBC CM5_HEARTBEAT 0 {hbc}
VARM MCU_ARM 0 PWL(0 0 50m 0 50.001m 3.3)
VFAULT FAULT_N 0 3.3
XWD_MCU MCU_HEARTBEAT MCU_ARM WD_MCU 0 MONO_FUNC RX=330k CX=3.3u
XWD_CM5 CM5_HEARTBEAT MCU_ARM WD_CM5 0 MONO_FUNC RX=330k CX=3.3u
XU1002 MCU_ARM FAULT_N FAULT_LATCHED_N 0 LATCH_FUNC
BEN ENABLE 0 V={{3.3*(1+tanh((V(WD_MCU)-2)/0.02))*(1+tanh((V(WD_CM5)-2)/0.02))*(1+tanh((V(FAULT_LATCHED_N)-1.65)/0.02))/8}}
VDAC DAC_I 0 {g(DAC_M25)}
.tran 100u 1.2 0 100u
.end
"""

# 11 ---------------------------------------------------------------------
files['11_Referencias_degrau.cir'] = f"""Referencias: resposta dos divisores e buffers a degrau
* Referencias ideais com degraus impostos; nao valida partida, ruido ou estabilidade do ADR431 e do DAC80504.
* Degraus de 2,5 V para 2,4 V aos 100 ms e de volta aos 130 ms, depois da acomodacao inicial.
{HDR}{alim(vrefa='PWL(0 2.5 100m 2.5 100.01m 2.4 130m 2.4 130.01m 2.5)', vrefd='PWL(0 2.5 100m 2.5 100.01m 2.4 130m 2.4 130.01m 2.5)')}R602 REF_DAC MID_DIV 10.0k
R603 MID_DIV 0 10.0k
C604 MID_DIV 0 1u
C605 AVDD5 0 100n
XU601 MID_DIV VMID_DAC AVDD5 0 VMID_DAC OPAx197
R501 REF_ADC VDARK_DIV 90.9k
R502 VDARK_DIV 0 10.0k
C502 VDARK_DIV 0 1u
C503 AVDD5 0 100n
XU501 VDARK_DIV VDARK AVDD5 0 VDARK OPAx197
.tran 20u 170m 0 20u
.end
"""

# 12 ---------------------------------------------------------------------
files['12_Alimentacoes_modelo_funcional.cir'] = f"""Alimentacoes: regime estatico a partir da entrada de 12 V
* Reguladores e TMR funcionais; Iadj=0, sem limites de corrente, perdas internas, estabilidade, ruido ou temperatura.
* Resistencias de passagem, quedas minimas e cargas sao hipoteses do modelo, indicadas abaixo.
* D201 (SMBJ13A) nao esta modelado: comeca a conduzir perto de 14,4 V e limita a faixa util de entrada.
* Projeto CM5 V2.1 (revisao de projeto V2.8), entrada de 12 V no borne J200.
.temp 27
VEXT EXT_P12 0 12
* F200 + Q200 (P-MOSFET contra inversao): 30 mohm no total
RPATH EXT_P12 VIN_P 0.03
C200 VIN_P 0 10u
C201 VIN_P 0 10u
* F220 + U220 (TMR 3-1223): +/-15 V para entrada a partir de 9 V; rampa linear abaixo disso
RF220 VIN_P VIN_DC 0.05
C220 VIN_DC 0 10u
BTMRP TMRP 0 V={{15*min(max(V(VIN_DC)/9,0),1)}}
RTMRP TMRP INT_P15 0.5
BTMRN TMRN 0 V={{-15*min(max(V(VIN_DC)/9,0),1)}}
RTMRN TMRN INT_N15 0.5
C210 INT_P15 0 10u
C222 0 INT_N15 10u
* F201 (250 mA) no ramo negativo
RF201 INT_N15 VIN_N 0.7
C212 VIN_N 0 10u
* U210 LM317 e U211 LM337: queda minima de 2 V
B317 POS_INT 0 V={{min(max(V(INT_P15)-2,0),max(1.25+V(ADJ_POS),0))}}
R317 POS_INT REG_P11 0.05
R210 REG_P11 ADJ_POS 120
R211 ADJ_POS 0 931
C211 REG_P11 0 10u
R214 REG_P11 P11 1m
B337 NEG_INT 0 V={{max(min(V(VIN_N)+2,0),min(V(ADJ_NEG)-1.25,0))}}
R337 NEG_INT REG_N11 0.05
R212 REG_N11 ADJ_NEG 120
R213 ADJ_NEG 0 931
C213 0 REG_N11 4.7u
R215 REG_N11 N11 1m
* U212 LT1763-5 alimentado por VIN_P atraves de FB210: queda minima de 0,3 V
RFB210 VIN_P VIN_A_FILT 0.15
C214 VIN_A_FILT 0 10u
B1763 LDO_INT 0 V={{min(max(V(VIN_A_FILT)-0.3,0),5)}}
R1763 LDO_INT REG_A5 0.05
C215 REG_A5 0 10u
R216 REG_A5 AVDD5 1m
C217 AVDD5 0 1u
* U213 TLV75533 alimentado por AVDD5: queda minima de 0,25 V
B755 LDO3_INT 0 V={{min(max(V(AVDD5)-0.25,0),3.3)}}
R755 LDO3_INT PER_3V3 0.05
C218 PER_3V3 0 1u
* Cargas representativas
ILPOS P11 0 20m
ILNEG 0 N11 20m
IL5 AVDD5 0 30m
IL3 PER_3V3 0 15m
.dc VEXT 6 15 0.05
.end
"""

# 13 ---------------------------------------------------------------------
files['13_Buck_PWM_potencia.cir'] = f"""Buck: estagio de potencia com PWM fixo a partir de 12 V
* Modelo didatico em malha aberta; nao e macromodelo do AP64501 e nao valida compensacao R204/C208/C209, partida ou EMI.
* Frequencia de 570 kHz e resistencias das chaves adotadas como hipoteses; L200 = XAL7070-682 (6,8 uH, DCR tipica 17,8 mohm).
* C205 a C207 com valor nominal; a reducao de capacitancia com a tensao continua nao esta modelada.
* Projeto CM5 V2.1 (revisao de projeto V2.8), entrada de 12 V no borne J200.
.temp 27
VEXT VIN_P 0 12
.param FSW=570k D=0.8*(1+118k/22.1k)/12
VPWM PWM 0 PULSE(0 1 0 2n 2n {{D/FSW}} {{1/FSW}})
BLOW PWM_N 0 V={{1-V(PWM)}}
SHS VIN_P BUCK_SW PWM 0 HS
SLS BUCK_SW 0 PWM_N 0 LS
.model HS SW(Ron=0.045 Roff=1e9 Vt=0.5 Vh=0)
.model LS SW(Ron=0.020 Roff=1e9 Vt=0.5 Vh=0)
L200 BUCK_SW L_OUT 6.8u IC=1
RL_DCR L_OUT V5SYS 0.0178
RESR V5SYS COUT 0.01
C205 COUT 0 22u IC=5.071493
C206 COUT 0 22u IC=5.071493
C207 COUT 0 22u IC=5.071493
R202 V5SYS BUCK_FB 118k
R203 BUCK_FB 0 22.1k
ILOAD V5SYS 0 PWL(0 1 1m 1 1.001m 2)
.tran 20n 2m 0 20n uic
.end
"""

# 14 ---------------------------------------------------------------------
lv = [round(0.5 + 0.025 * k, 4) for k in range(61)]
pw, tend = pwl_steps(lv)
files['14_MZM_malha_aberta.cir'] = f"""MZM ideal: cadeia funcional BIAS - potencia optica - fotocorrente - TIA
* MZM hipotetico: Vpi = 4 V, Pin = 1 mW, derivacao de 1%, responsividade 0,8 A/W. Nao identifica o MZM da UFCG nem simula malha fechada.
* Cadeia funcional com amplificadores ideais (ganho 1e6), sem saturacao ou ruido; JP500 em 3-4 (220 kohm).
* Patamares de 25 ms apos 100 ms de acomodacao; curva amostrada aos 90% de cada patamar.
.subckt OP_FUNC P M VP VN OUT
EGAIN OUT 0 P M 1e6
.ends OP_FUNC
{HDR}{alim()}{mid(op='OP_FUNC')}{canal('I', load='1e12', op='OP_FUNC')}{tia('fixo', opa='OP_FUNC', opb='OP_FUNC')}VEN ENABLE 0 3.3
VDAC DAC_I 0 {pw}
.param VPI=4 PIN_OPT=1m TAP=0.01 RESPONS=0.8 PHI0=0
BOPT POTENCIA_OPTICA 0 V={{PIN_OPT*0.5*(1+cos(3.141592653589793*V(BIAS_OUT_I)/VPI+PHI0))}}
BPD PD_RAW 0 I={{RESPONS*TAP*V(POTENCIA_OPTICA)}}
.tran 100u {g(tend)} 0 100u
.end
"""

# 15 ---------------------------------------------------------------------
files['15_Trava_de_falha_rearme.cir'] = f"""Trava de falha (U1002) e novo armamento pelo RP2040
* FAULT_N cai por 20 ms aos 300 ms; a saida so volta depois de uma nova borda de subida de MCU_ARM.
* MCU_ARM baixo tambem zera os monoestaveis (ARM_WD); eles voltam no proximo pulso de heartbeat.
* RELAYS_CLOSED_N representa a cadeia de contatos NA dos tres reles com pull-up de 10 kohm (R306).
* Modelos funcionais; nao executa firmware.
{HDR}{alim()}{mid()}{canal('I')}VHBM MCU_HEARTBEAT 0 PULSE(0 3.3 20m 1u 1u 10m 100m)
VHBC CM5_HEARTBEAT 0 PULSE(0 3.3 70m 1u 1u 10m 100m)
VARM MCU_ARM 0 PWL(0 0 50m 0 50.001m 3.3 600m 3.3 600.001m 0 650m 0 650.001m 3.3)
VFAULT FAULT_N 0 PWL(0 3.3 300m 3.3 300.001m 0 320m 0 320.001m 3.3)
XWD_MCU MCU_HEARTBEAT MCU_ARM WD_MCU 0 MONO_FUNC RX=330k CX=3.3u
XWD_CM5 CM5_HEARTBEAT MCU_ARM WD_CM5 0 MONO_FUNC RX=330k CX=3.3u
XU1002 MCU_ARM FAULT_N FAULT_LATCHED_N 0 LATCH_FUNC
BEN ENABLE 0 V={{3.3*(1+tanh((V(WD_MCU)-2)/0.02))*(1+tanh((V(WD_CM5)-2)/0.02))*(1+tanh((V(FAULT_LATCHED_N)-1.65)/0.02))/8}}
R306 MCU_3V3 RELAYS_CLOSED_N 10k
SREL RELAYS_CLOSED_N 0 ENABLE 0 CONTATO
VDAC DAC_I 0 {g(DAC_M25)}
.tran 100u 1.0 0 100u
.end
"""

# ---------------------------------------------------------------------------
# V2.1: casos 16 a 19
# ---------------------------------------------------------------------------
HDR21 = """* Projeto CM5 V2.1 (revisao de projeto V2.8), entrada de 12 V no borne J200.
.include "../modelos/funcionais.lib"
.options reltol=1e-4 abstol=1e-9 vntol=1e-6 itl1=300 method=gear
.temp 27
"""

def modos(modo='SEL', kc='1'):
    """Modos de tela: FA, FB e FC valem 1 quando a saida A, B ou C esta em uso."""
    return f""".param KC={kc}
.param MODO={modo}
.param FA={{if(MODO==2,1,if(MODO==5,1,if(MODO==6,1,0)))}}
.param FB={{if(MODO==3,1,if(MODO==5,1,0))}}
.param FC={{if(MODO==4,1,if(MODO==6,1,0))}}
"""

def u200(modelo='AP64501_MEDIO', r204='15.8k', c208='2.7n', injecao=False, mlcc=False, ic=False):
    """U200 com L200, C205 a C207, compensacao e divisor. C0V e a capacitancia de 22 uF com 5 V aplicados."""
    if modelo == 'AP64501_MEDIO':
        x = 'XU200 VIN_P BUCK_SW BUCK_FB BUCK_COMP BUCK_SS BUCK_5V 0 AP64501_MEDIO LX=6.8u'
    else:
        x = 'XU200 VIN_P BUCK_SW BUCK_FB BUCK_COMP BUCK_SS 0 AP64501_CICLO'
    i = lambda v: f' IC={v}' if ic else ''
    s = f"""{x}
C203 BUCK_SS 0 10n{i('1.2')}
R204 BUCK_COMP BUCK_COMP_RC {r204}
C208 BUCK_COMP_RC 0 {c208}{i('{VC0}')}
C209 BUCK_COMP 0 33p{i('{VC0}')}
L200 BUCK_SW L200_R 6.8u{i('{IL0}')}
RL200 L200_R BUCK_5V 17.8m
RC205 BUCK_5V C205_R 1.5m
"""
    for c in ('205', '206', '207'):
        s += (f'XC{c} C205_R 0 MLCC_FUNC C0=22u VA=8.80 MULT={{KC}}\n' if mlcc else f'C{c} C205_R 0 {{16.6u*KC}}{i("5.07")}\n')
    if injecao:
        s += '* VINJ abre a malha para medir o ganho: T = -V(BUCK_5V)/V(FB_TOP)\nVINJ BUCK_5V FB_TOP DC 0 AC 1\nR202 FB_TOP BUCK_FB 118k\n'
    else:
        s += 'R202 BUCK_5V BUCK_FB 118k\n'
    return s + 'R203 BUCK_FB 0 22.1k\n'

def trilho(mlcc=False, ic=False):
    """Cobre do +5V_SYS (RCU), contatos do J100 (RJ100) e banco C110, C111, C114 e C116."""
    i = ' IC=5.04' if ic else ''
    s = """* cobre do +5V_SYS calculado na placa a 60 graus: de R205 ate o CM5, 17,5 mohm; RJ100: contatos do J100 e do J101
R205 BUCK_5V V5_R205 0.2m
RCU1 V5_R205 V5_USB 7.6m
RCU2 V5_USB V5_HDMI 3.6m
RCU3 V5_HDMI V5_DSI 2.4m
RCU4 V5_DSI V5SYS 0.5m
RCU5 V5SYS J100_5V 3.2m
RJ100 J100_5V CM5_5V 16.8m
RC110 V5SYS C110_R 1.3m
RC114 V5SYS C114_R 8.3m
"""
    for c, no, c0, va, ef in (('110', 'C110_R', '47u', '5.875', '27.3u'), ('111', 'C110_R', '47u', '5.875', '27.3u'),
                              ('114', 'C114_R', '100u', '4.615', '46u'), ('116', 'C114_R', '100u', '4.615', '46u')):
        s += (f'XC{c} {no} 0 MLCC_FUNC C0={c0} VA={va} MULT={{KC}}\n' if mlcc else f'C{c} {no} 0 {{{ef}*KC}}{i}\n')
    return s

def saidas(chave=False, mlcc=False, ic=False, ios_usb='0.605'):
    """Saidas das telas. Com chave=True usa o TPS2553 funcional; sem ela, 85 mohm fixos. Com ic=True a chave comeca ligada."""
    i = ' IC=5.0' if ic else ''
    s = '* saidas das telas: U1200 (A), U1202 (B) e U1203 (C), limites tipicos de 397, 801 e 605 mA\n' if chave else \
        '* saidas das telas com as chaves fechadas: 85 mohm, valor tipico do TPS2553\n'
    dados = (('1200', 'V5SYS', '5.2m', 'A_5V_LIM', 'EN_A', '0.397', 'FA', ('1203', '1200')),
             ('1202', 'V5_DSI', '2.8m', 'DSI_5V', 'EN_B', '0.801', 'FB', ('1208',)),
             ('1203', 'V5_USB', '11.7m', 'USB_HOST_5V', 'EN_USB', ios_usb, 'FC', ('1214', '1215', '1217', '1218')))
    for u, no, rcu, sai, en, ios, f, caps in dados:
        s += f'RCU{u} {no} U{u}_IN {rcu}\n'
        if chave and ic:
            s += f'XU{u} U{u}_IN {sai} {en} 0 TPS2553_FUNC IOS={ios} VR0=6\nV{en} {en} 0 {{3.3*{f}}}\n'
        elif chave:
            s += f'VIU{u} U{u}_IN U{u}_P 0\nXU{u} U{u}_P {sai} {en} 0 TPS2553_FUNC IOS={ios}\nRS{u} {sai} 0 100k\n'
        else:
            s += f'RU{u} U{u}_IN {sai} {{if({f}==1,85m,1e9)}}\n'
        for c in caps:
            if u != '1203':
                s += f'C{c} {sai} 0 9.5u{i}\n'
            elif mlcc:
                s += f'XC{c} {sai} 0 MLCC_FUNC C0=100u VA=4.615 MULT={{KC}}\n'
            else:
                s += f'C{c} {sai} 0 {{46u*KC}}{i}\n'
    return s

def cargas_fixas(icm5):
    return f"""* cargas da reserva de projeto: CM5 e telas com potencia constante, o resto com corrente constante
.param VN=5.07
BCM5 CM5_5V 0 I={{{icm5}*VN/max(V(CM5_5V),2)}}
IFAN V5SYS 0 0.25
IOUTROS V5_R205 0 0.2535
IA A_5V_LIM 0 {{0.30*FA}}
BB DSI_5V 0 I={{0.64*FB*VN/max(V(DSI_5V),2)}}
BC USB_HOST_5V 0 I={{0.50*FC*VN/max(V(USB_HOST_5V),2)}}
RHDMI V5_HDMI 0 {{if(FC==1,92,1e9)}}
"""

# 16 ---------------------------------------------------------------------
files['16_Partida_menos_11V.cir'] = f"""Saida de -11 V: partida, degrau de carga e desligamento
* SEL: 1 = V2.1, C213 de 4,7 uF de tantalo com 6 ohm de ESR (maximo da ficha); 2 = o mesmo com 0,6 ohm;
* 3 = V2.0, C213 ceramico de 10 uF (7,5 uF com 11 V aplicados); 4 = V2.1 com o fusivel F201 aberto.
* Ceramicos de 10 uF / 50 V com a tensao aplicada: 5,35 uF em 15 V e 7,5 uF em 11 V.
* Reguladores funcionais ajustados as curvas das fichas; sem temperatura, protecao termica ou tolerancias.
{HDR21}.param C213V={{if(SEL==3,7.5u,4.7u)}}
.param ESR213={{if(SEL==2,0.6,if(SEL==3,5m,6))}}
.param RFUS={{if(SEL==4,1e9,0.58)}}
* U220 com a curva de subida da nota de aplicacao (12 V aplicados em 1 ms); desligado em 40 ms
VPERFIL PERFIL 0 PWL(0 0 1.1m 0 1.44m 1.2 1.88m 3.7 2.11m 6.9 2.37m 12.7 2.53m 14.5 2.9m 15 40m 15 40.01m 0)
XU220P PERFIL INT_P15 0 TMR3_FUNC
XU220N PERFIL 0 INT_N15 TMR3_FUNC
C210 INT_P15 0 5.35u
C224 INT_P15 0 100n
C222 0 INT_N15 5.35u
C223 0 INT_N15 100n
VIF201 INT_N15 F201_A 0
RF201 F201_A VIN_N {{RFUS}}
C212 0 VIN_N 5.35u
XU210 ADJ_POS INT_P15 REG_P11 LM317_FUNC
R210 REG_P11 ADJ_POS 120
R211 ADJ_POS 0 931
C211 REG_P11 0 7.5u
D210 REG_P11 INT_P15 DS1M
R214 REG_P11 P11 10m
XU211 ADJ_NEG VIN_N REG_N11 LM337_FUNC
R212 REG_N11 ADJ_NEG 120
R213 ADJ_NEG 0 931
C213 0 C213_R {{C213V}}
RC213 C213_R REG_N11 {{ESR213}}
D211 VIN_N REG_N11 DS1M
R215 REG_N11 N11 10m
* 100 nF junto de cada OPA197, LEDs, supervisao e corrente de repouso dos tres OPA197 (1,5 mA cada, maximo da ficha)
C701 P11 0 300n
C702 0 N11 300n
R217 P11 LED_D212 5.1k
D212 LED_D212 0 DLED
R218 0 LED_D213 5.1k
D213 LED_D213 N11 DLED
R1006 P11 0 66k
R1008 N11 RAIL_NEG 113k
R1009 RAIL_NEG REF_BUF 10k
VREFBUF REF_BUF 0 2.5
BIQ P11 N11 I={{4.5m*min(max(V(P11,N11)/4.5,0),1)}}
* carga extra de 85 mA entre 20 ms e 25 ms: leva a saida de -15 V aos 100 mA nominais do TMR 3-1223
VCARGA CARGA 0 PWL(0 0 20m 0 20.001m 1 25m 1 25.001m 0)
BCARGA 0 N11 I={{85m*V(CARGA)*min(max(-V(N11)/2,0),1)}}
.model DS1M D(IS=5n N=1.9 RS=40m)
.model DLED D(IS=1e-20 N=1.8 RS=5)
.step param SEL list 1 2 3 4
.tran 0.5u 80m 0 0.5u
.end
"""

# 17 ---------------------------------------------------------------------
files['17_Malha_5V_telas_AC.cir'] = f"""Conversor de 5 V: ganho de malha com o banco real e as telas
* SEL de 1 a 6: sem tela, A (SPI), B (DSI), C (HDMI e toque USB), A + B e A + C, com a capacitancia tipica em 5 V.
* SEL de 7 a 12: os mesmos modos com 20% menos capacitancia; de 13 a 18, com 20% a mais.
* SEL de 19 a 36: repete os 18 primeiros com R204 = 39 kohm e C208 = 4,7 nF, um ajuste possivel da compensacao.
* Modelo medio do AP64501 com os valores tipicos da ficha; valido bem abaixo dos 570 kHz.
{HDR21}.param BLOCO={{if(SEL>18,SEL-18,SEL)}}
{modos('{if(BLOCO>12,BLOCO-12,if(BLOCO>6,BLOCO-6,BLOCO))}', '{if(BLOCO>12,1.2,if(BLOCO>6,0.8,1))}')}.param R204V={{if(SEL>18,39k,15.8k)}}
.param C208V={{if(SEL>18,4.7n,2.7n)}}
VEXT VIN_P 0 12
{u200(r204='{R204V}', c208='{C208V}', injecao=True)}{trilho()}{saidas()}{cargas_fixas('1.75')}* ponto de partida do calculo do ponto de operacao
.nodeset V(BUCK_5V)=5.07 V(V5SYS)=5.03 V(CM5_5V)=5.0 V(BUCK_SS)=1.2 V(BUCK_COMP)=1.1 V(BUCK_FB)=0.8
.nodeset V(A_5V_LIM)=5 V(DSI_5V)=5 V(USB_HOST_5V)=5
.step param SEL list {' '.join(str(k) for k in range(1, 37))}
.ac dec 100 10 200k
.end
"""

# 18 ---------------------------------------------------------------------
files['18_Linha_5V_telas.cir'] = f"""Linha de 5 V com as telas: partida, chaves e degraus de carga
* SEL de 1 a 6: sem tela, A (SPI), B (DSI), C (HDMI e toque USB), A + B e A + C.
* SEL de 7 a 12: os mesmos modos com R204 = 39 kohm e C208 = 4,7 nF, um ajuste possivel da compensacao.
* SEL 13: sem tela, com o CM5 de 0,4 A para 0,9 A, valores tipicos da ficha do modulo.
* SEL 14 e 15: sem tela, com 20% menos capacitancia, na montagem atual e com o ajuste.
* SEL 16: C com o menor limite de U1203 (544 mA) e 20% mais capacitancia, para o tempo de carga do banco da USB.
* 0 ms: entra 12 V. 8 ms: CM5_3V3 liga as chaves. 14 ms: as telas puxam a corrente de projeto.
* 20 ms: o CM5 vai de 0,4 A para 1,75 A (reserva do projeto). 26 ms: volta para 0,4 A. 32 ms: as telas desligam.
* Modelo medio do AP64501, sem PFM; TPS2553 funcional; ceramicos com a perda por tensao das fichas.
{HDR21}{modos('{if(SEL==16,4,if(SEL>12,1,if(SEL>6,SEL-6,SEL)))}', '{if(SEL==16,1.2,if(SEL>13,0.8,1))}')}.param AJUSTE={{if(SEL==15,1,if(SEL>12,0,if(SEL>6,1,0)))}}
.param R204V={{if(AJUSTE==1,39k,15.8k)}}
.param C208V={{if(AJUSTE==1,4.7n,2.7n)}}
.param IOSUSB={{if(SEL==16,0.544,0.605)}}
.param ICM5={{if(SEL==13,0.9,1.75)}}
VEXT VIN_P 0 PWL(0 0 0.1m 0 0.2m 12)
{u200(r204='{R204V}', c208='{C208V}', mlcc=True)}{trilho(mlcc=True)}{saidas(chave=True, mlcc=True, ios_usb='{IOSUSB}')}VCM5_3V3 CM5_3V3 0 PWL(0 0 8m 0 8.01m 3.3)
EEN_A EN_A 0 CM5_3V3 0 {{FA}}
EEN_B EN_B 0 CM5_3V3 0 {{FB}}
EEN_USB EN_USB 0 CM5_3V3 0 {{FC}}
* cargas: CM5 e telas com potencia constante acima de 3 V, o resto com corrente constante
VTELA TELA 0 PWL(0 0 14m 0 14.01m 1 32m 1 32.01m 0)
VCPU ICPU 0 PWL(0 0.4 20m 0.4 20.01m {{ICM5}} 26m {{ICM5}} 26.01m 0.4)
.param VN=5.07
BCM5 CM5_5V 0 I={{if(V(CM5_5V)>3,V(ICPU)*VN/V(CM5_5V),V(ICPU)*max(V(CM5_5V),0)*VN/9)}}
BFAN V5SYS 0 I={{0.25*min(max(V(V5SYS)/3,0),1)}}
BOUTROS V5_R205 0 I={{0.2535*min(max(V(V5_R205)/3,0),1)}}
BA A_5V_LIM 0 I={{0.30*FA*V(TELA)*min(max(V(A_5V_LIM)/3,0),1)}}
BB DSI_5V 0 I={{0.64*FB*V(TELA)*VN*min(max(V(DSI_5V)/3,0),1)/max(V(DSI_5V),3)}}
BC USB_HOST_5V 0 I={{0.50*FC*V(TELA)*VN*min(max(V(USB_HOST_5V)/3,0),1)/max(V(USB_HOST_5V),3)}}
RHDMI V5_HDMI 0 {{if(FC==1,92,1e9)}}
.step param SEL list {' '.join(str(k) for k in range(1, 17))}
.tran 2u 38m 0 2u
.end
"""

# 19 ---------------------------------------------------------------------
files['19_Conversor_5V_ciclo_a_ciclo.cir'] = f"""Conversor de 5 V ciclo a ciclo com o banco real: ondulacao e degrau do CM5
* SEL: 1 = sem tela, 5 = A + B, 6 = A + C; 7 e 12 = sem tela e A + C com R204 = 39 kohm e C208 = 4,7 nF.
* Telas ligadas desde o inicio.
* O CM5 vai de 0,4 A para 1,75 A em 2 ms e volta em 5 ms. Serve para conferir o modelo medio do caso 18.
* Modelo funcional do AP64501 com relogio, rampa de compensacao, corrente de pico e chaves; nao e modelo de fabricante.
{HDR21}{modos('{if(SEL>6,SEL-6,SEL)}')}.param R204V={{if(SEL>6,39k,15.8k)}}
.param C208V={{if(SEL>6,4.7n,2.7n)}}
.param IL0={{0.92+0.30*FA+0.64*FB+0.56*FC}}
.param VC0={{0.79+0.089*(IL0+0.39)}}
VEXT VIN_P 0 12
{u200('AP64501_CICLO', r204='{R204V}', c208='{C208V}', ic=True)}{trilho(ic=True)}{saidas(chave=True, ic=True)}VCPU ICPU 0 PWL(0 0.4 2m 0.4 2.01m 1.75 5m 1.75 5.01m 0.4)
{cargas_fixas('V(ICPU)')}.step param SEL list 1 5 6 7 12
.save V(BUCK_5V) V(V5SYS) V(CM5_5V) V(BUCK_SW) I(L200)
.tran 10n 8m 0 10n uic
.end
"""

os.makedirs(OUT, exist_ok=True)
for name, txt in files.items():
    with open(os.path.join(OUT, name), 'w', encoding='ascii', newline='\n') as f:
        f.write(txt)
print('\n'.join(sorted(files)))
print('DAC -2.5 V =', g(DAC_M25), ' +2.5 V =', g(DAC_P25), ' tom =', g(TOM))
