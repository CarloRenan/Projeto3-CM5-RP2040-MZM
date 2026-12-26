#!/usr/bin/env python3
"""Teste de cores em um ILI9486 SPI direto, RGB666, 320 x 480. CE1 fica com ads7846."""
import argparse
import time
from contextlib import ExitStack

COLUNAS, LINHAS = 320, 480
DC, RESET, LED = 27, 5, 18

def barras():
    cores = [(252,0,0), (0,252,0), (0,0,252), (252,252,252), (0,0,0)]
    return b''.join(bytes(c) * (COLUNAS // len(cores)) for c in cores)

def sequencia(enviar, esperar):
    enviar(0x01, b'')
    esperar(0.150)
    enviar(0x11, b'')
    esperar(0.150)
    enviar(0x3A, bytes([0x66]))  # SPI direto, seis bits mais altos por cor
    enviar(0x36, bytes([0x48]))  # MX e BGR. Ajustar ao vidro utilizado.
    enviar(0x13, b'')
    enviar(0x29, b'')
    esperar(0.050)
    linha = barras()
    for y in range(LINHAS):
        enviar(0x2A, bytes(2) + (COLUNAS - 1).to_bytes(2, 'big'))
        enviar(0x2B, y.to_bytes(2, 'big') * 2)
        enviar(0x2C, linha)

def principal():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--simular', action='store_true', help='Conferir os bytes sem acessar GPIO ou SPI')
    ap.add_argument('--led', action='store_true', help='Acender somente se o módulo limitar a corrente do LED')
    ap.add_argument('--segundos', type=int, default=20)
    args = ap.parse_args()
    if args.simular:
        dados = []
        sequencia(lambda c,p: dados.append((c,p)), lambda t: None)
        assert dados[2] == (0x3A, bytes([0x66]))
        assert len(dados) == 6 + LINHAS * 3
        for y in range(LINHAS):
            a,b,c = dados[6+y*3:9+y*3]
            assert a == (42, bytes([0,0,1,63]))
            assert b == (43,y.to_bytes(2,'big')*2)
            assert c[0] == 44 and len(c[1]) == 960
        print('OK, 480 linhas e 460800 bytes de pixels RGB666. Sem acesso ao hardware.')
        return
    import spidev
    from gpiozero import DigitalOutputDevice
    with ExitStack() as st:
        spi = spidev.SpiDev()
        spi.open(0, 0)
        st.callback(spi.close)
        spi.max_speed_hz = 4000000
        spi.mode = 0
        def saida(pino, estado):
            d = DigitalOutputDevice(pino, initial_value=estado)
            st.callback(d.close)
            return d
        led = saida(LED, False)
        dc = saida(DC, True)
        rst = saida(RESET, True)
        def comando(op, dados):
            dc.off()
            spi.writebytes([op])
            dc.on()
            if dados:
                spi.writebytes(list(dados))
        try:
            rst.off()
            time.sleep(0.025)
            rst.on()
            time.sleep(0.15)
            sequencia(comando, time.sleep)
            if args.led:
                led.on()
            print('Padrão enviado. Teste o toque com evtest em outro terminal.')
            time.sleep(max(1, args.segundos))
        finally:
            led.off()

if __name__ == '__main__':
    principal()
