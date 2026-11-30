import time 
from pymodbus.client import ModbusTcpClient

cliente = ModbusTcpClient('192.168.8.9', port=1502, timeout=3)


if cliente.connect():
    print('En linea')
    Marcha_Pyton = cliente.write_register(address=0, value=0, device_id=1)
    Setpoint_Python = cliente.write_register(address=1, value=80, device_id=1)
    try:
        while True:
            respuesta = cliente.read_input_registers(address=0, count=3, device_id=1)
            if len(respuesta.registers) >= 3:
                Temperatura = respuesta.registers[0] / 10.0
                Nivel = respuesta.registers[1]
                Alarma = respuesta.registers[2]
                estado_texto = 'ALARMA SOBRETEMPERATURA' if Alarma == 1 else 'Normal'
                print(f'Temperatura:{Temperatura:.1f}°C | Nivel:{Nivel}% | Estado:{estado_texto}')
            else:
                print('Error Modbus recibido',respuesta)
            time.sleep(1)    

    except KeyboardInterrupt:
         print("Monitoring stopped.")
    finally:
        
        cliente.close()
else:
    print('No se pudo conectar al PLC')