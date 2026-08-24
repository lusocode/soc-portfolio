import geoip2.database
import math
from datetime import datetime

DB_PATH = "/var/lib/GeoIP/GeoLite2-City.mmdb"

# Eventos simulados: mismo usuario, IPs de paises distintos en minutos de diferencia
eventos = [
    {"usuario": "jgarcia", "ip": "80.58.61.250",  "ts": "2026-08-24 09:00:00"},  # Espana
    {"usuario": "jgarcia", "ip": "203.0.113.50",  "ts": "2026-08-24 09:05:00"},  # Japon
    {"usuario": "mlopez",  "ip": "80.58.61.250",  "ts": "2026-08-24 10:00:00"},  # Espana
    {"usuario": "mlopez",  "ip": "80.58.61.251",  "ts": "2026-08-24 10:30:00"},  # Espana (falso positivo)
]

def haversine(lat1, lon1, lat2, lon2):
    """Calcula la distancia en km entre dos puntos geograficos."""
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat/2)**2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2)
    return R * 2 * math.asin(math.sqrt(a))

def geolocate(ip, reader):
    """Devuelve latitud, longitud y pais de una IP usando MaxMind GeoLite2."""
    try:
        r = reader.city(ip)
        return r.location.latitude, r.location.longitude, r.country.name
    except Exception:
        return None, None, "Desconocido"

print()
print("=" * 115)
print("  IMPOSSIBLE TRAVEL DETECTION - Resultado del analisis")
print("=" * 115)
print(f"  {'Usuario':<12} {'IP origen':<18} {'Pais origen':<15} {'IP destino':<18} {'Pais destino':<15} {'Dist km':>8} {'Mins':>6} {'Vel km/h':>10}  Alerta")
print("-" * 115)

with geoip2.database.Reader(DB_PATH) as reader:
    usuarios = {}
    for e in eventos:
        u = e["usuario"]
        ts = datetime.strptime(e["ts"], "%Y-%m-%d %H:%M:%S")
        lat, lon, pais = geolocate(e["ip"], reader)

        if u in usuarios:
            prev = usuarios[u]
            if prev["lat"] and lat:
                dist = haversine(prev["lat"], prev["lon"], lat, lon)
                mins = (ts - prev["ts"]).seconds / 60
                vel = (dist / (mins / 60)) if mins > 0 else 0
                alerta = "*** IMPOSSIBLE TRAVEL ***" if vel > 900 else "Normal"
                print(f"  {u:<12} {prev['ip']:<18} {prev['pais']:<15} {e['ip']:<18} {pais:<15} {dist:>8.0f} {mins:>6.0f} {vel:>10.0f}  {alerta}")

        usuarios[u] = {"ip": e["ip"], "ts": ts, "lat": lat, "lon": lon, "pais": pais}

print("-" * 115)
print()
print("  Umbral de deteccion: velocidad > 900 km/h (velocidad de crucero de un avion comercial)")
print("  Fuente GeoIP: MaxMind GeoLite2-City")
print()