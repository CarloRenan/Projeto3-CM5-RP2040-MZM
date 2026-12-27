# Ensaio do barramento de 5 V e do USB · V2.8

O objetivo é verificar a resposta do regulador U200 depois da troca do capacitor de polímero por cerâmicos e conferir a reserva de carga no USB host. A planilha Ensaio_U200.csv recebe as medições. Nenhum destes ensaios foi feito até agora.

## Hipóteses e cálculo

A página 3 da ficha pública da Murata mostra perda de aproximadamente 54% a 5 V e 25 °C no GRM32ER61A107ME20. A página 1 inclui a embalagem L e a página 2 especifica 100 µF ±20%, 10 V, X5R e 1210. A curva é típica. Conferir a revisão da ficha e o lote efetivamente recebido.

| Grupo isolado | Quantidade | Nominal | Típico estimado | Cenário com −20% |
|---|---:|---:|---:|---:|
| C114 e C116 em +5V_SYS | 2 | 200 µF | 92 µF | 73,6 µF |
| USB com C1214, C1215 e C1217, para comparação | 3 | 300 µF | 138 µF | 110,4 µF |
| USB com C1214, C1215, C1217 e C1218 na placa final | 4 | 400 µF | 184 µF | 147,2 µF |

Cada cenário usa apenas o grupo indicado. A multiplicação por 0,8 é uma análise de sensibilidade. Não estabelece limite garantido sob tensão, temperatura, envelhecimento e dispersão entre lotes. O circuito típico do TPS2553, figura 9-6, cita 120 µF por hub para as portas downstream. Esse valor serve de referência de projeto. A aplicação exige validar VBUS, partida e limitação de corrente no conjunto real.

## Sequência de bancada

1. Antes da alimentação, conferir a montagem dos seis MLCC, a orientação do equipamento de teste e a ausência de curto. Registrar lote, temperatura, tensão, instrumento, faixa de corrente e posição dos seletores. Manter JP1201 aberto. Ajustar JP1200 de acordo com a tela. Não interligar 3,3 V e 5 V. Aplicar somente um shunt em JP1202 nos modos previstos.
2. Usar o roteiro de cargas e os limites de Potencia_e_limites.md. Capturar a subida e a descida do +5V_SYS no U200 e no CM5. Registrar a corrente de entrada, o valor mínimo e máximo, a ondulação e a acomodação. Começar pelo modo Base e repetir para A, B, C, A+B e A+C respeitando o orçamento da placa.
3. Usar carga eletrônica com degraus ascendentes e descendentes entre níveis do envelope previsto. Documentar amplitude, taxa de variação, tempos e posição das pontas com retorno curto. Comparar o pico, a queda e o amortecimento em carga baixa e alta. Repetir com as temperaturas e tensões de entrada previstas.
4. A menor ESR dos cerâmicos altera a resposta em frequência. Se houver acesso à malha, medir ganho e fase com instrumento apropriado. Nos demais casos documentar a resposta transitória e a ondulação, sem inferir margem de fase numérica. Investigar oscilação sustentada ou crescente, instabilidade de partida e reinicializações.
5. Medir capacitância de amostras do lote com 5 V de polarização e 25 °C. Registrar frequência e amplitude da excitação. Medir fora do circuito ou com o banco isolado. Repetir nos extremos térmicos de uso. Não inferir o valor de cada capacitor a partir da impedância de todo o trilho.
6. Capturar USB_HOST_5V no J1203, a entrada de U1203, DISP_FAULT_N em U1203.4 e a corrente ao habilitar, conectar e remover uma carga USB representativa. A linha de falha é comum às três chaves e chega ao GPIO21 de J100.25. Isolar as cargas para identificar a origem do evento. FAULT_N em TP1100 pertence à supervisão dos relés. Verificar corrente de partida, tempo de subida, queda do +5V_SYS e saída da limitação. O banco de quatro peças também exige avaliar a corrente de carga inicial.
7. Comparar as capturas com as especificações dos componentes e do equipamento, inclusive Limites_TPS2553.csv. Anexar curvas e justificativa de aceite. Abrir revisão se a reserva efetiva cair abaixo da referência adotada, se houver violação de tensão, disparo indevido ou instabilidade. Não há aprovação térmica ou de conformidade USB implícita.

## Valores previstos pela simulação

O caso 18 da pasta [simulacoes](../../simulacoes) calcula a tensão nos contatos do CM5 com degraus de 0,4 A para 1,75 A e de volta, com a capacitância típica a 5 V. O limite do módulo é de 4,75 V a 5,25 V.

| Modo | Mínimo no degrau de subida | Regime com a carga máxima | Máximo na volta |
|---|---:|---:|---:|
| Base | 4,810 V | 5,007 V | 5,245 V |
| A | 4,814 V | 5,002 V | 5,233 V |
| B | 4,801 V | 4,997 V | 5,237 V |
| C | 4,859 V | 5,002 V | 5,226 V |
| A+B | 4,804 V | 4,993 V | 5,224 V |
| A+C | 4,857 V | 4,998 V | 5,215 V |

Com 20% menos capacitância, o máximo no modo Base vai a 5,263 V. A margem de fase simulada fica entre 42,7° e 49,4°, e a ficha do AP64501 pede mais de 45°. Se a bancada mostrar oscilação ou tensão fora da faixa, avaliar R204 de 39 kΩ e C208 de 4,7 nF, nos mesmos encapsulamentos: no modelo, a margem passa de 59° e a tensão fica entre 4,862 V e 5,185 V.

No modo C, U1203 carrega o banco do USB em 2,5 ms no caso típico e em 3,3 ms com o menor limite de corrente e 20% mais capacitância. O TPS2553 pode sinalizar falha a partir de 3 ms e leva até 11 ms para retirar o aviso, por isso o firmware deve ignorar DISP_FAULT_N nos primeiros 15 ms depois de ligar a chave.

## Fontes

- [Murata, GRM32ER61A107ME20, páginas 1 a 3, cópia pública da Farnell](https://www.farnell.com/datasheets/3159168.pdf#page=3)
- [Texas Instruments, TPS2553, seção 9.2.3, página 23](https://www.ti.com/lit/ds/symlink/tps2553.pdf#page=23)
- [Murata, catálogo de modelos, GRM32ER71A476KE15, 47 µF, 10 V e X7R](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/dynamic-model/component-list-d-mlcc-2608.ashx?cvid=20261106010000000000&la=en-sg#page=42)
- [DigiKey, embalagem L, GRM32ER71A476KE15L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER71A476KE15L/2039091)

## C213 e saída negativa do LM337

Antes de energizar, conferir com o multímetro a continuidade de F201: com ele aberto, a simulação leva REG_N11 a +4,6 V e inverte a polaridade de C213. Conferir também C213 T491A475K025AT com a faixa positiva e a marca + junto à ilha 1 em GND. A ilha 2 deve estar em REG_N11. Ligar a referência do osciloscópio ao GND e a ponta ao REG_N11. Capturar a partida, em acoplamento CC, nas cargas mínima e máxima previstas. Registrar o pico positivo e a duração de qualquer inversão. Interromper se REG_N11 ultrapassar +1,25 V em relação ao GND. Este limite transitório corresponde a 5% de 25 V a 85 °C conforme o critério do projeto.

Na simulação do caso 16, REG_N11 chega a −10,9 V em 1,4 ms, fica no máximo 0,02 V acima de GND na partida e desvia até 80 mV quando entram 85 mA de carga.

Em cada carga, verificar a saída estabilizada e o degrau entre os extremos. Registrar tensão, ondulação, frequência, temperatura e captura. Rejeitar oscilação sustentada. O módulo da tensão contínua deve permanecer em até 12,5 V para o critério de redução a 50% até 85 °C. Conferir também a instalação do C501 de 1 µF junto de U500.7.
