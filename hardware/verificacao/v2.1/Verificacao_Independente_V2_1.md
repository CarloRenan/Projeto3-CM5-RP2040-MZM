# Verificação independente da V2.1

Placa CM5–RP2040–MZM, revisão de projeto V2.8, montagem interna E20.
PcbDoc salvo no Altium em 26/12/2026, às 20:59: SHA-256 `0eb669e5b12e042dafcfd9733a8dd2f41ebc7f7fd950384ac529def523545026`.

As medições foram feitas lendo a geometria direto do arquivo binário do PcbDoc e dos Gerbers, sem passar pelo Altium. O cobre das zonas é o que o Altium preencheu e salvou. Elas complementam o DRC nativo do Altium e não o substituem.

## DRC nativo do Altium

| Item | Resultado |
| --- | --- |
| Relatório | [DRC_Altium_V2_8.html](DRC_Altium_V2_8.html), de 26/12/2026 às 20:50:20, com as zonas preenchidas |
| Violações | 0 |
| Avisos | 0 |
| Regras | 95, das quais 4 desativadas: folga, curto-circuito, redes não roteadas, larguras, vias, máscara, pasta, furos, serigrafia, componentes, altura e outras, na lista de [Regras_Altium.csv](Regras_Altium.csv) |

**Um zero no DRC não garante as folgas maiores das zonas.** Na montagem E19, o Altium 26.11.1 listou as seis regras de folga com InPolygon, terminou sem violações e mesmo assim preencheu todas as zonas a 0,15 mm dos furos, dos fiduciais e das trilhas. Na E20, essas folgas vêm de 74 recortes fixos, e os valores abaixo foram medidos no cobre.

## Folgas das zonas de cobre

| Do cobre das zonas até | Camadas | Recortes | Pedido | Medido |
| --- | --- | ---: | ---: | ---: |
| Borda dos dez furos não metalizados | L2 a L5 | 40 | 0,35 mm | 0,355 mm |
| Dois pinos de guia do J102 | L1 e L6 | 4 | 0,35 mm | 0,355 mm |
| Borda dos furos H1 a H4 | L1 e L6 | 8 | 1,90 mm | 1,906 mm |
| Seis fiduciais | L1 e L6 | 6 | 1,00 mm | 1,006 mm |
| Pares diferenciais | L1 e L6 | 6 | 0,50 mm | 0,509 mm |
| Redes do fotodiodo: PD_K, PD_RAW, FB_NOM, FB_LOW e FB_HIGH | L1 e L6 | 10 | 0,50 mm | 0,507 mm |
| Cobre de outra rede | L1 a L6 | | 0,15 mm | 0,150 mm |

Os Gerbers dão os mesmos valores. A folga de cada recorte está em [Recortes_das_zonas.csv](Recortes_das_zonas.csv), e a lista das 50 zonas, em [Zonas_de_cobre.csv](Zonas_de_cobre.csv).

## Conferência independente

| Verificação | Resultado |
| --- | --- |
| Folga entre cobres de redes diferentes, nas seis camadas (regra de 0,15 mm) | 0 violações |
| Curtos e redes abertas, com o cobre preenchido pelo Altium | 0 e 0, nas 236 redes |
| Planos de L2 e L5 | Uma peça contínua em cada camada, ligada às 746 vias de GND |
| Pedaços de zona sem ligação com a própria rede | 0 |
| Área em cobre | 85,2% de L1, 96,0% de L2, 92,3% de L3, 92,7% de L4, 96,0% de L5 e 86,5% de L6 |
| Menor distância entre bordas de furos | 0,305 mm (regra de 0,30 mm) |
| Vias | 1.198, todas de 0,60/0,30 mm, das quais 746 de GND |
| Vias que exigem preenchimento | 32, todas em [VIPPO.csv](../../fabricacao/VIPPO.csv) |
| Maior distância de um ponto da placa até um contato passante de GND | 6,0 mm |
| Cobre na janela da antena do CM5 (X 32,3 a 47,3 mm, Y 38,8 a 46,8 mm) | 0 mm² nas seis camadas |
| Cobre das faces externas perto dos furos H5 a H8 do CM5 | O mais próximo fica a 3,16 mm do centro, fora do círculo de Ø 6 mm |
| Efeito das zonas na impedância dos pares, pelo modelo bidimensional | Menos de 0,1%, com a zona a 0,50 mm |
| Pinos do esquemático e ilhas da placa | 1.338 pinos de 379 componentes, 0 divergências (146 pinos sem ligação) |
| Coordenadas de montagem e PcbDoc | 387 referências, 0 divergências |
| Ligações dos circuitos da V2.0 | Iguais. Só mudaram 41 pinos do CM5 que estavam sem uso |

## Gerbers e furação

Arquivos exportados do Altium em 26/12/2026, às 20:56, e guardados em [PCBWay_V2_8](../../fabricacao/PCBWay_V2_8/LEIA-ME.md).

| Verificação | Resultado |
| --- | --- |
| Trilhas, ilhas, vias e zonas das seis camadas | Iguais às do PcbDoc |
| Curtos, redes abertas e pedaços de cobre sem ligação | 0 |
| Menor folga entre redes diferentes | 0,15 mm, igual à regra |
| Cobre na janela da antena do CM5 | Nenhum, nas seis camadas |
| Cobre até a borda da placa | 0,41 mm nas seis camadas |
| Furos metalizados até o cobre interno de outra rede | 0,30 mm ou mais |
| Furos não metalizados até o cobre interno | 0,355 mm até as zonas. As trilhas mais próximas ficam junto do H6: CM5_3V3 em L4, a 0,225 mm, e +5V_SYS em L3, a 0,293 mm |
| Furação NC Drill | 1.334 furos, iguais aos do PcbDoc |
| Pick-and-place | 387 referências, 0 divergências |

## O que ainda depende de medição

- A impedância dos pares diferenciais vem de um modelo e precisa do cálculo da fábrica e do cupom.
- A corrente, a temperatura do U200 e a resposta do barramento de 5 V precisam do ensaio descrito em [notas técnicas](../../../docs/notas_tecnicas/Plano_de_ensaio_5V.md).
- As três telas ainda não foram ligadas à placa.

## Tabelas de apoio

| Arquivo | Conteúdo |
| --- | --- |
| [Regras_Altium.csv](Regras_Altium.csv) | As 95 regras do PcbDoc |
| [Zonas_de_cobre.csv](Zonas_de_cobre.csv) | Camada, rede, ordem de preenchimento e área das 50 zonas |
| [Recortes_das_zonas.csv](Recortes_das_zonas.csv) | Os 74 recortes, com a folga pedida e a medida |
| [Todas_as_vias.csv](Todas_as_vias.csv) | Posição, rede e uso de cada via |
| [Pinos_esquema_e_placa.csv](Pinos_esquema_e_placa.csv) | Cada pino do esquemático e a ilha correspondente |
| [Pares_diferenciais.csv](Pares_diferenciais.csv) | Comprimento e diferença dos 13 trechos de par |
| [Bordas_montagem.csv](Bordas_montagem.csv) | Ilhas a menos de 3 mm da borda |
| [Auditoria_Designadores.csv](../../montagem/Auditoria_Designadores.csv) | Posição de cada designador na serigrafia |
