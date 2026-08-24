# 02 · Impossible Travel Alert Tuning

**[EN]** · [ES](#02--impossible-travel-alert-tuning-1)

## What this is

Impossible travel fires when the same account logs in from two locations that are physically impossible to reach in the time between the two events. Madrid at 9:00, Tokyo at 9:05 — no plane covers that.

The tricky part isn't detecting the pattern. It's cutting out the noise. VPNs, cloud proxies, mobile apps, and CDNs all generate impossible travel alerts constantly with no attack behind them. This project builds the detection logic from scratch and then deliberately tests it against a false positive to show where the tuning matters.

## Lab

| | |
|---|---|
| SIEM | Wazuh 4.14 · Ubuntu 24.04 ARM64 |
| GeoIP | MaxMind GeoLite2-City (local database) |
| Detection | Custom Python script using Haversine formula |
| Simulation | Synthetic login events with real public IPs |

## Attack technique

**MITRE ATT&CK T1078 — Valid Accounts**

Credential compromise doesn't always look loud. An attacker using stolen credentials from a different country will trigger an impossible travel pattern before doing anything else suspicious — making this one of the earliest signals of account takeover.

## How the detection works

The script takes login events (user, source IP, timestamp), geolocates each IP using the MaxMind database, and calculates the implied travel speed between consecutive logins from the same account.

**The formula:** distance in km ÷ time in hours = speed in km/h. If the speed exceeds 900 km/h (commercial aircraft cruising speed), the login pair is flagged.

```
Spain → Japan · 10,761 km · 5 minutes → 129,134 km/h → IMPOSSIBLE TRAVEL
Spain → Spain · 0 km     · 30 minutes → 0 km/h       → Normal (false positive tuned out)
```

The second case is the point of the tuning exercise: two different IPs, two different events — a naive rule would fire on both. Distance and speed filter the legitimate one out.

## Results

| User | Origin | Destination | Distance | Time | Speed | Alert |
|------|--------|-------------|----------|------|-------|-------|
| jgarcia | Spain (80.58.61.250) | Japan (210.130.202.108) | 10,761 km | 5 min | 129,134 km/h | ⚠️ IMPOSSIBLE TRAVEL |
| mlopez | Spain (80.58.61.250) | Spain (80.58.61.251) | 0 km | 30 min | 0 km/h | ✅ Normal |

## What I learned about tuning

A simple rule — "same user, two different IPs, under 10 minutes" — would flag both cases. That's noise, not signal.

The tuning threshold that actually works:
- Distance > 500 km AND speed > 900 km/h → alert
- Distance < 500 km → suppress regardless of speed
- Known VPN ranges → add to allowlist

The GeoIP accuracy limitation is also worth knowing: MaxMind resolves to city level, which can place IPs 50–100 km off. That margin only matters near borders — it doesn't change the Spain→Japan result by anything meaningful.

## Evidence

| File | What it shows |
|------|--------------|
| `evidence-01-detection-output.png` | Script output: jgarcia flagged, mlopez suppressed |
| `evidence-02-script-code.png` | Detection logic with Haversine implementation |
| `evidence-03-geoip-databases.png` | MaxMind GeoLite2 files installed on Wazuh server |

---

<a name="02--impossible-travel-alert-tuning-1"></a>
# 02 · Impossible Travel Alert Tuning

**[ES]** · [EN](#02--impossible-travel-alert-tuning)

## De qué va esto

El impossible travel salta cuando la misma cuenta inicia sesión desde dos ubicaciones que son físicamente imposibles de alcanzar en el tiempo transcurrido entre los dos eventos. Madrid a las 9:00, Tokio a las 9:05 — ningún avión llega tan rápido.

Lo difícil no es detectar el patrón. Es eliminar el ruido. Las VPNs, los proxies cloud, las apps móviles y los CDN generan alertas de impossible travel constantemente sin que haya ningún ataque detrás. Este proyecto construye la lógica de detección desde cero y la prueba deliberadamente contra un falso positivo para ver dónde importa el tuning.

## Laboratorio

| | |
|---|---|
| SIEM | Wazuh 4.14 · Ubuntu 24.04 ARM64 |
| GeoIP | MaxMind GeoLite2-City (base de datos local) |
| Detección | Script Python con fórmula de Haversine |
| Simulación | Eventos de login sintéticos con IPs públicas reales |

## Técnica de ataque

**MITRE ATT&CK T1078 — Valid Accounts**

El robo de credenciales no siempre hace ruido. Un atacante usando credenciales comprometidas desde otro país genera un patrón de impossible travel antes de hacer nada más sospechoso — lo que convierte esto en una de las señales más tempranas de account takeover.

## Cómo funciona la detección

El script toma eventos de login (usuario, IP de origen, timestamp), geolocali cada IP usando la base de datos MaxMind y calcula la velocidad de desplazamiento implícita entre logins consecutivos del mismo usuario.

**La fórmula:** distancia en km ÷ tiempo en horas = velocidad en km/h. Si la velocidad supera los 900 km/h (velocidad de crucero de un avión comercial), el par de logins se marca como sospechoso.

```
España → Japón  · 10.761 km · 5 minutos  → 129.134 km/h → IMPOSSIBLE TRAVEL
España → España ·     0 km  · 30 minutos →       0 km/h → Normal (falso positivo descartado)
```

El segundo caso es el objetivo del tuning: dos IPs distintas, dos eventos distintos — una regla simple dispararía en los dos. La distancia y la velocidad filtran el caso legítimo.

## Resultados

| Usuario | Origen | Destino | Distancia | Tiempo | Velocidad | Alerta |
|---------|--------|---------|-----------|--------|-----------|--------|
| jgarcia | España (80.58.61.250) | Japón (210.130.202.108) | 10.761 km | 5 min | 129.134 km/h | ⚠️ IMPOSSIBLE TRAVEL |
| mlopez | España (80.58.61.250) | España (80.58.61.251) | 0 km | 30 min | 0 km/h | ✅ Normal |

## Lo que aprendí sobre el tuning

Una regla simple — "mismo usuario, dos IPs distintas, en menos de 10 minutos" — marcaría los dos casos. Eso es ruido, no señal.

El umbral de tuning que funciona realmente:
- Distancia > 500 km Y velocidad > 900 km/h → alerta
- Distancia < 500 km → suprimir sin importar la velocidad
- Rangos de VPN conocidos → añadir a lista de exclusión

También merece atención la limitación de precisión de GeoIP: MaxMind resuelve hasta nivel de ciudad, lo que puede situar las IPs con un margen de 50-100 km. Ese margen solo importa cerca de fronteras — no cambia nada en el resultado España→Japón.

## Evidencias

| Archivo | Qué muestra |
|---------|------------|
| `evidence-01-detection-output.png` | Salida del script: jgarcia marcado, mlopez suprimido |
| `evidence-02-script-code.png` | Lógica de detección con implementación de Haversine |
| `evidence-03-geoip-databases.png` | Bases de datos MaxMind GeoLite2 instaladas en el servidor Wazuh |
