# Simulações e a V2.0

As simulações desta pasta foram feitas com os valores da V1.1 (alimentação de 15 V). Os modelos da Texas Instruments que elas usam (`../modelos/OPA380_TI.lib`, `../modelos/OPAx197_TI.lib` e `../modelos/funcionais.lib`) não estão no repositório. A tabela indica o que continua representativo na V2.0 e o que precisa ser simulado de novo no LTspice.

| Simulação | Situação na V2.0 | O que mudou |
| --- | --- | --- |
| 01 TIA, curva estática | Válida para o ganho nominal (220 kΩ) | R506 de 10 kΩ para 1 kΩ, sem efeito em regime contínuo; os ganhos de 47 kΩ e 1 MΩ (JP500) não foram simulados |
| 02 TIA, senoide de 17 Hz | Válida para o ganho nominal | Idem |
| 03 TIA e filtro, resposta AC | Válida | Filtro Sallen-Key inalterado; C510 (15 pF) com R506 forma um polo próximo de 10,6 MHz |
| 04 BIAS I, curva estática | Refazer | Ganho de 6,34 para 6,04 (R701/R703 = 60,4 kΩ); saída de 22 Ω com 47 nF; 3,3 nF na realimentação |
| 05 BIAS, três canais | Refazer | Idem, nos três canais |
| 06 BIAS, comparação de cargas | Refazer | Resistor de saída de 220 Ω para 22 Ω, que muda a tensão na carga |
| 07 BIAS, desarme | Refazer | Capacitor de saída de 1 µF para 47 nF, que muda a descarga pelo resistor de 1 kΩ |
| 08 Proteção por janela de tensão | Limiares válidos; dinâmica a refazer | Filtros de 10 nF nos divisores da janela |
| 09 Supervisão das alimentações | Limiares válidos; dinâmica a refazer | Filtros de 10 nF nos divisores; ±11 V mantidos |
| 10 Watchdog e heartbeat | Refazer | 1 MΩ com 1 µF para 330 kΩ com 3,3 µF, com diodos de descarga e trava de falha |

As simulações de fontes e do conversor buck descritas no relatório também dependem da entrada de 12 V e do novo indutor de 6,8 µH.
