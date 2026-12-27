# Especificação para cotação e fabricação · CM5 V2.8

**CM5_RP2040_MZM_12V** · placa de 145 × 105 mm · seis camadas · montagem nas duas faces

Os arquivos de envio ficam em [PCBWay_V2_8](PCBWay_V2_8/LEIA-ME.md). Antes do pedido, a fábrica precisa confirmar por escrito o empilhamento, as impedâncias, o ENIG, as vias preenchidas e as pontes de máscara.

## Placa e acabamento

| Parâmetro | Especificação |
| --- | --- |
| Material | FR-4, seis camadas, espessura nominal de 1,60 mm |
| Cobre | 35 µm acabado (1 oz) em cada camada |
| Acabamento | **ENIG**, pelo passo de 0,4 mm de J100, J101 e J1202 e pela planicidade das ilhas com via preenchida |
| Máscara | Verde nas duas faces. Ponte mínima nominal de 0,10 mm |
| Serigrafia | Branca nas duas faces |
| Trilha e espaço entre redes | Mínimos de 0,160 mm e 0,150 mm |
| Vias | 1.198 passantes, furo de 0,30 mm e ilha de 0,60 mm |
| Vias preenchidas | 32 posições, IPC-4761 tipo VII: resina, planarização e cobre nas duas faces |
| Referencial | X para a direita e Y para cima, origem no canto inferior esquerdo em vista Top, cotas em mm |

### Empilhamento proposto

| Do Top para o Bottom | Função | Espessura |
| --- | --- | ---: |
| L1 · Top | Componentes, sinais, alimentação e GND | 0,035 mm |
| Dielétrico L1–L2 | | 0,150 mm |
| L2 | Plano de GND | 0,035 mm |
| Dielétrico L2–L3 | | 0,180 mm |
| L3 | GND, alimentação e sinais | 0,035 mm |
| Dielétrico L3–L4 | | 0,730 mm |
| L4 | GND, sinais e alimentação | 0,035 mm |
| Dielétrico L4–L5 | | 0,180 mm |
| L5 | Plano de GND | 0,035 mm |
| Dielétrico L5–L6 | | 0,150 mm |
| L6 · Bottom | Componentes, sinais, alimentação e GND | 0,035 mm |
| **Soma nominal** | | **1,600 mm** |

### Pares diferenciais

| Interface e camada | Trilha / separação | Alvo |
| --- | --- | ---: |
| MIPI0 e HDMI1, L1 | 0,180 / 0,152 mm | 100 Ω |
| USB do CM5, L1 | 0,220 / 0,150 mm | 90 Ω |
| USB-C externo, L1 | 0,230 / 0,150 mm | 90 Ω |
| USB do J1203 e do CM5, L6 | 0,237 / 0,163 mm | 90 Ω |

Os valores vêm de um modelo bidimensional com Dk de 4,2 e sem a máscara ([tabela](Impedancia_calculada.csv)). A fábrica deve recalcular com os materiais reais e consultar os autores antes de mudar largura ou separação.

## Furação, vias e máscara

- São 1.334 furos: 1.324 metalizados, dos quais 1.198 são vias, e 10 não metalizados (H1 a H4 de Ø 3,2 mm, H5 a H8 de Ø 2,7 mm e dois pinos do USB-C de Ø 0,65 mm). [Furacao.json](Furacao.json)
- Há sete rasgos metalizados: três de 1,30 × 2,30 mm no USB-A J1203 e quatro no USB-C J102, dois de 0,60 × 1,70 mm e dois de 0,60 × 1,40 mm.
- As abas do J1203 (Molex 105057-0001) têm pouca folga nos rasgos. Conferir a dimensão acabada depois da metalização.
- As 32 vias a preencher estão em [VIPPO.csv](VIPPO.csv), por X, Y e rede. Doze delas ficam sob o pad térmico do U200. As outras 1.166 recebem só a máscara, nas duas faces.
- As pontes de máscara mais finas estão em [Mask_webs.csv](Mask_webs.csv).
- Nas camadas internas, as zonas de cobre ficam a 0,35 mm ou mais da borda dos dez furos não metalizados. O cobre mais próximo é a trilha CM5_3V3, em L4, a 0,225 mm do H6. A [PCBWay](https://www.pcbway.com/capabilities.html) pede 8 mil (0,20 mm) no processo normal de seis camadas.
- O cobre ocupa 85,2% de L1, 96,0% de L2, 92,3% de L3, 92,7% de L4, 96,0% de L5 e 86,5% de L6. As zonas ficam a 0,41 mm da borda da placa.
- A janela da antena do CM5, de X 32,30 a 47,30 mm e Y 38,80 a 46,80 mm, fica sem cobre nas seis camadas. O substrato permanece inteiro.

## Montagem

- São 353 componentes por placa, 134 no Top e 219 no Bottom, mais as duas barras de 20 pinos do Pico.
- SH500 e os 24 pontos de teste não são montados e não levam pasta. A ponte JP1201 fica aberta e também não leva pasta.
- O Pico (U300) é soldado sobre duas barras TSW-120-07-G-S, com o USB voltado para a borda superior.
- C213 é de tântalo e tem a faixa positiva na ilha 1, que é GND nesta placa.
- J1200, J1206 e JP1202 são de furo passante e ficam no Bottom.
- Há ilhas a menos de 3 mm da borda, com mínimo de 0,50 mm em J1202. O painel precisa de trilhos, sem pontes na frente de J102, J1201, J1202 e J1206. J102 avança 0,15 mm além da borda superior.
