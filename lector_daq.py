import serial
import serial.tools.list_ports
import time

def autodetectar_esp32():
    """Busca el puerto COM del ESP32 automáticamente"""
    puertos = serial.tools.list_ports.comports()
    
    if not puertos:
        return None

    palabras_clave = ["USB", "JTAG", "SERIAL", "CH340", "CP210"]

    for puerto in puertos:
        descripcion = puerto.description.upper()
        for palabra in palabras_clave:
            if palabra in descripcion:
                return puerto.device # Retorna 'COM3', '/dev/ttyACM0', etc.

    return puertos[0].device # Si no está seguro, intenta con el primero que encuentre