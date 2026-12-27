# Relatório de engenharia · V2.1 / PCB V2.8

## 1. Fixação do CM5

Os quatro furos de Ø 2,70 mm se deslocaram 10 mm em X em relação à V2.0. Os centros ficam em X 27,30 e 60,30 mm, Y 43,50 e 91,50 mm. O [levantamento das duas faces](../../../hardware/montagem/Ferragem_CM5.csv) indica cobre a 3,1619 mm do centro, com 0,1619 mm de margem para o círculo de Ø 6 mm. Conferir o [desenho de referência](Mapa_Ferragem_V2_8.png) e validar as tolerâncias na montagem real.

### Peças reposicionadas

A [comparação das origens](Pecas_movidas.csv) mostra 297 designadores comuns com mudança de posição, rotação ou face, incluindo sete furos. O critério considera diferenças acima de 0,0001 mm ou 0,0001°. O centro de montagem usado no pick-and-place pode diferir da origem e das coordenadas do pino 1. A [comparação das listas](Comparacao_BOM.csv) separa 104 inclusões, a retirada de J103 e 12 alterações de quantidade, descrição, fabricante, código ou encapsulamento.

### Redes e interfaces

A [comparação dos pinos comuns](Conectividade_comparada.csv) identifica 41 contatos antes NC, 16 de J100 e 25 de J101. A contagem exclui os componentes adicionados e removidos. O [quadro dos conectores](../../../hardware/montagem/Conectores_e_seletores.csv) detalha os sinais das telas. A mudança de posição de uma peça, isoladamente, não permite deduzir a geometria da trilha. Para a V2.1 consultar as medidas dos [pares](../../../hardware/verificacao/v2.1/Pares_diferenciais.csv), com alvos de 100 Ω para MIPI e HDMI e 90 Ω para USB.

### Ferragens especificadas na BOM do sistema

A [BOM do sistema](../../../hardware/altium/BOM_Sistema.csv) especifica quatro espaçadores M2,5 × 0,45 de 4 mm, quatro parafusos superiores e quatro inferiores de comprimento útil de 3 mm. Conferir diâmetro de até 5 mm, engate, interferência nas duas faces e saída do cabo de antena.

## 2. Wi-Fi com antena externa

O kit SC0480 usa cabo U.FL. Manter a antena afastada da referência do ADC, de VDARK e do TIA. A janela de 15 × 8 mm permanece sem cobre nas seis camadas. A seleção da antena externa e o desempenho de rádio precisam ser confirmados no conjunto final.

## 3. Estêncil de SH500

SH500 permanece sem montagem. A [tabela da pasta](../../../hardware/montagem/Pasta_SH500.csv) registra as 16 aberturas suprimidas no Bottom. Preservar cobre, máscara e as duas aberturas de C509. C510 continua montado, com 15 pF em conjunto com R506 de 1 kΩ. Avaliar ruído no ganho de 1 MΩ. Os 24 pontos de teste e JP1201 ficam sem pasta.

## 4. Fabricação e verificações independentes

A [verificação independente arquivada](../../../hardware/verificacao/v2.1/Verificacao_Independente_V2_1.md) relata planos contínuos em L2 e L5, 1.198 vias e ausência de curtos e aberturas nas 236 redes. O [roteiro de validação](Fechamento_Altium.md) registra o alcance do DRC disponível e a diferença de horário para a gravação do layout. Esses registros não substituem a medição de impedância nem os ensaios térmicos.

## 5. Liberação

Permanecem em aberto a validação nativa da cópia final, o aceite escrito da [PCBWay](../../../hardware/fabricacao/PCBWay_V2_8/LEIA-ME.md#antes-do-pedido) e os [ensaios do barramento](../../notas_tecnicas/Plano_de_ensaio_5V.md). Para A+B, o cenário de 3,1935 A deixa apenas 6,5 mA até o teto de 3,20 A condicionado ao rendimento mínimo de 92%. Verificar também os perfis de tela, o toque, as falhas e a cadeia óptica. A revisão documental não autoriza fabricação.
