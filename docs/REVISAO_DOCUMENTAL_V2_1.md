# Revisão documental · Projeto 3 · V2.1

Esta edição preserva a estrutura dos relatórios, os formatos editáveis e as versões para leitura. O [índice geral](relatorios/README.md) reúne os documentos. A revisão foi feita em cópias separadas das duas versões. A atualização abrange somente a documentação em docs. Os arquivos de projeto eletrônico permanecem intactos.

## Origem e escopo

- A [V2.0](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/tree/0ebc53fc3fc2284351985c1b4090ccb5f42caccf) forneceu os modelos dos relatórios, da apresentação, da planilha e dos roteiros.
- A [V2.1](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/tree/0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd) forneceu os esquemas, a placa V2.8, a montagem E20, as imagens, tabelas e verificações de referência. O [comparativo](https://github.com/CarloRenan/Projeto3-CM5-RP2040-MZM/compare/0ebc53fc3fc2284351985c1b4090ccb5f42caccf..0162a58fd127c2ce3ab1d2c1dd1001f82caee8bd) abrange 209 arquivos.
- O SHA-256 calculado para o PcbDoc confere com a identificação nas tabelas de montagem. O valor é `0eb669e5b12e042dafcfd9733a8dd2f41ebc7f7fd950384ac529def523545026`.
- A pasta de relatórios da V2.1 consultada continha apenas o DWF. O desenho original foi preservado e ganhou um [índice das 18 folhas e lista completa de materiais](relatorios/PDF/Complemento_DWF_V2_1.pdf). O índice inclui referências sem montagem. Para encomendas vale a lista de montagem da PCBWay.

## O que mudou

| Item | V2.0 | V2.1 |
| --- | --- | --- |
| PCB | V2.7, 135 × 100 mm | V2.8, 145 × 105 mm |
| Cobre | 4 camadas | 6 camadas, L2 e L5 de GND |
| Esquemas | 17 folhas | 18 folhas, incluindo 18_Telas |
| Referências nos esquemáticos | 291 | 379, das quais 353 com montagem |
| Contatos e redes | 1.069 pinos em 167 redes | 1.338 pinos em 236 redes, 146 pinos NC |
| Vias | 908, das quais 450 de GND | 1.198, das quais 746 de GND |
| Vias com preenchimento | 60 | 32 |
| Pontos de teste | 16 | 24 |
| I²C externo | J103 | J1204 com a ordem de pinos Qwiic |
| Telas | Ausentes | SPI, DSI ou HDMI com toque USB. A pode acompanhar B ou C |

A [BOM comparada](relatorios/apoio/Comparacao_BOM.csv) detalha as 89 inclusões, as 12 alterações e a retirada de J103. As inclusões são as 88 referências da folha 18 e C116. Os 16 pontos de teste da V2.0 continuam na placa e não contam como peças novas. A lista de posições soma 387 designadores ao incluir H1 a H8. As peças a montar se distribuem em 134 na face superior e 219 na inferior. SH500 e os 24 pontos de teste ficam sem montagem e JP1201 permanece aberto.

## Critérios de conferência

1. A leitura independente das 18 folhas SchDoc conferiu os 379 designadores e os nomes e números dos 1.338 pinos com o arquivo de [conectividade](../hardware/altium/Conectividade_pinos.csv). A correspondência elétrica entre os lados esquemático e placa foi conferida na [tabela da revisão](../hardware/verificacao/v2.1/Pinos_esquema_e_placa.csv). O desenho da [prévia](relatorios/apoio/Previa_Enquadramento_Esquematicos.pdf) simplifica símbolos e campos. A exportação nativa deve ser usada na aprovação.
2. A tabela de [mudanças dos contatos](relatorios/apoio/Conectividade_comparada.csv) discrimina os 41 pinos comuns que deixaram de ser NC. As 77 linhas dos conectores e seletores foram confrontadas com os nomes de rede. As coordenadas de pino 1 vêm de Polaridade.csv e as origens de Coordenadas_Montagem.csv.
3. Os relatórios e os slides foram renderizados em PDF. Os sumários com referência de página foram conferidos na paginação exportada. A apresentação tem 24 slides com notas de fala. As nove abas da planilha separam os 125 grupos da placa, os 12 itens externos e as tabelas de conferência.
4. A [documentação de fechamento](relatorios/apoio/LEIA-ME_pacote_V2_8.md) reúne os roteiros, o mapa de fixação e as evidências disponíveis. As medições de geometria, os recortes e os resultados de fabricação são atribuídos aos registros da V2.1. Relatórios de ERC, KiCad e rastreamento de trilhas específicos da V2.0 foram excluídos por falta de equivalência comprovada.

## Correções de 27/12/2026

- **Figuras.** Os mapas de conectores e de pontos de teste, a árvore de alimentação, a comunicação entre os módulos, a janela da antena e os detalhes de cada conector foram refeitos com a geometria e as redes do PcbDoc da V2.1. A capa do guia de conexões mostrava a placa V2.0.
- **Textos.** Resumo e abstract dos relatórios, limites de entrada de 12 V, alturas das peças, nomes dos quadros da serigrafia e critério da partida de C213.
- **Referências.** Lista em ordem alfabética, com a referência completa do repositório, e citação no texto de todas as fontes listadas.
- **Apresentação.** Figuras dos slides 14, 20 e 21, brasão do rodapé e notas dos slides 10, 18, 19, 20 e 21.
- **Planilha.** Descrição das peças novas no mesmo padrão das demais e aba de alterações sem os 15 pontos de teste que já existiam.
- **Simulações.** Os 15 casos da V2.0 foram executados de novo com C501 de 1 µF e C213 de 4,7 µF, sem mudança nos resultados, e quatro casos novos cobrem a partida da saída de −11 V e a linha de 5 V com as telas. A ondulação do caso 13 foi corrigida de 14,8 mVpp para 7,6 mVpp: o valor antigo incluía o resto da oscilação do filtro LC. O [relatório de simulações](relatorios/PDF/Relatorio_LTspice_CM5_RP2040_MZM.pdf), o relatório principal, o roteiro de ensaios e os slides 21 a 23 foram atualizados.

As tabelas de pinos, redes e coordenadas foram comparadas de novo com os CSVs da V2.1, sem diferença.

## Resultados que ainda exigem confirmação

- **Altium.** O DRC de 26/12/2026 às 20h50min20s registra zero avisos e zero violações. Há 91 regras habilitadas em 95. A gravação do PcbDoc citada às 20h59 é posterior. Não se comprovou nova verificação nativa dessa gravação. Nenhum DRC ou ERC novo foi executado.
- **Simulação.** Os reguladores, o conversor de 5 V e as chaves das telas são modelos funcionais ajustados às fichas, sem temperatura nem tolerâncias do integrado. A folga simulada no CM5 é de 51 mV no mínimo e de 5 mV no máximo, e a margem de fase do conversor fica perto de 45°. A troca de R204 para 39 kΩ e de C208 para 4,7 nF melhora os dois valores no modelo, mas não está na montagem E20. A bancada precisa confirmar esses números.
- **Bancada.** Os campos de medição foram mantidos em aberto. O orçamento de corrente, a temperatura de junção e a capacitância efetiva são estimativas. A partida de U200, as telas, o toque, as falhas, o comportamento térmico e a cadeia óptica requerem ensaio físico.
- **Fabricação e compras.** O aceite do fabricante, a impedância real, as tolerâncias e os lotes não foram confirmados. Os links de catálogo e fichas foram organizados por código sem verificação de disponibilidade externa. ESP_CM5, PAR_CM5_BOTTOM, PAR_CM5_TOP, PD_EXT, PSU_EXT e SWD_CABO não têm uma fonte comercial confirmada na planilha.
- **Acervo.** Os vídeos permanecem como [registros históricos](../media/README.md). Os links para fontes de projeto, código, mídias e arquivos de produção levam ao repositório. As tabelas comparativas e os roteiros de apoio estão na [pasta de relatórios](relatorios/apoio).

O [inventário desta edição](INVENTARIO_V2_1.csv) contém os tamanhos e hashes SHA-256 dos arquivos do repositório, exceto o próprio inventário.
