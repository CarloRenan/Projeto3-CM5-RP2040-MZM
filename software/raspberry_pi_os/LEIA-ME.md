# Telas no Raspberry Pi OS · V2.1 (PCB V2.8)

Escolha um perfil por vez. Faça cópia de `/boot/firmware/config.txt` e `/boot/firmware/cmdline.txt` no dispositivo que efetivamente inicializa o módulo. Ajuste as linhas existentes de KMS e dos overlays para evitar duplicação. Salve e desligue a alimentação antes de tocar nos cabos ou nos jumpers. Após ligar, use os testes abaixo. Para voltar, restaure os dois arquivos.

## A · ILI9486 direto em SPI0 e toque resistivo XPT2046

J1200 fica no Bottom. Use o quadrado e o triângulo do pino 1 para orientar o cabo. Confira VCC na ficha do módulo. JP1200 em 1–2 fornece 3,3 V e em 2–3 fornece 5 V. A lógica deve ser compatível com 3,3 V em ambos os casos. Deixe JP1201 aberto para manter SDO do LCD separado de T_DO. Para este teste, retire o shunt de JP1202. Não injete energia pelo periférico.

| J1200 | Sinal | BCM / função no CM5 |
|---|---|---|
| 1, 2 | VCC, GND | Seleção em JP1200 e terra |
| 3 | CS | 8 / CE0 |
| 4 | RESET | 5 |
| 5 | DC | 27 |
| 6, 12 | SDI, T_DIN | 10 / MOSI |
| 7, 10 | SCK, T_CLK | 11 / SCLK |
| 8 | LED | 18 através de Q1201 e Q1200, ativo em nível alto |
| 9 | SDO | Isolado por JP1201 aberto |
| 11 | T_CS | 7 / CE1 |
| 13 | T_DO | 9 / MISO |
| 14 | T_IRQ | 6, com R1210 para DISP_3V3 |

Incorpore A_SPI_config.txt. O driver ads7846 usa CE1. O programa usa apenas CE0. Após a reinicialização, execute na pasta dos exemplos.

```sh
sudo apt install python3-spidev python3-gpiozero python3-lgpio evtest
ls -l /dev/spidev0.0
grep -i -A6 ads7846 /proc/bus/input/devices
python3 A_ILI9486.py --simular
python3 A_ILI9486.py
sudo evtest
```

Selecione o evento ADS7846 e toque nas quatro extremidades. Verifique ABS_X, ABS_Y e BTN_TOUCH. Os 100 Ω de xohms são um exemplo. Use a resistência da película e ajuste os limites à unidade real. Em caso de ausência de CE0, remova overlays concorrentes e confira `dtoverlay -h ads7846`.

O teste escreve cinco barras em 320 × 480 a 4 MHz. Usa SPI de quatro fios com D/C separado, 8 bits por palavra e três bytes por pixel RGB666. O brilho permanece desligado por padrão. Com limitação de corrente confirmada no módulo ou no circuito de LED, use `python3 A_ILI9486.py --led --segundos 60`. R1213 de 0 Ω não limita corrente. Em um módulo com sequência própria de alimentação, gama ou inversão, ajuste sequencia() segundo o fornecedor. A saída é um teste direto do LCD. Não instala um monitor de desktop. Placas intermediárias com conversão SPI para paralelo podem exigir outro protocolo.

## B · Touch Display 2 de 7 polegadas no CAM/DISP0

Use JP1202 em 1–2, J1201 para o FFC com contatos para baixo e J1206 para o cabo de alimentação de 5 V no pino 1 e GND no 2. Para o painel oficial, confira o cabo Display Standard–Mini de 15 para 22 contatos e o adaptador de alimentação. Não substitua por um cabo de câmera. Um painel nativo de 22 vias deve corresponder à pinagem e ao driver escolhido.

Incorpore B_DSI0_config.txt. O sufixo dsi0 seleciona a porta física 0. Após reiniciar, use `kmsprint`, `ls /sys/class/drm/*DSI*` e `sudo evtest`. Confira imagem e toque. O número do conector DRM pode variar. Para o modelo oficial de 5 polegadas, substitua 7inch por 5inch.

## C · HDMI1 com 1024 × 600 a 60 Hz

Coloque um único shunt em JP1202, posição 2–3. Ligue o monitor a J1202 antes de energizar o CM5. Use J1203 para toque USB se necessário. O exemplo pressupõe um painel que aceite CVT a 60 Hz. Teste primeiro o EDID sem forçar vídeo. Se o modo necessário estiver ausente, incorpore C_HDMI1_config.txt e acrescente o conteúdo de C_HDMI1_acrescentar_cmdline.txt à **mesma linha** de cmdline.txt. Preserve root, rootwait e os demais argumentos. Evite parâmetros video conflitantes e console duplicado. Remova quiet e splash para ver o registro de inicialização.

O parâmetro `video=HDMI-A-2:1024x600M@60D` usa o segundo transmissor. M calcula o modo CVT e D força a saída digital. Um painel com temporização fixa pode precisar de EDID específico do fabricante. A sessão gráfica pode escolher outro modo. Confirme o modo ativo com `kmsprint`. Se a tela ficar preta, restaure os arquivos por SSH ou pela mídia de boot.

### O que esperar na partida com HDMI0 vazio

As notas da EEPROM BCM2712 de 29/11/2026 informam que o carregador inicia todas as saídas HDMI. A tela de diagnóstico pode aparecer em HDMI1 com o outro conector vazio, conforme EEPROM, HPD e monitor. DISABLE_HDMI=1 suprime o diagnóstico e HDMI_DELAY normalmente aguarda 5 segundos, salvo erro fatal. Uma partida rápida pode não exibir nada nessa fase. A linha video só vale no Linux. A saída de texto depende de console=tty1 e da ativação de fbcon/KMS. Mensagens anteriores a essa ativação podem faltar.

Para validar na placa, deixe só J1202 ligado e alimente o monitor antes de partir a frio. Registre a tela desde o instante da alimentação, identifique separadamente diagnóstico e texto do Linux, depois execute `sh C_conferir_boot.sh`. Confira HDMI-A-2 conectado, o modo, EDID e a ativação de fbcon. Um registro do Linux não prova o que apareceu antes. Se necessário, use o diagnóstico UART do CM5 com a interface adequada. O comportamento em tela ainda depende deste ensaio físico.

## Fontes

- [Raspberry Pi · SPI e spidev](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#serial-peripheral-interface-spi)
- [Raspberry Pi · parâmetros do overlay ads7846](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README#L531)
- [Ilitek · ILI9486, seção 7.7.2 e comandos DCS](https://www.lcdwiki.com/res/MSP4022/ILI9486_Datasheet.pdf)
- [Raspberry Pi · Touch Display 2 em Compute Module](https://www.raspberrypi.com/documentation/accessories/touch-display-2.html)
- [Raspberry Pi · configuração de vídeo e nomes HDMI](https://www.raspberrypi.com/documentation/computers/configuration.html)
- [Raspberry Pi · disable_fw_kms_setup](https://www.raspberrypi.com/documentation/computers/config_txt.html#disable_fw_kms_setup)
- [Linux · sintaxe video e CVT](https://docs.kernel.org/fb/modedb.html)
- [Raspberry Pi · diagnóstico HDMI, HDMI_DELAY e DISABLE_HDMI](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#boot-diagnostics)
- [Raspberry Pi · histórico da EEPROM BCM2712](https://github.com/raspberrypi/rpi-eeprom/blob/master/firmware-2712/release-notes.md)


## Alarme de alimentação das telas

GPIO21, contato 25 de J100, recebe DISP_FAULT_N. U1200.4, U1202.4 e U1203.4 são saídas de dreno aberto, ligadas em paralelo. R1222, de 100 kΩ, puxa o sinal para CM5_3V3. GPIO20 em J100.27 continua livre. Não confundir com FAULT_N, que pertence à proteção do circuito original.

Mantenha GPIO21 como entrada sem polarização interna. Não use uma saída forte em nível alto. Com o sistema desenergizado, confira o shunt de JP1202. No Raspberry Pi OS, confira primeiro se GPIO21 está livre de funções de I²S, SPI secundário ou outro driver. Para fixar o estado de entrada durante a partida, acrescente a seguinte linha à seção aplicável de `/boot/firmware/config.txt`.

```ini
gpio=21=ip,pn
```

Após reiniciar, confirme o modo de entrada e o nível físico. A numeração é BCM.

```sh
pinctrl get 21
watch -n 0.2 'pinctrl get 21'
```

- **hi** indica que nenhuma chave está puxando a linha para baixo. Verifique as tensões de saída em separado.
- **lo** indica falha ativa em pelo menos uma chave. O TPS2553 pode sinalizar sobrecorrente, sobretemperatura ou tensão reversa. A linha comum não identifica a porta ou a causa. Registre o evento, desligue, desconecte as cargas e teste uma porta por vez.
- A consulta periódica pode perder pulsos. Para captura use eventos de borda de descida em libgpiod, escolhendo o gpiochip do RP1 por nome e confirmando a linha GPIO21 em `gpioinfo`. Não há um serviço de monitoramento instalado pelo projeto.

Com 100 kΩ, a corrente de nível baixo é cerca de 33 µA. A especificação de fuga de 1 µA por saída permite uma queda de até 0,30 V nas três chaves, antes das fugas do GPIO e da placa. Medir o nível alto e o tempo de subida no protótipo. Uma polarização interna para baixo pode impedir a leitura de nível alto.

Referências: [TI, TPS2553, FAULT e características elétricas](https://www.ti.com/lit/ds/symlink/tps2553.pdf#page=15), [Raspberry Pi, configuração de GPIO](https://www.raspberrypi.com/documentation/computers/config_txt.html#gpio) e [implementação de pinctrl](https://github.com/raspberrypi/utils/tree/master/pinctrl).

Antes de ligar a carga, confira os limites por modo em [Potencia_e_limites.md](../../docs/notas_tecnicas/Potencia_e_limites.md). O FAULT das chaves não indica a temperatura de U200.
