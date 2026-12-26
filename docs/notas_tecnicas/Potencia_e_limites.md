# Limites de corrente das telas e do conversor de 5 V

Valores de projeto da V2.1, ainda sem medição. Servem para escolher a tela e preparar o [ensaio de 5 V](Plano_de_ensaio_5V.md).

## Corrente de cada opção

| Opção | Uso contínuo previsto | Resistor da chave | Limite da chave: mínimo, típico e máximo |
| --- | ---: | --- | ---: |
| A, tela SPI e I²C externo | 300 mA | R1214, 66,5 kΩ | 351, 397 e 449 mA |
| B, tela DSI | 640 mA | R1219, 32,4 kΩ | 729, 801 e 882 mA |
| C, toque USB da tela HDMI | 500 mA | R1220, 43,2 kΩ | 544, 605 e 673 mA |

- Os limites das chaves vêm das equações da [ficha do TPS2553](https://www.ti.com/lit/ds/symlink/tps2553.pdf) com resistores de 1%. [Tabela](Limites_TPS2553.csv)
- Os 640 mA da opção B partem dos cerca de 3 W que a [Raspberry Pi informa](https://www.raspberrypi.com/news/create-your-own-cyberdeck/) para a Touch Display 2 com brilho máximo, a 4,75 V. A corrente de partida não é informada.
- A tela HDMI precisa de fonte própria. J1202 fornece só os 5 V de sinalização, com 55 mA reservados.
- A pode trabalhar junto com B ou com C. JP1202 habilita B ou C, uma de cada vez.

## Consumo dos circuitos em 5 V

| Carga | Reserva |
| --- | ---: |
| CM5 e o que ele alimenta | 1.750 mA |
| Ventilador em J104 | 250 mA |
| Pico e lógica de 3,3 V dele | 150 mA |
| Três relés | 75 mA |
| Watchdog, comparadores, LED e divisor do conversor | 25 mA |
| **Total sem telas** | **2.250 mA** |

A [ficha do CM5](https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-8-cm5-datasheet.pdf) informa valores típicos de 400 mA em repouso e 900 mA em operação, sem periféricos. Os 1.750 mA são uma reserva do projeto, e não um máximo do módulo. A lista completa está em [Cargas_por_trilho.csv](Cargas_por_trilho.csv).

## Limite por modo

O teto adotado na saída do conversor U200 é de **3,20 A** com rendimento de 92% ou mais e de **2,50 A** com rendimento entre 90% e 92%.

| Modo | Total com a reserva de 2,25 A | Máximo sem as telas, a 92% | Máximo sem as telas, a 90% |
| --- | ---: | ---: | ---: |
| Sem tela | 2,254 A | 3,197 A | 2,497 A |
| A | 2,554 A | 2,897 A | 2,197 A |
| B | 2,894 A | 2,557 A | 1,857 A |
| C | 2,809 A | 2,642 A | 1,942 A |
| A + B | 3,194 A | 2,257 A | 1,557 A |
| A + C | 3,109 A | 2,342 A | 1,642 A |

- **Nada na placa impõe o teto de 3,20 A.** As chaves limitam cada tela, e não a soma.
- A + B fica a 6,5 mA do teto. Se o CM5 passar de 1,75 A, o limite é ultrapassado.
- Na entrada de 12 V, A + B pede cerca de 1,84 A. O fusível F200 é de 3 A.

As tabelas completas são [Limites_por_modo.csv](Limites_por_modo.csv) e [Potencia.csv](Potencia.csv).

## De onde vem o teto

A temperatura da junção do U200 foi estimada por:

Tj = 40 °C + 3 °C + θJA × 5,14 V × I × (1/η − 1)

São 40 °C de ar dentro do gabinete, 3 °C de aquecimento pelos componentes vizinhos, θJA de 50 °C/W e toda a perda atribuída ao U200. Com 3,20 A e 92%, a junção chega a 114,5 °C. O limite de operação do AP64501 é de 125 °C.

A [ficha do AP64501](https://www.diodes.com/datasheet/download/AP64501.pdf) informa 45 °C/W em uma placa de quatro camadas com cobre de 2 oz. Um [modelo térmico simplificado](Modelo_termico_U200.csv) desta placa, com 35 µm de cobre, deu de 23 a 49 °C/W conforme a ventilação, e o projeto adotou 50 °C/W. O modelo usou um contorno 10 mm mais curto que o da placa final.

## O que medir

1. A corrente na saída do U200 em cada modo, incluindo a partida, e a tensão nos contatos do CM5, que não pode cair abaixo de 4,75 V.
2. O rendimento do U200, com a corrente de F220 e de FB210 medida em separado.
3. A temperatura do U200 e da face inferior, no gabinete, até estabilizar.

Os resultados entram em [Ensaio_U200.csv](Ensaio_U200.csv). Se o rendimento ficar abaixo de 90% ou o ar do gabinete passar de 40 °C, o teto precisa ser recalculado.
