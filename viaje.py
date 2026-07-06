import math

CIUDADES = {
    "santiago": (-33.4489, -70.6693),
    "mendoza": (-32.8895, -68.8458),
    "buenos aires": (-34.6037, -58.3816),
    "concepcion": (-36.8201, -73.0444),
    "bariloche": (-41.1335, -71.3103)
}

MEDIOS_TRANSPORTE = {
    "1": {"tipo": "Auto", "velocidad": 90},    
    "2": {"tipo": "Bus", "velocidad": 75},     
    "3": {"tipo": "Avión", "velocidad": 800}   
}

def calcular_distancia(lat1, lon1, lat2, lon2):
    R = 6371.0 
    lat1_rad, lon1_rad = math.radians(lat1), math.radians(lon1)
    lat2_rad, lon2_rad = math.radians(lat2), math.radians(lon2)
    
    dlon = lon2_rad - lon1_rad
    dlat = lat2_rad - lat1_rad
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    km = R * c
    millas = km * 0.621371
    return km, millas

def menu_viaje():
    while True:
        print("\n" + "="*40)
        print("  SISTEMA DE PLANIFICACIÓN DE VIAJES  ")
        print("="*40)
        print("Ciudades disponibles: Santiago, Concepcion, Mendoza, Buenos Aires, Bariloche")
        
        origen = input("Ciudad de Origen (o 's' para salir): ").strip().lower()
        if origen == 's': break
        
        destino = input("Ciudad de Destino (o 's' para salir): ").strip().lower()
        if destino == 's': break
        
        if origen not in CIUDADES or destino not in CIUDADES:
            print("Error: Una o ambas ciudades no están registradas en el sistema.")
            continue
            
        print("\nSeleccione Medio de Transporte:")
        for k, v in MEDIOS_TRANSPORTE.items():
            print(f"{k}) {v['tipo']}")
            
        opcion = input("Opción: ").strip()
        if opcion not in MEDIOS_TRANSPORTE:
            print("Opción no válida.")
            continue
            
        transporte = MEDIOS_TRANSPORTE[opcion]
        
        coord_orig = CIUDADES[origen]
        coord_dest = CIUDADES[destino]
        km, millas = calcular_distancia(coord_orig[0], coord_orig[1], coord_dest[0], coord_dest[1])
        
        horas_totales = km / transporte["velocidad"]
        horas = int(horas_totales)
        minutos = int((horas_totales - horas) * 60)
        
        print("\n" + "-"*30)
        print(f"Distancia en Kilómetros: {km:.2f} km")
        print(f"Distancia en Millas: {millas:.2f} mi")
        print(f"Duración estimada del viaje: {horas} horas y {minutos} minutos")
        print("-"*30)
        
        print(f"\nNarrativa del viaje:\nTu aventura comienza saliendo desde la ciudad de {origen.title()}. "
              f"Te desplazarás utilizando como medio de transporte un {transporte['tipo']}, cruzando fronteras "
              f"hasta llegar a tu destino final en {destino.title()}. El trayecto total comprenderá un recorrido "
              f"de {km:.2f} kilómetros de viaje continuo.")

if __name__ == "__main__":
    menu_viaje()