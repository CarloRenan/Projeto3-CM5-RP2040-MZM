# Fechamento no Altium Designer · V2.1 / PCB V2.8

**Montagem E20.** O [relatório arquivado](../../../hardware/verificacao/v2.1/DRC_Altium_V2_8.html) registra zero violações e zero avisos em 26/12/2026 às 20h50min20s. A [conferência independente](../../../hardware/verificacao/v2.1/Verificacao_Independente_V2_1.md) identifica a gravação do PcbDoc às 20h59. Os horários são os dos documentos de origem. Para vincular um DRC à gravação final, guardar o arquivo verificado e o relatório da mesma execução. Não houve nova execução nesta revisão documental.

## 1. Preparar a revisão e conferir o cobre

1. Usar uma cópia integral da [pasta Altium](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/tree/0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd/hardware/altium), incluindo Templates. Abrir [CM5_RP2040_MZM_12V_PT.PrjPcb](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/blob/0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd/hardware/altium/CM5_RP2040_MZM_12V_PT.PrjPcb), o [PcbDoc](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/blob/0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd/hardware/altium/CM5_RP2040_MZM_12V.PcbDoc) e as 18 folhas, da hierarquia às telas. A [prévia de enquadramento](Previa_Enquadramento_Esquematicos.pdf) é uma leitura independente dos SchDoc. Símbolos, campos e fontes podem diferir da saída nativa.
2. Conferir origem inferior esquerda em vista Top, contorno de 145 × 105 mm e centros de H5 e H8 em (27,30 / 91,50) e (60,30 / 43,50) mm. Comparar as duas faces com o [mapa de fixação](Mapa_Ferragem_V2_8.png).
3. Conferir as seis camadas em Layer Stack Manager, com planos GND em L2 e L5. Preservar os recortes Livre_… e Sob_L200. Somente em cópia de trabalho autorizada para revalidação, executar Repour All e comparar as [50 zonas](../../../hardware/verificacao/v2.1/Zonas_de_cobre.csv) e os [74 recortes de folga](../../../hardware/verificacao/v2.1/Recortes_das_zonas.csv) com a exportação. As regras InPolygon por si sós foram insuficientes na revisão anterior da montagem.
4. Verificar a janela da antena sem cobre em L1 a L6, a continuidade das 746 vias de GND nos planos, a separação dos pares e a vizinhança do fotodiodo. Conferir [vias](../../../hardware/verificacao/v2.1/Todas_as_vias.csv) e [pares diferenciais](../../../hardware/verificacao/v2.1/Pares_diferenciais.csv).

## 2. Executar DRC Online e Batch

Revisar os escopos, prioridades e verificações habilitadas. A [lista](../../../hardware/verificacao/v2.1/Regras_Altium.csv) contém 95 regras. As quatro inativas são AssemblyTestPointUsage, FabricationTestPointUsage, Zonas_parafusos e Zonas_faces. Documentar as exceções. Rodar o lote completo na cópia, analisar as ocorrências em PCB Rules And Violations e guardar o HTML, o DRC textual e as opções do lote. Medir também as folgas dos recortes e revisar o resultado no cobre exportado.

## 3. Validar o projeto e conferir a correspondência

Revisar Error Reporting, Connection Matrix e diretivas No ERC. Executar **Project → Validate PCB Project**. Arquivar as mensagens e a justificativa das exceções. Examinar diferenças entre esquemas e placa sem aplicar ECO. Confrontar os [1.338 pinos](../../../hardware/verificacao/v2.1/Pinos_esquema_e_placa.csv) de 379 referências, 236 redes e 146 pinos NC. O arquivo de correspondência não comprova aprovação no ERC nativo.

## 4. Conferir os Gerbers e o contorno

Comparar a exportação da mesma revisão com a [especificação](../../../hardware/fabricacao/Fabricacao_PCBWay.md) e o [índice de fabricação](../../../hardware/fabricacao/PCBWay_V2_8/LEIA-ME.md). Usar a mesma origem, escala 1:1 e orientação nas seis camadas. Conferir o contorno, as máscaras, a pasta, a serigrafia e os desenhos de furação no visualizador CAM.

## 5. Furação e montagem

Conferir 1.317 furos redondos metalizados, sete rasgos metalizados e dez furos sem metalização. Cruzar as [32 vias com preenchimento](../../../hardware/fabricacao/VIPPO.csv) e as [pontes de máscara](../../../hardware/fabricacao/Mask_webs.csv) com o aceite da fábrica. Conferir os centros das 353 posições de montagem. Verificar a pasta de SH500, C509, U200, JP1201, dos pontos de teste e dos fiduciais.

## 6. Registrar o SHA-256

Na pasta do projeto, usar `Get-FileHash -Algorithm SHA256 CM5_RP2040_MZM_12V.PcbDoc` no PowerShell. A cópia consultada tem SHA-256 `0eb669e5b12e042dafcfd9733a8dd2f41ebc7f7fd950384ac529def523545026`. Registrar a versão do Altium, os horários, o hash do arquivo usado em cada verificação e os resultados do DRC e do ERC. Se o arquivo mudar, identificar a nova revisão e repetir as verificações correspondentes.
