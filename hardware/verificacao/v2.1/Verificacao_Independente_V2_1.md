# Verificação independente da V2.1

Placa CM5–RP2040–MZM, revisão de projeto V2.8, montagem interna E17.
PcbDoc salvo no Altium em 26/12/2026, às 10:15: SHA-256 `f3ec92480f523a29c5f293a478780c1257cd6ec8a84b9775cd4c37963f746f11`.

As medições foram feitas lendo a geometria direto do arquivo binário do PcbDoc, sem passar pelo Altium. Os planos de cobre foram calculados a partir dos contornos e das regras. Elas complementam o DRC nativo do Altium e não o substituem.

## DRC nativo do Altium

| Item | Resultado |
| --- | --- |
| Relatório | [DRC_Altium_V2_8.html](DRC_Altium_V2_8.html), de 26/12/2026 às 09:08:03, depois do Repour All |
| Violações | 0 |
| Avisos | 0 |
| Regras | Folga, curto-circuito, redes não roteadas, larguras, vias, máscara, pasta, furos, serigrafia, componentes, altura e outras, na lista de [Regras_Altium.csv](Regras_Altium.csv) |

O PcbDoc foi salvo depois desse DRC. Entre os dois, só mudaram dois textos da serigrafia superior: a identificação da placa, que ficou mais curta e foi para perto dos logotipos, e o rótulo −11V dos LEDs, que andou 0,15 mm em X e em Y. Trilhas, vias, ilhas e contornos dos planos são os mesmos, e os dois textos continuam dentro das folgas de serigrafia. Depois desse PcbDoc, a identificação da face inferior também foi encurtada para "CM5 / RP2040 / MZM-IQ", e os Gerbers já trazem o texto novo.

**O cobre dos planos não ficou salvo nesse arquivo.** Ele está nos Gerbers exportados às 11:05. Antes de exportar de novo, rode Tools » Polygon Pours » Repour All, repita o DRC e salve.

## Conferência independente

| Verificação | Resultado |
| --- | --- |
| Folga entre cobres de redes diferentes, nas seis camadas (regra de 0,15 mm) | 0 violações |
| Redes abertas, com os planos calculados | 0 |
| Planos de L2 e L5 | Uma peça contínua em cada camada |
| Menor distância entre bordas de furos | 0,305 mm (regra de 0,30 mm) |
| Vias | 1.198, todas de 0,60/0,30 mm, das quais 746 de GND |
| Vias que exigem preenchimento | 32, todas em [VIPPO.csv](../../fabricacao/VIPPO.csv) |
| Maior distância de um ponto da placa até um contato passante de GND | 6,0 mm |
| Cobre na janela da antena do CM5 (X 32,3 a 47,3 mm, Y 38,8 a 46,8 mm) | 0 mm² nas seis camadas |
| Cobre das faces externas perto dos furos H5 a H8 do CM5 | O mais próximo fica a 3,19 mm do centro, fora do círculo de Ø 6 mm |
| Pinos do esquemático e ilhas da placa | 1.338 pinos de 379 componentes, 0 divergências (146 pinos sem ligação) |
| Coordenadas de montagem e PcbDoc | 387 referências, 0 divergências |
| Ligações dos circuitos da V2.0 | Iguais. Só mudaram 41 pinos do CM5 que estavam sem uso |

## Gerbers e furação

Arquivos exportados do Altium em 26/12/2026, às 11:05, e guardados em [PCBWay_V2_8](../../fabricacao/PCBWay_V2_8/LEIA-ME.md). O cobre abaixo é o dos Gerbers, com os planos preenchidos pelo Altium.

| Verificação | Resultado |
| --- | --- |
| Trilhas, ilhas e vias das seis camadas | Iguais às do PcbDoc |
| Curtos, redes abertas e pedaços de cobre sem ligação | 0 |
| Menor folga entre redes diferentes | 0,15 mm, igual à regra |
| Cobre na janela da antena do CM5 | Nenhum, nas seis camadas |
| Cobre até a borda da placa | 0,50 mm em L1, 0,41 mm de L2 a L5 e 0,70 mm em L6 |
| Furos metalizados até o cobre interno de outra rede | 0,30 mm ou mais |
| **Furos não metalizados até o cobre interno** | **0,15 mm dos planos nos dez furos e 0,18 mm da trilha REF_ADC no H8. A corrigir** |
| **Área BUCK_SW e ilha 1 do L200** | **Só se encostam na borda, sem sobreposição. A corrigir** |
| Furação NC Drill | 1.334 furos, iguais aos do PcbDoc |
| Pick-and-place | 387 referências, 0 divergências |

As correções dos dois itens em negrito estão em [Antes do pedido](../../fabricacao/PCBWay_V2_8/LEIA-ME.md#antes-do-pedido).

## O que ainda depende de medição

- A impedância dos pares diferenciais vem de um modelo e precisa do cálculo da fábrica e do cupom.
- A corrente, a temperatura do U200 e a resposta do barramento de 5 V precisam do ensaio descrito em [notas técnicas](../../../docs/notas_tecnicas/Plano_de_ensaio_5V.md).
- As três telas ainda não foram ligadas à placa.

## Tabelas de apoio

| Arquivo | Conteúdo |
| --- | --- |
| [Regras_Altium.csv](Regras_Altium.csv) | As 88 regras do PcbDoc |
| [Todas_as_vias.csv](Todas_as_vias.csv) | Posição, rede e uso de cada via |
| [Pinos_esquema_e_placa.csv](Pinos_esquema_e_placa.csv) | Cada pino do esquemático e a ilha correspondente |
| [Pares_diferenciais.csv](Pares_diferenciais.csv) | Comprimento e diferença dos 13 trechos de par |
| [Bordas_montagem.csv](Bordas_montagem.csv) | Ilhas a menos de 3 mm da borda |
| [Auditoria_Designadores.csv](../../montagem/Auditoria_Designadores.csv) | Posição de cada designador na serigrafia |
