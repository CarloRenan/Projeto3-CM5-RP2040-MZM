# CM5 / RP2040 / MZM-IQ · V2.1 / PCB V2.8

**Montagem E20** · 18 folhas, seis camadas, 145 × 105 mm e componentes nas duas faces. J200 recebe 12 Vcc no pino 1 e GND no pino 2. A porta USB-C destina-se a dados e inicialização do CM5.

Para o projeto completo, consultar a [pasta Altium](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/tree/0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd/hardware/altium). No conjunto documental, começar pelo [relatório de engenharia](Fechamento_Engenharia.md) e pela [prévia dos esquemáticos](Previa_Enquadramento_Esquematicos.pdf).

## Antena externa nesta montagem

O item ANT_CM5 da BOM do sistema especifica o kit Raspberry Pi SC0480. Com o equipamento desligado, conferir encaixe do U.FL e folga para a curvatura do cabo. A seleção prevista no sistema é `dtparam=ant2`. Conferir a configuração usada na imagem do Raspberry Pi OS e validar a recepção no gabinete.

## Montagem de C510 e alterações na alimentação

C510 de 15 pF permanece instalado. C501 passa a 1 µF e C213 a 4,7 µF de tântalo. Conferir a polaridade de C213 no trilho negativo. No +5V_SYS, C110 e C111 são de 47 µF / 10 V e C114 e C116 de 100 µF / 10 V. O roteiro do [ensaio de 5 V](../../notas_tecnicas/Plano_de_ensaio_5V.md) contempla a partida do barramento e a carga do USB.

## Telas e seletores

Usar J1200 para SPI, J1201 e J1206 para DSI, J1202 e J1203 para HDMI com toque USB. A tela HDMI requer alimentação própria. JP1202 em 1–2 seleciona B e em 2–3 seleciona C. Nunca fechar as duas posições juntas. Selecionar VCC de A em JP1200 conforme o módulo e manter JP1201 aberto. J1204 segue a ordem GND, DISP_3V3, SDA e SCL. Consultar o [guia do sistema](../../../software/raspberry_pi_os/LEIA-ME.md).

## Arquivos de referência

- [Fechamento no Altium](Fechamento_Altium.md) e [verificação independente](../../../hardware/verificacao/v2.1/Verificacao_Independente_V2_1.md)
- [Fixação do CM5](Mapa_Ferragem_V2_8.png) e [24 pontos de teste](Pontos_de_teste_24.csv) e [distâncias dos oito pontos das telas](../../../hardware/montagem/Pontos_de_teste.csv)
- [Índice da documentação](../README.md) e [histórico da revisão](../../REVISAO_DOCUMENTAL_V2_1.md)
