#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exercício 5: cria um teclado virtual pelo módulo uinput do kernel, para ter um dispositivo de entrada no sysfs.

    python3 ex05_teclado_virtual.py [segundos]        (como root, depois de: modprobe -a uinput evdev)

O WSL2 não tem teclado nem mouse: quem os lê é o Windows. O uinput deixa um processo fazer o papel do hardware.
O kernel registra o dispositivo, cria /sys/class/input/inputN e avisa o udev, como faria com um teclado USB.
O teclado aperta e solta o Shift esquerdo uma vez por segundo (não digita nada) e some quando o processo termina.
"""
import fcntl
import os
import struct
import sys
import time

# Números de linux/uinput.h e linux/input-event-codes.h
UI_SET_EVBIT, UI_SET_KEYBIT = 0x40045564, 0x40045565
UI_DEV_SETUP, UI_DEV_CREATE, UI_DEV_DESTROY = 0x405C5503, 0x5501, 0x5502
EV_SYN, EV_KEY, KEY_LEFTSHIFT, BUS_VIRTUAL = 0x00, 0x01, 42, 0x06
NOME = b'DR2-AT Teclado Virtual'


def evento(fd, tipo, codigo, valor):
    os.write(fd, struct.pack('llHHi', 0, 0, tipo, codigo, valor))     # struct input_event


def main():
    segundos = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    fd = os.open('/dev/uinput', os.O_WRONLY | os.O_NONBLOCK)
    fcntl.ioctl(fd, UI_SET_EVBIT, EV_KEY)
    for tecla in range(1, 84):                                        # da tecla Esc ao ponto do teclado numérico
        fcntl.ioctl(fd, UI_SET_KEYBIT, tecla)
    fcntl.ioctl(fd, UI_DEV_SETUP, struct.pack('HHHH80sI', BUS_VIRTUAL, 0x0D02, 0x00A7, 1, NOME, 0))
    fcntl.ioctl(fd, UI_DEV_CREATE)
    print(f'teclado virtual criado pelo PID {os.getpid()}; some em {segundos} s', flush=True)
    try:
        for _ in range(segundos):
            time.sleep(1)
            for valor in (1, 0):                                      # aperta e solta
                evento(fd, EV_KEY, KEY_LEFTSHIFT, valor)
                evento(fd, EV_SYN, 0, 0)
    finally:
        fcntl.ioctl(fd, UI_DEV_DESTROY)
        os.close(fd)


if __name__ == '__main__':
    main()
