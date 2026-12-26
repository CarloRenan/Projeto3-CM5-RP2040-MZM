# Pacote de fabricação para a PCBWay · V2.8

Placa CM5_RP2040_MZM_12V da versão 2.1 (revisão de projeto V2.8): 145 × 105 mm, seis camadas, componentes nas duas faces e entrada de 12 V. Os Gerbers, a furação e o pick-and-place foram exportados do Altium Designer 26.11.1 em 26/12/2026, às 11:05.

**Ainda não enviar.** O pacote está completo e confere com a placa, mas faltam três correções pequenas no cobre, descritas em [Antes do pedido](#antes-do-pedido). Depois delas, os Gerbers e a furação serão exportados de novo.

## O que enviar

| Pedido | Arquivo | Situação |
| --- | --- | --- |
| Placa (PCB) | [Gerber_CM5_RP2040_MZM_V2_8.zip](Gerber_CM5_RP2040_MZM_V2_8.zip) | Conferido, a substituir depois das correções. Traz os 15 Gerbers de [gerber](gerber) e os 5 arquivos de [furacao](furacao) |
| Estêncil (Top e Bottom) | O mesmo ZIP, que inclui as camadas de pasta | Igual ao anterior |
| Vias preenchidas | [VIPPO.csv](../VIPPO.csv) | Pronta. Lista só as 32 vias que precisam de preenchimento. Os Gerbers não marcam essas vias |
| Pontes de máscara finas | [Mask_webs.csv](../Mask_webs.csv) | Pronta. Enviar para o aceite da fábrica |
| Lista de peças | [BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx](montagem/BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx) | Pronta: 353 componentes e as duas barras do Pico |
| Posições de montagem | [PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv](montagem/PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv) | Pronta: os mesmos 353 componentes, com o centro em mm, a face e a rotação do Altium |
| Desenhos de montagem | [Top](../../montagem/Montagem_Top_V2_8.pdf) e [Bottom](../../montagem/Montagem_Bottom_V2_8.pdf) | Servem para a montagem. Serão refeitos, porque ainda mostram a identificação antiga da placa |
| Especificação | [Fabricacao_PCBWay.md](../Fabricacao_PCBWay.md) | Preencher o pedido com esses parâmetros |
| Desenho da placa (opcional) | [DWF.pdf](../../../docs/relatorios/PDF/DWF.pdf) | Vistas, camadas, empilhamento e tabela com os 1.334 furos. A lista de componentes da folha 3 está incompleta: usar a lista de peças acima |

A segunda aba da lista de peças traz o que não é montado e o que é instalado depois: CM5, antena, plugue do J200 e jumpers.

## Camadas do ZIP

| Arquivo | Conteúdo |
| --- | --- |
| `Copper_Signal_Top` | L1, sinais e componentes |
| `Copper_Signal_1` | L2, plano de GND |
| `Copper_Signal_2` | L3, GND, 5 V e sinais |
| `Copper_Signal_3` | L4, sinais e GND |
| `Copper_Signal_4` | L5, plano de GND |
| `Copper_Signal_Bot` | L6, sinais e componentes |
| `Soldermask_Top` e `Soldermask_Bot` | Máscara de solda |
| `Paste_Top` e `Paste_Bot` | Pasta de solda, para o estêncil |
| `Legend_Top` e `Legend_Bot` | Serigrafia |
| `Profile` | Contorno da placa |
| `PTH_Drill` e `NPTH_Drill` | Furação metalizada e não metalizada em Gerber X2, para conferência |
| `RoundHoles-Plated.TXT`, `RoundHoles-NonPlated.TXT` e `SlotHoles-Plated.TXT` | Furação NC Drill (Excellon, em mm). A placa deve ser furada por eles |
| `.DRR` e `.LDP` | Lista de ferramentas e pares de camadas |

O Altium também exportou camadas mecânicas, desenhos, os mesmos Gerbers no formato antigo (RS-274X) e um ODB++ sem as camadas de cobre. Nada disso vai para a fábrica.

## Conferência

Os arquivos foram comparados com o PcbDoc de `hardware/altium`.

| Verificação | Resultado |
| --- | --- |
| Integridade | As somas MD5 internas dos Gerbers conferem |
| Formato | Gerber X2, em mm, 4 inteiros e 5 decimais, origem no canto inferior esquerdo |
| Contorno | Retângulo fechado de 145 × 105 mm |
| Cobre | Trilhas, ilhas e vias iguais às do PcbDoc nas seis camadas, agora com os planos preenchidos. L2 e L5 têm uma peça única de GND |
| Curtos e redes abertas | 0 curtos e 0 redes abertas nas 236 redes |
| Folga entre redes | Mínimo de 0,15 mm em cada camada, igual à regra |
| Janela da antena do CM5 | Sem cobre nas seis camadas |
| Furação | 1.334 furos, iguais aos do PcbDoc e aos dos Gerbers de furação: 1.317 redondos metalizados, 7 rasgos metalizados e 10 não metalizados |
| Máscara | 739 aberturas no Top e 796 no Bottom, uma por ilha. As vias ficam cobertas |
| Pasta | 579 aberturas no Top e 639 no Bottom. Não há pasta nos pontos de teste, no SH500, no JP1201 nem nos fiduciais. O pad térmico do U200 tem quatro janelas |
| Serigrafia | Igual à do PcbDoc, menos a identificação da face inferior, que ficou só "CM5 / RP2040 / MZM-IQ" |
| Pick-and-place do Altium | 387 componentes, com posição, face, rotação e encapsulamento iguais aos do PcbDoc |
| Pick-and-place de envio | 353 componentes, os mesmos da lista de peças, 134 no Top e 219 no Bottom |

O centro do componente difere da origem em 19 peças: conectores, jumpers, SW1000 e U220. A versão de envio usa o centro.

Em [referencia](referencia) estão os arquivos originais do Altium que não vão no pedido: o pick-and-place, o contorno como caminho de fresa, a furação binária (`.DRL`) e a lista de componentes, que ainda traz os sete códigos antigos.

## Antes do pedido

1. **Afastar os planos dos furos não metalizados.** De L2 a L5, o cobre dos planos chega a 0,15 mm (5,9 mil) da borda de H1 a H8 e dos dois pinos de guia do J102. A [PCBWay](https://www.pcbway.com/capabilities.html) pede 8 mil (0,20 mm) entre furo e cobre interno no processo normal de seis camadas e 6 mil no mais difícil. A [Eurocircuits](https://www.eurocircuits.com/?p=3648) pede 0,25 mm para furos não metalizados. O caso mais delicado é o H6, porque ali passam o plano de 5 V (L3) e os de GND, junto do parafuso do CM5. No Altium, basta uma regra Clearance de 0,35 mm, com a maior prioridade: `InPolygon` no primeiro campo e `PadIsPlated = 'False'` no segundo.
2. **Afastar a trilha REF_ADC do furo H8.** Em L4, ela passa a 0,18 mm da borda do furo. O trecho de 45° deve ir de X 55,86 e Y 50,64 até X 77,52 e Y 28,98 mm. Hoje ele vai de X 55,44 e Y 50,64 até X 77,52 e Y 28,56 mm. Os dois trechos vizinhos acompanham. A distância sobe para 0,48 mm.
3. **Reforçar a ligação do L200.** No Top, a área de cobre BUCK_SW só encosta na borda da ilha 1 do L200, ao longo de 2,5 mm, sem entrar nela. É a única ligação entre o U200 e o indutor. No polígono BUCK_SW_TOP, trocar a opção para Pour Over All Same Net Objects e acrescentar uma trilha de 2 mm na mesma rede, de X 118,40 a X 120,50, em Y 85,40 mm.
4. **Exportar de novo.** Repour All, DRC com zero violações, salvar o PcbDoc e gerar outra vez os Gerbers, a furação, a lista de componentes e o desenho.
5. **Aceite da PCBWay** por escrito para o empilhamento, a impedância, o ENIG, as 32 vias preenchidas e as pontes de máscara de 0,10 mm.
