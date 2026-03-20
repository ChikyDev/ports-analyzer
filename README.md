# Open Ports Listener Analyzer

Script en Python para detectar puertos abiertos en escucha usando el comando `ss -tulnp`.

El programa ejecuta un comando del sistema para listar conexiones de red activas, filtra aquellas que están en estado **LISTEN** y extrae los **puertos abiertos** para mostrarlos por pantalla.

## Características

- Ejecución del comando `ss -tulnp`
- Detección de servicios en estado `LISTEN`
- Extracción automática de puertos abiertos
- Conteo de apariciones por puerto
- Salida simple en consola

## Tecnologías usadas

- Python 3
- Módulo `os`
- Comandos del sistema Linux
- Análisis básico de puertos

## Requisitos

- Python 3 instalado
- Sistema Linux
- Permisos suficientes para ejecutar:

```bash
sudo ss -tulnp
```

## Ejecución

Guarda el script en un archivo, por ejemplo:

```bash
ports_analyzer.py
```

Y ejecútalo con:

```bash
python3 ports_analyzer.py
```

## ¿Qué analiza?

El script ejecuta el comando:

```bash
sudo ss -tulnp
```

Después filtra las líneas que contienen:

```text
LISTEN
```

A partir de esas líneas, extrae el puerto de la dirección local y lo muestra como puerto abierto en escucha.

## Ejemplo de salida

```text
==== Puertos abiertos ====
Puertos: 22
==== Puertos abiertos ====
Puertos: 80
==== Puertos abiertos ====
Puertos: 443
```

## Objetivo del proyecto

Este proyecto está orientado a practicar:

- uso del módulo `os`
- ejecución de comandos del sistema desde Python
- análisis básico de puertos abiertos
- automatización en entornos Linux
- reconocimiento inicial de superficie de exposición en red

## Autor

Desarrollado por **ChikyDev**.  
Proyecto desarrollado con Python para práctica de automatización y ciberseguridad en Linux.
