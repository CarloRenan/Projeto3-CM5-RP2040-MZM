# Histórico de alterações

## V2.1 — 26 de dezembro de 2026

Acrescenta três opções de tela à placa V2.0. A V2.1 corresponde à revisão de projeto V2.8. O nome interno da montagem aprovada é E20.

### Placa e layout

- Contorno de 135 × 100 mm para **145 × 105 mm**, com a mesma espessura de 1,6 mm.
- De quatro para **seis camadas**: L2 e L5 são planos de GND. L1, L3, L4 e L6 levam sinais, alimentação e GND.
- **Zonas de cobre:** são 43 de alimentação, em L1, L3, L4 e L6, e o GND preenche as seis camadas. O cobre ocupa 85,2% do Top e 86,5% do Bottom.
- 74 recortes afastam as zonas dos furos não metalizados, dos fiduciais, dos pares diferenciais e das redes do fotodiodo. As folgas estão em `hardware/verificacao/v2.1/Verificacao_Independente_V2_1.md`.
- Referências de 299 para **387** e componentes montados de 274 para **353** (134 no Top e 219 no Bottom). As redes com ligação passaram de 167 para **236**.
- **1.198 vias**, todas de 0,30/0,60 mm, das quais 746 de GND. Na V2.0 eram 908 e 450. As vias que exigem preenchimento (VIPPO) caíram de 60 para 32.
- O CM5 e a maior parte das peças da V2.0 andaram 10 mm em X. A janela sem cobre da antena agora vai de X 32,3 a 47,3 mm e de Y 38,8 a 46,8 mm, nas seis camadas.
- Três fiduciais por face e marca de polaridade em 111 peças.
- Identificação das duas faces reduzida a "CM5 / RP2040 / MZM-IQ". Na face superior, ela fica junto aos logotipos, como na V2.0. O número da revisão não aparece mais na serigrafia.
- Os circuitos da V2.0 mantêm as mesmas ligações: dos componentes comuns às duas versões, só mudaram 41 pinos do CM5 que estavam sem uso e agora atendem às telas.

### Telas

- **Opção A, SPI:** J1200, de 14 vias, para telas com ILI9486 e toque XPT2046. JP1200 escolhe entre 3,3 V e 5 V, e JP1201, aberto de fábrica, liga a leitura do LCD.
- **Opção B, DSI:** J1201, FFC de 22 vias com passo de 0,5 mm, ligado à porta MIPI0 do CM5, com 5 V para o painel em J1206.
- **Opção C, HDMI:** J1202, micro-HDMI tipo D, ligado à HDMI1 pelo TPD12S016 (U1205), com o USB-A J1203 para o toque.
- JP1202 habilita B ou C. As chaves TPS2553 (U1200, U1202 e U1203) limitam a corrente de cada opção e avisam falha pelo GPIO21.
- J1204 (I²C, na ordem do Qwiic) substitui J103, e J1205 leva reset e interrupção do toque capacitivo.
- Configurações do Raspberry Pi OS para as três opções em `software/raspberry_pi_os`.

### Esquemáticos

- Nova folha 18_Telas. O carimbo das 18 folhas indica V2.1, PCB V2.8 e 26/12/2026, com a identificação "CM5 / RP2040 / MZM-IQ".
- Saíram os textos explicativos das folhas 02, 06, 07, 08 e 18. As ligações são as mesmas: 379 componentes e 1.338 pinos.

### Componentes

- Banco de 5 V só com capacitores cerâmicos: C114 (antes de polímero) e C116, de 100 µF, e C110 e C111, de 47 µF e 10 V.
- C213, na saída de −11 V, passou de 10 µF cerâmico para 4,7 µF de tântalo, com o positivo em GND. C501 passou de 100 nF para 1 µF.
- Cinco códigos de compra trocados por equivalentes no mesmo encapsulamento, em sete posições:

| Posição | Antes | Agora |
| --- | --- | --- |
| F100 | 1206L050/24YR | 1206L050/24WR |
| C504 | C1206C104J5GACTU | CC1206JKNPO9BN104 |
| U1101 e U1102 | LM339BDR | LM339BIDR |
| D100 e D300 | SS14-13-F | SS14-E3/61T |
| Y400 | SIT8008AC-72-33S-7.680000 | SIT8008BC-72-33S-7.680000 |

### Verificação e fabricação

- DRC nativo do Altium em 26/12/2026, às 20:50, com as zonas preenchidas: 95 regras, 0 violações e 0 avisos.
- Conferência independente do PcbDoc e dos Gerbers com 0 folgas abaixo da regra, 0 curtos, 0 redes abertas e 0 divergências entre esquemático e placa.
- Gerbers X2, furação NC Drill e pick-and-place exportados do Altium em 26/12/2026, às 20:56, e conferidos com o PcbDoc.
- BOM de montagem no formato da PCBWay, com os 353 componentes e as duas barras do Pico, e especificação com o empilhamento de seis camadas.

### Documentação

- Desenho da placa feito no Altium Draftsman (`docs/relatorios/PDF/DWF.pdf`), vistas 3D da placa e imagens das seis camadas de cobre.
- Os cinco relatórios, em Word e PDF, a apresentação e a planilha de componentes descrevem a V2.1 e foram revisados em 27/12/2026. O [índice](docs/relatorios/README.md) reúne os arquivos.

### Simulações (27/12/2026)

- Os 15 casos da V2.0 foram executados de novo com C501 de 1 µF e C213 de 4,7 µF. Os resultados não mudaram.
- Quatro casos novos: partida, degrau de carga e desligamento da saída de −11 V (16), ganho de malha do conversor de 5 V com as telas (17), tensão no CM5 nos seis modos de tela (18) e conversor de 5 V ciclo a ciclo (19).
- Na simulação, a saída de −11 V parte sem inverter C213, desde que F201 esteja íntegro. A tensão no CM5 fica entre 4,801 V e 5,245 V, e a margem de fase do conversor, entre 42,7° e 49,4°.
- R204 de 39 kΩ e C208 de 4,7 nF aparecem como ajuste possível da compensação. A lista de materiais continua com 15,8 kΩ e 2,7 nF.
- A ondulação do caso 13 foi corrigida de 14,8 mVpp para 7,6 mVpp. O valor antigo incluía o resto da oscilação do filtro LC.

## V2.0 — 13 de dezembro de 2026

Atualização completa da placa V1.1. A V2.0 corresponde à revisão de projeto V2.7, gravada na serigrafia da face inferior.

### Esquemáticos em português (19/12/2026)

- As 17 folhas foram traduzidas e renomeadas, e o projeto passou a ser `CM5_RP2040_MZM_12V_PT.PrjPcb`, com novos modelos de folha A2 e A3. O circuito não mudou: os 291 componentes e os 1.069 pinos estão nas mesmas 167 redes do PcbDoc, com os mesmos nomes. O PcbDoc, as bibliotecas e o BomDoc são os mesmos arquivos.
- A folha Notes, que só tinha o carimbo, virou o diagrama de blocos. Os carimbos passaram a indicar V2.0 (antes V1.4), e 275 componentes ganharam o parâmetro `ValorEsquema`, que mostra o valor no desenho. A coluna de folhas da BOM e da tabela de conectividade usa os nomes novos.
- Nomes antigos e novos: Top_Level → 01_Hierarquia; Notes → 02_Diagrama_de_Blocos; Power_Input_5V → 03_Entrada_12V_e_Fonte_5V; Power_Neg15 → 04_Fonte_Simétrica_15V; Power_Analog → 05_Fontes_Analógicas; CM5_GPIO → 06_CM5_GPIO_e_Alimentação; CM5_HighSpeed → 07_CM5_Alta_Velocidade; CM5_Boot_USB → 08_CM5_Partida_e_USB; MCU_RP2040 → 09_Controle_RP2040; ADC → 10_Aquisição_ADC; TIA → 11_Fotodetector_e_TIA; DAC_Reference → 12_DAC_e_Referência; Bias_I, Bias_Q e Bias_PHI → 13_Polarização_I, 14_Polarização_Q e 15_Polarização_de_Fase; Safety_Window → 16_Janela_de_Tensão; Safety_Watchdog → 17_Supervisão_dos_Relés.

### Placa e layout

- Contorno de 120 × 90 mm para **135 × 100 mm**, com as mesmas quatro camadas (Top, GND L2, GND L3 e Bottom) e 1,6 mm de espessura.
- Componentes de 227 para **299** (131 no Top e 168 no Bottom) e redes de 122 para **169**.
- Todas as **908 vias** usam furo de 0,30 mm e anel de 0,60 mm. Na V1.1 eram 3.083 vias de quatro tamanhos. A rede GND tem 450 vias, distribuídas para que cada pad SMD de GND fique a no máximo 0,87 mm de uma via.
- Janela sem cobre nas quatro camadas sob a antena do CM5 (X 22,3–37,3 mm, Y 38,8–46,8 mm), conferida pelo mapeamento do layout do módulo.
- Áreas livres de Ø 6 mm nas duas faces em torno dos furos H5–H8 do CM5, gravadas como keepout no PcbDoc.
- Quadros de serigrafia identificando cada circuito, e logotipos EMBRAPII e VIRTUS CC na face superior.
- Identificação da face superior reduzida a "CM5 / RP2040 / MZM-IQ" e colocada junto aos logotipos. A face inferior mantém "CM5 / RP2040 / MZM-IQ - 12 VCC - V2.7". Essa foi a única mudança visível do PcbDoc salvo às 10:25; cobre, vias, pads, redes e posições de componentes não mudaram.

### Alimentação

- Entrada única de **12 V** no borne J200 (antes 15 V), com fusível T3 A, proteção contra inversão por P-MOSFET (AO4407A) e TVS de 13 V.
- O TMR 3-1223 substitui o TMR 3-1213 e gera ±15 V internos a partir dos 12 V.
- Reguladores LM317/LM337 em SOT-223 para ±11 V, LT1763 para 5 V analógicos e novo LDO de 3,3 V para os periféricos (PER_3V3). Os ramos são separados por resistores de 0 Ω, e há um ferrite na entrada analógica.
- Indutor do buck de 3,3 µH para 6,8 µH, com o +5V_SYS nominal mantido em 5,07 V.
- LEDs indicadores de +5V_SYS, +11VA, −11VA e AVDD5.
- Capacitor de polímero de 100 µF no +5V_SYS junto à entrada de 5 V do CM5.
- Ventilador alimentado por um ramo próprio (FAN_5V), com fusível PTC de 0,5 A e diodo Schottky.

### Fotodetecção e aquisição

- Entrada do fotodiodo por **SMA** (J500), no lugar do U.FL.
- Ganho do TIA selecionável em **JP500**: 47 kΩ/470 pF, 220 kΩ/100 pF ou 1 MΩ/22 pF, todos com corte próximo de 7,2 kHz.
- Resistor de entrada R506 de 10 kΩ para 1 kΩ, e C510 de 15 pF como filtro de RF na entrada. C510 é montado.
- Blindagem SH500 (Laird BMI-S-201-F) prevista no layout e não montada.
- O cristal do ADS1256 foi trocado por um oscilador de 7,68 MHz (SiT8008), e o ADC e o DAC passam a ser alimentados por PER_3V3.

### Saídas de BIAS e relés

- Ganho dos drivers de 6,34 para **6,04** (60,4 kΩ / 10 kΩ): faixa nominal de ±7,55 V para o DAC entre 0 e 2,5 V.
- Capacitores de 3,3 nF C0G na realimentação, com polo próximo de 800 Hz, e saída de 22 Ω com 47 nF C0G (antes 220 Ω com 1 µF).
- O segundo contato de K700, K800 e K900 forma uma cadeia que informa ao RP2040 se os três relés fecharam (RELAYS_CLOSED_N).

### Supervisão e segurança

- Trava de falha com flip-flop SN74LVC1G74 (U1002). Depois que a condição de falha desaparece, a saída só volta a ser liberada por um novo pulso de armamento do RP2040 (MCU_ARM).
- Watchdogs reajustados (330 kΩ com 3,3 µF, com diodos de descarga) e filtros de 10 nF nos divisores da janela de tensão e da supervisão das fontes.
- LED vermelho de falha (D1002) e LED verde de saída habilitada (D1003).
- A chave de armamento SW1000 passa a usar conector JST PH de duas vias.

### CM5 e RP2040

- Ponte SWD com dupla alimentação (TXS0102, U303) e transistor de RUN (Q300): o CM5 pode programar e reiniciar o Pico.
- UART de depuração do CM5 em J105 e SWD do Pico em J301.
- Buffers SN74LVC125A com Ioff (U304–U306) separam os barramentos SPI do ADC e do DAC e isolam os domínios de 3,3 V.
- USB-C GCT USB4105-GF-A, I²C em JST SH (J103) e ventilador em JST XH (J104) com proteção própria.
- Wi-Fi por antena externa no U.FL do CM5 (kit SC0480, `dtparam=ant2`).

### Fabricação e verificação

- Especificação para a PCBWay: ENIG, 60 posições de VIPPO, pontes de máscara de 0,10 mm, furação mínima de 0,30 mm.
- Variante de montagem "Not Fitted" com SH500 e os 16 pontos de teste.
- DRC nativo do Altium com 0 violações e conferência independente com 0 violações de folga e 0 redes abertas.
- Desenho de fabricação e montagem (`DWF.pdf`) gerado no Altium Draftsman a partir do PcbDoc final, com as vistas das duas faces, o empilhamento, a tabela de furos (1.013) e a BOM.
- Modelos de folha VIRTUS CC do pacote da V2.7 (A3, horizontal e hierarquia) incluídos em `hardware/altium/Templates`.
- Links dos documentos de fabricação e verificação ajustados para a estrutura do repositório.
- Pacote de envio para a PCBWay (`hardware/fabricacao/PCBWay_V2_7`): Gerbers X2 exportados do Altium e conferidos contra o PcbDoc (contorno, 1.013 furos, máscara, pasta e serigrafia), BOM de montagem com os 274 componentes da variante e as saídas originais guardadas como referência.
- Pick-and-place do Altium conferido contra o PcbDoc (299 componentes, mesma posição, face e rotação) e versão de envio para a PCBWay com os 274 componentes da BOM, em mm.
- Furação NC Drill (Excellon) do Altium incluída no pacote da PCBWay e no zip de envio: furos metalizados, fendas do USB-C e furos não metalizados, com o relatório de ferramentas (`.DRR`) e os pares de camadas (`.LDP`). Os 1.013 furos conferem com o relatório, com os Gerbers de furação e com a lista de vias do Altium. A rota da borda e o `.DRL` binário ficaram só como referência.
- Guia narrado em vídeo da V2.0 (12 min 45 s) em `media/`, com legendas e capítulos.
- Aula narrada sobre a teoria do MZM e o projeto da placa (26 min 18 s) em `media/`, com legendas e capítulos.

### Documentação, apresentação e simulações

- Os cinco relatórios foram reescritos para a V2.0, em DOCX e PDF, seguindo a ABNT: relatório principal, conexões (um painel por conector, com a peça de acoplamento), pinagem (coordenadas do pino 1 de cada interface e vista inferior de U400 e U600), roteiro de ensaios de bancada (E01 a E21) e simulações.
- Nova apresentação de 22 slides, com notas de fala, construída sobre as vistas 3D, as camadas de cobre e os diagramas da V2.0.
- Planilha de componentes e datasheets em `docs/relatorios/` (XLSX): os 120 itens da BOM da PCBWay, cada um com especificação, fabricante, código, datasheet usado e link, e uma segunda aba com os 11 itens comprados à parte (CM5, antena, fonte, fotodiodo, fixação e outros).
- Vistas 3D das duas faces e em perspectiva recapturadas com a serigrafia final. Os relatórios, a apresentação e as figuras derivadas (mapa de conectores, pontos de teste e painéis de conexão) foram refeitos com elas.
- As simulações passam a usar os valores da V2.0: 15 casos para LTspice e ngspice, incluindo o novo caso 15 (trava de falha e novo armamento). Os netlists são gerados a partir dos valores da placa, os desenhos `.asc` são gerados dos netlists e conferidos contra eles, e a pasta traz os resultados em CSV, os gráficos e os scripts que refazem tudo.
- Pontos de atenção registrados no README e no relatório principal: ordem de J103 inversa à do Qwiic, altura de C114 na face inferior e limite de corrente do OPA197 com cargas de 50 Ω.

## R6 — atualização de 17 de outubro de 2026

- Correção dos escopos das duas regras HoleSize para os oito furos mecânicos de 2,7 mm e 3,2 mm.
- Preservação da furação menor do USB-C na regra geral.
- Preservação binária de todos os fluxos do PcbDoc exceto Rules6/Data.
- Atualização dos dois relatórios com os três autores e fontes das imagens autorais.
- Substituição da fotografia de referência por um esquema próprio, mantendo a citação de Lobo (2024).
- Organização do projeto nativo, circuitos, documentos, recursos 3D e vídeo.

## R6 — revisão de 15 de outubro de 2026

O histórico técnico do pacote registra a restauração da estrutura da PcbLib, ajustes dos planos de GND, máscara das vias, regras de máscara dos componentes de passo fino e afastamento da serigrafia de J200.
