import os
# Diccionario para almacenar la frecuencia de cada puerto
puertos = {}

# Ejecuta el comando de red y lee la salida línea por línea
# Nota: Requiere permisos de sudo para ejecutar 'ss -tulnp' correctamente
for line in os.popen("sudo ss -tulnp"):
    # Filtramos solo las conexiones que están aceptando tráfico (LISTEN)
    if "LISTEN" in line:
        # Extraemos la columna de la dirección local (índice 4)
        # Ejemplo de formato: 0.0.0.0:443 o [::]:22
        direccion = line.split()[4]
        # Obtenemos el puerto tomando la parte final después del último ':'
        puerto = direccion.split(":")[-1]
        # Contabilizamos la aparición del puerto en el diccionario
        if puerto in puertos:
            puertos[puerto] += 1
        else:
            puertos[puerto] = 1

# Presentación de resultados
for puerto, veces in puertos.items():
    print("==== Puertos abiertos ====")
    # 'veces' indica cuántas interfaces están escuchando en ese mismo puerto
    print("Puertos:", puerto)