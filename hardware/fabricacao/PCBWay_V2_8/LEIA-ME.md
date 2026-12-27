# Pacote de fabricação para a PCBWay · V2.8

Placa CM5_RP2040_MZM_12V da versão 2.1 (revisão de projeto V2.8): 145 × 105 mm, seis camadas, componentes nas duas faces e entrada de 12 V. Os Gerbers, a furação e o pick-and-place foram exportados do Altium Designer 26.11.1 em 26/12/2026, às 20:56.

O pacote está completo e confere com a placa. O que a fábrica precisa aceitar por escrito está em [Antes do pedido](#antes-do-pedido).

## O que enviar

| Pedido | Arquivo | Situação |
| --- | --- | --- |
| Placa (PCB) | [Gerber_CM5_RP2040_MZM_V2_8.zip](Gerber_CM5_RP2040_MZM_V2_8.zip) | Pronto. Traz os 15 Gerbers de [gerber](gerber) e os 5 arquivos de [furacao](furacao) |
| Estêncil (Top e Bottom) | O mesmo ZIP, que inclui as camadas de pasta | Pronto |
| Vias preenchidas | [VIPPO.csv](../VIPPO.csv) | Pronta. Lista só as 32 vias que precisam de preenchimento. Os Gerbers não marcam essas vias |
| Pontes de máscara finas | [Mask_webs.csv](../Mask_webs.csv) | Pronta. Enviar para o aceite da fábrica |
| Lista de peças | [BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx](montagem/BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx) | Pronta: 353 componentes e as duas barras do Pico |
| Posições de montagem | [PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv](montagem/PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv) | Pronta: os mesmos 353 componentes, com o centro em mm, a face e a rotação do Altium |
| Desenhos de montagem | [Top](../../montagem/Montagem_Top_V2_8.pdf) e [Bottom](../../montagem/Montagem_Bottom_V2_8.pdf) | Prontos, com os quadros da placa e a pinagem dos conectores |
| Especificação | [Fabricacao_PCBWay.md](../Fabricacao_PCBWay.md) | Preencher o pedido com esses parâmetros |
| Desenho da placa (opcional) | [DWF.pdf](../../../docs/relatorios/PDF/DWF.pdf) | Vistas, camadas, empilhamento e tabela com os 1.334 furos. A lista de componentes da folha 3 está incompleta: usar a lista de peças acima |

A segunda aba da lista de peças traz o que não é montado e o que é instalado depois: CM5, antena, plugue do J200 e jumpers.

## Camadas do ZIP

| Arquivo | Conteúdo |
| --- | --- |
| `Copper_Signal_Top` | L1, componentes, sinais, alimentação e GND |
| `Copper_Signal_1` | L2, plano de GND |
| `Copper_Signal_2` | L3, GND, alimentação e sinais |
| `Copper_Signal_3` | L4, GND, sinais e alimentação |
| `Copper_Signal_4` | L5, plano de GND |
| `Copper_Signal_Bot` | L6, componentes, sinais, alimentação e GND |
| `Soldermask_Top` e `Soldermask_Bot` | Máscara de solda |
| `Paste_Top` e `Paste_Bot` | Pasta de solda, para o estêncil |
| `Legend_Top` e `Legend_Bot` | Serigrafia |
| `Profile` | Contorno da placa |
| `PTH_Drill` e `NPTH_Drill` | Furação metalizada e não metalizada em Gerber X2, para conferência |
| `RoundHoles-Plated.TXT`, `RoundHoles-NonPlated.TXT` e `SlotHoles-Plated.TXT` | Furação NC Drill (Excellon, em mm). A placa deve ser furada por eles |
| `.DRR` e `.LDP` | Lista de ferramentas e pares de camadas |

O Altium também exportou camadas mecânicas, desenhos e os mesmos Gerbers no formato antigo (RS-274X). Nada disso vai para a fábrica.

## Conferência

Os arquivos foram comparados com o PcbDoc de `hardware/altium`.

| Verificação | Resultado |
| --- | --- |
| Integridade | As somas MD5 internas dos Gerbers conferem |
| Formato | Gerber X2, em mm, 4 inteiros e 5 decimais, origem no canto inferior esquerdo |
| Contorno | Retângulo fechado de 145 × 105 mm |
| Cobre | Trilhas, ilhas, vias e zonas iguais às do PcbDoc nas seis camadas. L2 e L5 têm uma peça única de GND |
| Curtos e redes abertas | 0 curtos e 0 redes abertas nas 236 redes |
| Folga entre redes | Mínimo de 0,15 mm em cada camada, igual à regra |
| Furos não metalizados até o cobre interno | 0,355 mm até as zonas. A trilha mais próxima, CM5_3V3 em L4, fica a 0,225 mm do H6 |
| Janela da antena do CM5 | Sem cobre nas seis camadas |
| Furação | 1.334 furos, iguais aos do PcbDoc e aos dos Gerbers de furação: 1.317 redondos metalizados, 7 rasgos metalizados e 10 não metalizados |
| Máscara | 739 aberturas no Top e 796 no Bottom, uma por ilha. As vias ficam cobertas |
| Pasta | 579 aberturas no Top e 639 no Bottom. Não há pasta nos pontos de teste, no SH500, no JP1201 nem nos fiduciais. O pad térmico do U200 tem quatro janelas |
| Serigrafia | Igual à do PcbDoc |
| Pick-and-place do Altium | 387 componentes, com posição, face, rotação e encapsulamento iguais aos do PcbDoc |
| Pick-and-place de envio | 353 componentes, os mesmos da lista de peças, 134 no Top e 219 no Bottom |

O centro do componente difere da origem em 19 peças: conectores, jumpers, SW1000 e U220. A versão de envio usa o centro.

Em [referencia](referencia) estão os arquivos originais do Altium que não vão no pedido: o pick-and-place, o contorno como caminho de fresa, a furação binária (`.DRL`) e a lista de componentes.

## Antes do pedido

A PCBWay precisa aceitar por escrito:

- o empilhamento e as espessuras de [Fabricacao_PCBWay.md](../Fabricacao_PCBWay.md);
- a impedância dos pares diferenciais, recalculada com os materiais reais;
- o acabamento ENIG;
- as 32 vias preenchidas de [VIPPO.csv](../VIPPO.csv);
- as pontes de máscara de 0,10 mm de [Mask_webs.csv](../Mask_webs.csv).

Se a placa mudar no Altium, repetir nesta ordem: Repour All, DRC com zero violação, salvar o PcbDoc e exportar tudo de novo.
