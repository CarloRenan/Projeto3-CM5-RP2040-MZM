# Pacote de fabricação para a PCBWay · V2.8

Placa CM5_RP2040_MZM_12V da versão 2.1 (revisão de projeto V2.8): 145 × 105 mm, seis camadas, componentes nas duas faces e entrada de 12 V. A furação e o pick-and-place foram exportados do Altium em 26/12/2026, às 10:40.

**Os Gerbers ainda não estão aqui.** Sem eles, o pacote não pode ser enviado.

## O que enviar

| Pedido | Arquivo | Situação |
| --- | --- | --- |
| Placa e estêncil | Gerbers X2 das seis camadas | Falta exportar do Altium, depois do Repour All |
| Furação | [furacao](furacao) | Conferida: os mesmos 1.334 furos do PcbDoc |
| Vias preenchidas | [VIPPO.csv](../VIPPO.csv) | Pronta. Lista só as 32 vias que precisam de preenchimento |
| Pontes de máscara finas | [Mask_webs.csv](../Mask_webs.csv) | Pronta. Enviar para o aceite da fábrica |
| Lista de peças | [BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx](montagem/BOM_PCBWay_CM5_RP2040_MZM_V2_8.xlsx) | Pronta: 353 componentes e as duas barras do Pico |
| Posições de montagem | [PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv](montagem/PickPlace_PCBWay_CM5_RP2040_MZM_V2_8.csv) | Pronta: os mesmos 353 componentes, com o centro em mm, a face e a rotação do Altium |
| Desenhos de montagem | [Top](../../montagem/Montagem_Top_V2_8.pdf) e [Bottom](../../montagem/Montagem_Bottom_V2_8.pdf) | Prontos |
| Especificação | [Fabricacao_PCBWay.md](../Fabricacao_PCBWay.md) | Preencher o pedido com esses parâmetros |

A segunda aba da lista de peças traz o que não é montado e o que é instalado depois: CM5, antena, plugue do J200 e jumpers.

## Conferência

| Verificação | Resultado |
| --- | --- |
| Furos redondos | 1.327, com diâmetro e metalização iguais aos do PcbDoc e posição igual a menos de 0,06 µm |
| Rasgos | 7 metalizados, iguais aos do PcbDoc: quatro do USB-C J102 e três do USB-A J1203 |
| Pick-and-place do Altium | 387 componentes, com posição, face, rotação e encapsulamento iguais aos do PcbDoc |
| Pick-and-place de envio | 353 componentes, os mesmos da lista de peças, 134 no Top e 219 no Bottom |

O centro do componente difere da origem em 19 peças: conectores, jumpers, SW1000 e U220. A versão de envio usa o centro. O arquivo original do Altium está em [referencia](referencia/PickPlace_Altium.txt).

## Pendências antes do pedido

1. **Gerbers.** No Altium: Tools » Polygon Pours » Repour All, DRC com zero violações, salvar e só então exportar. São seis camadas de cobre, duas de máscara, duas de pasta, duas de serigrafia e o contorno.
2. **Furação em arquivos separados.** `CM5_RP2040_MZM_12V-RoundHoles.TXT` traz os furos metalizados e os não metalizados no mesmo arquivo. Os não metalizados são as ferramentas T11, T12 e T13. Exportar de novo com a opção de separar os dois tipos evita erro na fábrica.
3. **Aceite da PCBWay** por escrito para o empilhamento, a impedância, o ENIG, as 32 vias preenchidas e as pontes de máscara de 0,10 mm.
