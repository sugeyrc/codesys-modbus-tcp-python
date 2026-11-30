# Integración Industrial Modbus TCP: PLC CODESYS V3.5 + Cliente Python

## Descripción del Proyecto
Sistema de comunicación industrial bidireccional (**OT/IT**) que conecta un controlador lógico programable simulado en **CODESYS V3.5 (Servidor Modbus TCP)** con un script de monitoreo y control desarrollado en **Python 3 (`pymodbus`)**.

El proyecto demuestra la adquisición de variables de proceso en tiempo real, escalamiento de datos enteros de 16 bits (`WORD`), envío remoto de consignas (*Setpoints*) y detección de alarmas térmicas.

---

## Arquitectura y Mapa de Registros Modbus TCP

* **Servidor PLC (CODESYS V3.5 — IEC 61131-3 ST):** Simula la dinámica térmica de un reactor industrial con ciclo de muestreo de `1.0 s`, lógica de enfriamiento natural y disparo de seguridad por sobretemperatura (`> 75.0 °C`).
* **Cliente SCADA/IIoT (Python 3 + `pymodbus`):** Abre una sesión TCP/IP, escribe las consignas iniciales de operación y consulta cíclicamente los registros de entrada con manejo de excepciones y cierre seguro de sockets.

### Tabla de Mapeo de Memoria (`WORD` / 16-bit)

| Tipo de Registro Modbus | Dirección | Variable en CODESYS (`PLC_PRG`) | Función / Escala |
| :--- | :---: | :--- | :--- |
| **Holding Register** (Escritura Python → PLC) | `0` (`%IW0`) | `Marcha_Python` | Orden de arranque (`1` = ON, `0` = OFF) |
| **Holding Register** (Escritura Python → PLC) | `1` (`%IW1`) | `Setpoint_Python` | Temperatura objetivo en `°C` (ej. `80`) |
| **Input Register** (Lectura PLC → Python) | `0` (`%QW0`) | `Temperatura_Enviar_Modbus` | Temperatura escalada `x10` (ej. `765` = `76.5 °C`) |
| **Input Register** (Lectura PLC → Python) | `1` (`%QW1`) | `Nivel_Enviar_Modbus` | Nivel del tanque (`0` a `100 %`) |
| **Input Register** (Lectura PLC → Python) | `2` (`%QW2`) | `Estado_Alarma_Modbus` | Alarma térmica (`1` si `Temp > 75.0 °C`, `0` normal) |

---

## Validación en Tiempo Real (CODESYS + Python)

### 1. Sincronización en Operación Nominal (`< 75.0 °C`)
![Operación Normal Modbus TCP](media/01_conexion_calentamiento_normal.png)

### 2. Disparo de Alarma por Sobretemperatura (`> 75.0 °C`)
![Alarma Sobretemperatura Modbus TCP](media/02_alarma_sobretemperatura.png)

### 3. Mapeo de Registros E/S en CODESYS
![Mapeo E/S Modbus TCP](media/03_arquitectura_modbus_mapping.png)
