# Controlador de polarização MZM com CM5 e RP2040

**Projeto 3 · Versão V2.1 · UFCG — Departamento de Engenharia Elétrica**

Placa-base com Raspberry Pi Compute Module 5 (CM5) e Raspberry Pi Pico (RP2040) para aquisição do sinal de um fotodiodo, supervisão e geração de três tensões de polarização (**I, Q e PHI**) destinadas a um modulador Mach–Zehnder (MZM).

A V2.1 acrescenta à V2.0 três opções de tela: SPI, DSI e HDMI. A placa tem contorno retangular de **145 × 105 mm**, seis camadas de cobre, montagem nas duas faces e **entrada única de 12 V** no borne J200. Ela corresponde à revisão de projeto **V2.8**. Na serigrafia das duas faces, a identificação é só "CM5 / RP2040 / MZM-IQ", sem o número da revisão.

![Vista 3D da placa V2.1 montada](docs/imagens/placa_v2_1/Placa_V2_1_3D_Perspectiva.png)

| Face superior | Face inferior |
| --- | --- |
| ![Face superior em 3D](docs/imagens/placa_v2_1/Placa_V2_1_3D_Top.png) | ![Face inferior em 3D](docs/imagens/placa_v2_1/Placa_V2_1_3D_Bottom.png) |

## O que mudou da V2.0 para a V2.1

- **Telas:** a opção A usa SPI0, com toque resistivo XPT2046, em J1200. A opção B usa DSI, por cabo FFC de 22 vias, em J1201. A opção C usa HDMI, no micro-HDMI J1202, com o USB-A J1203 para o toque. O jumper JP1202 habilita B ou C, uma de cada vez.
- **Proteção das telas:** cada opção tem uma chave TPS2553 que limita a corrente de 5 V, e as três avisam falha ao CM5 pelo GPIO21. A HDMI passa pelo TPD12S016. As linhas da tela SPI, do I²C e do USB têm diodos contra descargas eletrostáticas.
- **I²C externo:** J1204, na ordem de pinos do Qwiic, substitui o J103 da V2.0. J1205 leva o reset e a interrupção do toque capacitivo.
- **Camadas:** de quatro para seis. L2 e L5 são planos de GND sem trilhas. L3 e L4 levam GND, alimentação e sinais.
- **Zonas de cobre:** a alimentação usa 43 zonas em quatro camadas, e o GND preenche também as duas faces. O cobre ocupa 85,2% da face superior e 86,5% da inferior.
- **Vias:** 1.198, das quais 746 de GND (eram 908 e 450). As vias que exigem preenchimento caíram de 60 para 32.
- **Capacitores:** C114 deixou de ser de polímero e, com o novo C116, forma um banco cerâmico de 5 V. C213 passou a tântalo de 4,7 µF, e C501, a 1 µF.
- **Circuitos da V2.0:** nenhuma ligação mudou. As telas usam 41 pinos do CM5 que estavam livres.

O histórico completo está no [CHANGELOG](CHANGELOG.md).

## Documentação técnica

| Assunto | Arquivo |
| --- | --- |
| Desenhos de montagem e pinagem dos conectores | [Face superior](hardware/montagem/Montagem_Top_V2_8.pdf) e [face inferior](hardware/montagem/Montagem_Bottom_V2_8.pdf) |
| Mapa dos circuitos na placa | [PDF](hardware/montagem/Mapa_Blocos_V2_8.pdf) |
| Uso das três telas no Raspberry Pi OS | [Guia](software/raspberry_pi_os/LEIA-ME.md) |
| Limites de corrente das telas e do conversor de 5 V | [Nota técnica](docs/notas_tecnicas/Potencia_e_limites.md) |
| Ensaio do barramento de 5 V e do USB | [Plano](docs/notas_tecnicas/Plano_de_ensaio_5V.md) |
| Vistas 3D da placa e as seis camadas de cobre | [Imagens](docs/imagens/placa_v2_1) |
| Desenho da placa: vistas, camadas, empilhamento e furos | [PDF](docs/relatorios/PDF/DWF.pdf) |

Os relatórios e a apresentação ainda são os da V2.0 e continuam na [branch V2.0](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/tree/V2.0/docs/relatorios). Eles descrevem a placa sem as telas.

## Arquivos da placa

- **Projeto Altium:** [`hardware/altium/CM5_RP2040_MZM_12V_PT.PrjPcb`](hardware/altium/CM5_RP2040_MZM_12V_PT.PrjPcb)
- **Layout da PCB:** [`hardware/altium/CM5_RP2040_MZM_12V.PcbDoc`](hardware/altium/CM5_RP2040_MZM_12V.PcbDoc)
- **Bibliotecas:** [`CM5_Projeto_R6.PcbLib`](hardware/altium/CM5_Projeto_R6.PcbLib), [`Telas_V28.PcbLib`](hardware/altium/Telas_V28.PcbLib), [`V13_ECO.PcbLib`](hardware/altium/V13_ECO.PcbLib) e [`V16_Diodos.PcbLib`](hardware/altium/V16_Diodos.PcbLib)
- **Esquemáticos (18 folhas), BOM e conectividade:** [hardware/altium](hardware/altium)
- **Montagem (coordenadas, polaridade, conectores, fixação do CM5):** [hardware/montagem](hardware/montagem)
- **Fabricação (Gerbers, furação, vias preenchidas, pontes de máscara):** [hardware/fabricacao](hardware/fabricacao), com o [pacote para a PCBWay](hardware/fabricacao/PCBWay_V2_8/LEIA-ME.md)
- **Verificação da V2.1 (DRC do Altium e conferências):** [hardware/verificacao/v2.1](hardware/verificacao/v2.1)
- **Modelos STEP:** [hardware/modelos_3d](hardware/modelos_3d)
- **Simulações:** os 15 casos da V2.0 estão em [simulacoes](simulacoes), com uma nota sobre os dois capacitores que mudaram

## Autores

Carlos Renan Correia Fidelis · Carlos Elias Fialho de Lima · Pablo Daniel Nascimento Vieira

Universidade Federal de Campina Grande · Engenharia Elétrica · 2026.
