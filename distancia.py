import requests

API_KEY = "5b44be80-39ff-45be-b0a2-8228a38801a1"

def obtener_coordenadas(ciudad):
    """Obtiene la latitud y longitud de una ciudad usando la API de Geocoding de GraphHopper."""
    url = "https://graphhopper.com/api/1/geocode"
    parametros = {
        "q": ciudad,
        "locale": "es",
        "key": API_KEY
    }
    
    response = requests.get(url, params=parametros)
    if response.status_code == 200:
        datos = response.json()
        if datos["hits"]:
            # Extraemos latitud y longitud del primer resultado encontrado
            punto = datos["hits"][0]["point"]
            return punto["lat"], punto["lng"]
    return None

def calcular_ruta(origen_coords, destino_coords, transporte):
    """Calcula la distancia, duración y narrativa del viaje usando la API de Routing."""
    url = "https://graphhopper.com/api/1/route"
    
    # Formato requerido por GraphHopper: [lat, lng]
    punto_origen = f"{origen_coords[0]},{origen_coords[1]}"
    punto_destino = f"{destino_coords[0]},{destino_coords[1]}"
    
    parametros = {
        "point": [punto_origen, punto_destino],
        "vehicle": transporte,
        "locale": "es",
        "instructions": "true",
        "key": API_KEY
    }
    
    response = requests.get(url, params=parametros)
    if response.status_code == 200:
        return response.json()
    return None

def main():
    while True:
        print("\n=============================================")
        print("   MEDIDOR DE DISTANCIAS CHILE - ARGENTINA   ")
        print("=============================================")
        print("(Presione 's' en cualquier momento para salir)")
        
        # 1. Solicitar Ciudad de Origen en español
        ciudad_origen = input("\nCiudad de Origen (ej. Santiago): ").strip()
        if ciudad_origen.lower() == 's':
            print("Saliendo del programa...")
            break
            
        # 2. Solicitar Ciudad de Destino en español
        ciudad_destino = input("Ciudad de Destino (ej. Mendoza): ").strip()
        if ciudad_destino.lower() == 's':
            print("Saliendo del programa...")
            break
            
        # 3. Selección del medio de transporte
        print("\nSeleccione el medio de transporte:")
        print("1) Auto (car)")
        print("2) Bicicleta (bike)")
        print("3) Caminando (foot)")
        opcion = input("Opción (1-3): ").strip()
        
        if opcion == 's' or opcion.lower() == 's':
            print("Saliendo del programa...")
            break
            
        # Mapeo de opción al formato que entiende la API
        if opcion == "1":
            transporte = "car"
        elif opcion == "2":
            transporte = "bike"
        elif opcion == "3":
            transporte = "foot"
        else:
            print("Opción inválida. Intentemos de nuevo.")
            continue

        print("\n[+] Buscando coordenadas de las ciudades...")
        coords_origen = obtener_coordenadas(ciudad_origen)
        coords_destino = obtener_coordenadas(ciudad_destino)
        
        if not coords_origen or not coords_destino:
            print("[-] Error: No se pudieron encontrar las coordenadas de una o ambas ciudades. Verifique los nombres.")
            continue
            
        print("[+] Calculando la ruta de viaje...")
        resultado_ruta = calcular_ruta(coords_origen, coords_destino, transporte)
        
        if not resultado_ruta:
            print("[-] Error al obtener la ruta de la API. Verifique su API Key o la conexión.")
            continue
            
        # Procesamiento de datos de la ruta
        ruta_principal = resultado_ruta["paths"][0]
        
        # Conversión de metros a Kilómetros y Millas
        distancia_metros = ruta_principal["distance"]
        distancia_km = distancia_metros / 1000
        distancia_millas = distancia_km * 0.621371
        
        # Conversión de milisegundos a horas y minutos
        duracion_ms = ruta_principal["time"]
        total_minutos = int(duracion_ms / 60000)
        horas = total_minutos // 60
        minutos = total_minutos % 60
        
        # --- DESPLIEGUE DE RESULTADOS ---
        print("\n=============================================")
        print(f"RESUMEN DEL VIAJE: {ciudad_origen} -> {ciudad_destino}")
        print("=============================================")
        print(f"• Medio de transporte: {transporte}")
        print(f"• Distancia en Kilómetros: {distancia_km:.2f} km")
        print(f"• Distancia en Millas: {distancia_millas:.2f} mi")
        print(f"• Duración estimada: {horas} horas con {minutos} minutos")
        
        # Narrativa del viaje (Instrucciones paso a paso)
        print("\nNARRATIVA DEL VIAJE (PASO A PASO):")
        print("---------------------------------------------")
        instrucciones = ruta_principal["instructions"]
        for i, paso in enumerate(instrucciones, 1):
            texto = paso["text"]
            dist_paso = paso["distance"] / 1000  # pasar a km cada tramo
            print(f"{i}. {texto} ({dist_paso:.2f} km)")
            
if __name__ == "__main__":
    main()