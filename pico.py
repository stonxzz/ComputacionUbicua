import machine
import utime
import sys

uart = machine.UART(0, baudrate=9600, tx=machine.Pin(0), rx=machine.Pin(1))

while True:
    if uart.any():
        texto = uart.readline()

        if texto is None:
            continue

        try:
            text = texto.decode().strip()
        except:
            continue

        partes = text.split(",")

        if len(partes) != 4:
            print("Línea ignorada, formato inesperado:", text)
            continue

        try:
            ldr = int(partes[0])
            temp = float(partes[1])
            hum = float(partes[2])
            tcrt = int(partes[3])
        except ValueError:
            print("Línea ignorada, datos no numéricos:", text)
            continue

        print(
            "LDR:", ldr,
            "| Temp: {:.1f}°C".format(temp),
            "| Humedad: {:.1f}%".format(hum),
            "| TCRT:", tcrt
        )

    utime.sleep(0.05)
