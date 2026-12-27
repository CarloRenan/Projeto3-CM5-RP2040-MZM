# Simulações da V2.1

As dezenove simulações desta pasta usam os valores da placa V2.1 (revisão de projeto V2.8, montagem E20, entrada de 12 V). Os casos 01 a 15 vêm da V2.0 e foram executados de novo com C501 de 1 µF e C213 de 4,7 µF. Os casos 16 a 19 são novos e tratam da saída de −11 V e da linha de 5 V com as telas.

Nos netlists, ENABLE representa o sinal RELAY_EN da placa, e P11/N11 representam +11VA/−11VA. Os resultados e a análise estão no [relatório de simulações](../docs/relatorios/PDF/Relatorio_LTspice_CM5_RP2040_MZM.pdf).

## Como usar

- **LTspice:** abra o arquivo `.cir` desejado em `LTspice/` e execute Run. Os arquivos `.asc` são desenhos dos mesmos circuitos: cada pino recebe um rótulo de rede, e rótulos iguais unem redes. Os símbolos `CV_*.asy` ficam na mesma pasta.
- **ngspice (42 ou mais recente):** dentro desta pasta, rode `python3 ngspice/rodar_ngspice.py` para todos os casos ou `python3 ngspice/rodar_ngspice.py 03 10` para casos escolhidos. O script acrescenta as opções de convergência só na cópia de execução e grava os resultados em `resultados/`.
- **Medidas:** `python3 scripts/medidas.py` calcula os valores dos casos 13 e 16 a 19 a partir dos CSV.
- **Modelos:** `python3 scripts/conferir_modelos.py` compara os modelos dos casos 16 a 19 com valores das fichas dos fabricantes.
- **Gráficos:** `python3 scripts/graficos.py` refaz as figuras de `graficos/` a partir dos CSV.
- **Regenerar os arquivos:** `scripts/gerar_netlists.py` escreve os `.cir`, e `scripts/gerar_asc.py` escreve os `.asc` e confere, para cada caso, que o netlist do desenho é igual ao `.cir`.

## Casos

| Caso | Circuito | Redes principais | Resultado |
| --- | --- | --- | --- |
| 01 | TIA com corrente em patamares, nos três ganhos de JP500 (`.step SEL`) | TIA_OUT, PHOTO_ADC | 47,0 kΩ, 220 kΩ e 1,00 MΩ; VDARK = 0,248 V |
| 02 | Entrada com senoide de 17 Hz e 100 kΩ externos | GER, TIA_OUT, PHOTO_ADC | 0,788 V de média; 0,436 Vpp |
| 03 | Resposta AC do TIA, do filtro e do filtro de RF | TIA_OUT, PHOTO_ADC, PD_RAW, PD_K | TIA −3 dB em 7,24 kHz; filtro em 240 Hz; RF em 10,6 MHz |
| 04 | Transferência do driver I | DAC_I, DRV_I, BIAS_OUT_I, MON_I | Ganho 6,04; ±7,55 V |
| 05 | Três canais com tom de 17 Hz | BIAS_OUT_I/Q/PHI, MON_I/Q/PHI | −2,493 V, 0,000 V e +2,494 V com 10 kΩ |
| 06 | Comparação de cargas (aberta, 10 kΩ, 50 Ω) | DRV_x, BIAS_OUT_x | Razões 0,9996, 0,9974 e 0,693 |
| 07 | Desarme do relé | ENABLE, BIAS_F_I, BIAS_OUT_I | Saída a 0 V; driver mantém −2,5 V |
| 08 | Janela de proteção (DC) | MON_I, VHI, VLO, FAULT_N | BIAS_F entre −7,88 V e +7,85 V |
| 09 | Supervisão das fontes de ±11 V | P11, N11, RAIL_POS, RAIL_NEG, FAULT_N | Falha em +9,89 V e −9,79 V |
| 10 | Watchdog com heartbeat do CM5 parado | CM5_HEARTBEAT, WD_CM5, ENABLE | Desarme 0,48 s após a última borda |
| 11 | Referências após um degrau | VDARK, VMID_DAC | τ ≈ 8,5 ms e 5,0 ms |
| 12 | Alimentações a partir de 12 V, em corrente contínua | INT_P15, P11, N11, AVDD5, PER_3V3 | ±10,93 V; 5,00 V; 3,30 V |
| 13 | Estágio buck com PWM fixo | V5SYS, BUCK_SW, I(L200) | 5,03 V e 7,6 mVpp a 1 A |
| 14 | Cadeia com um MZM ideal | BIAS_OUT_I, POTENCIA_OPTICA, PHOTO_ADC | PHOTO_ADC de 0,25 V a 2,01 V |
| 15 | Trava de falha e novo armamento | FAULT_N, FAULT_LATCHED_N, MCU_ARM, ENABLE, RELAYS_CLOSED_N | Saída só volta após o rearme |
| 16 | Partida, degrau de carga e desligamento da saída de −11 V | INT_N15, REG_N11, REG_P11, I(F201) | Sem inversão na partida; −11,01 V em regime; +4,6 V com F201 aberto |
| 17 | Ganho de malha do conversor de 5 V nos seis modos de tela (AC) | BUCK_5V, FB_TOP | Margem de fase de 42,7° a 49,4° |
| 18 | Linha de 5 V com as telas: partida, chaves e degraus do CM5 | CM5_5V, USB_HOST_5V, I(L200) | 4,801 V a 5,245 V no CM5 |
| 19 | Conversor de 5 V ciclo a ciclo | BUCK_5V, V5SYS, CM5_5V, BUCK_SW | Confirma o caso 18 com até 5 mV de diferença; 3,0 mVpp |

Os casos 17 a 19 trazem também R204 de 39 kΩ e C208 de 4,7 nF, um ajuste possível da compensação que não está na montagem E20.

## Modelos

Os amplificadores usam os macromodelos da Texas Instruments em `modelos/` (OPA380 e OPAx197). DAC, referências, relés, comparadores, watchdog, trava de falha, reguladores, conversores e chaves usam os modelos funcionais de `modelos/funcionais.lib`, escritos para estes ensaios. O caso 14 usa um MZM didático. As origens, os valores e as condições de uso estão em [modelos/ORIGEM_E_CONDICOES.txt](modelos/ORIGEM_E_CONDICOES.txt).

## Pastas

- `LTspice/`: netlists `.cir`, desenhos `.asc` e símbolos `.asy`.
- `modelos/`: macromodelos da TI e modelos funcionais.
- `ngspice/`: script que executa os casos em lote.
- `resultados/`: formas de onda e medidas em CSV, do ngspice 42.
- `graficos/`: figuras usadas no relatório de simulações.
- `scripts/`: geração dos netlists, dos desenhos e dos gráficos, medidas e conferência dos modelos.
