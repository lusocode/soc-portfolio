# 01 · Password Spray Detection Lab

**[EN]** · [ES](#01--password-spray-detection-lab-1)

## What this is

A password spray attack hits many accounts with the same password instead of hammering one account with many passwords. That matters because most lockout policies only watch per-account failure counts — spray flies under the radar while brute force trips the alarm.

This project simulates that attack from scratch and catches it in Wazuh.

## Lab

| | |
|---|---|
| SIEM | Wazuh 4.14 · Ubuntu 24.04 ARM64 |
| Endpoint | Windows 11 Pro ARM64 · agent v4.14.7 |
| Network | Isolated UTM virtual network |
| Simulation | `net use` via PowerShell — no extra tools |

## Attack technique

**MITRE ATT&CK T1110.003 — Password Spraying**

One password, eight accounts, under two minutes. The goal is to stay below the lockout threshold on each account while still getting coverage across the user base.

## How the detection works

Wazuh picks up Windows Event ID 4625 (logon failure) for every attempt. The pattern that signals spray — versus a user mistyping their password — is seeing 4625 fire across different `targetUserName` values in a short window, all from the same source.

| Field | Value | What it tells you |
|-------|-------|-------------------|
| `EventID` | 4625 | Logon failed |
| `logonType` | 3 | Network logon, not interactive |
| `subStatus` | 0xC000006A | Wrong password — user exists |
| `status` | 0xC000006D | General logon failure |
| `authenticationPackageName` | NTLM | Protocol |
| `firedtimes` | 8 | Same rule fired 8 times |

The `subStatus` field is worth pausing on. `0xC000006A` means the username is valid but the password is wrong. If it were `0xC0000064`, the account doesn't exist at all — that's enumeration, not spray. This one field tells you whether the attacker already knows who they're targeting.

## Wazuh rule

```
Rule ID:    60122
Level:      5
Groups:     windows, windows_security, authentication_failed
Compliance: PCI-DSS 10.2.4 / 10.2.5 · HIPAA 164.312.b · NIST AU.14 / AC.7
```

## What I did

1. Set up the Wazuh agent on the Windows 11 endpoint
2. Turned on logon auditing (success + failure) through `gpedit.msc`
3. Created 8 local accounts with realistic names: `jgarcia`, `mlopez`, `aperez`, `rmartin`, `cfernandez`, `dsanchez`, `lrodriguez`, `admin_svc`
4. Ran `net use \\127.0.0.1\ipc$` against each account with the same wrong password, back to back, within about 2 minutes
5. Checked Wazuh Threat Hunting with filter `rule.id: 60122` and confirmed 8 hits
6. Opened the event detail to verify the subStatus and confirm this was spray, not brute force

## Evidence

| File | What it shows |
|------|--------------|
| `evidence-01-threat-hunting.png` | 8 rule 60122 hits in a 2-minute window |
| `evidence-02-event-detail.png` | Event fields: targetUserName, subStatus, logonType |
| `evidence-03-agent-active.png` | windows-victim agent active in Wazuh |

## What I took away

Per-account lockout doesn't stop this. The spread is horizontal, not vertical, so each account only sees one failed attempt. Detection needs to look across accounts, not just at one.

The `subStatus` field is the clearest indicator in the raw event. If I were writing a custom Wazuh rule, I'd use `0xC000006A` plus a count threshold across distinct `targetUserName` values in a rolling window.

---

<a name="01--password-spray-detection-lab-1"></a>
# 01 · Password Spray Detection Lab

**[ES]** · [EN](#01--password-spray-detection-lab)

## Sobre qué trata

Un ataque de password spray prueba la misma contraseña contra muchas cuentas en lugar de atacar una sola cuenta con muchas contraseñas. Eso importa porque la mayoría de las políticas de bloqueo solo miran los fallos por cuenta individual — el spray pasa desapercibido donde la fuerza bruta dispara la alarma.

Este proyecto simula ese ataque desde cero y lo detecta con Wazuh.

## Laboratorio

| | |
|---|---|
| SIEM | Wazuh 4.14 · Ubuntu 24.04 ARM64 |
| Endpoint | Windows 11 Pro ARM64 · agente v4.14.7 |
| Red | Red virtual aislada en UTM |
| Simulación | `net use` desde PowerShell, sin herramientas extra |

## Técnica de ataque

**MITRE ATT&CK T1110.003 — Password Spraying**

Una contraseña, ocho cuentas, en menos de dos minutos. El objetivo es mantenerse por debajo del umbral de bloqueo en cada cuenta mientras se cubre el mayor número de usuarios posible.

## Cómo funciona la detección

Wazuh recoge el Event ID 4625 de Windows (fallo de inicio de sesión) por cada intento. El patrón que delata el spray — frente a un usuario que escribe mal su contraseña — es ver el 4625 dispararse sobre distintos valores de `targetUserName` en poco tiempo, todos desde el mismo origen.

| Campo | Valor | Qué indica |
|-------|-------|------------|
| `EventID` | 4625 | Inicio de sesión fallido |
| `logonType` | 3 | Inicio de sesión de red, no interactivo |
| `subStatus` | 0xC000006A | Contraseña incorrecta — el usuario existe |
| `status` | 0xC000006D | Error genérico de inicio de sesión |
| `authenticationPackageName` | NTLM | Protocolo |
| `firedtimes` | 8 | La misma regla se disparó 8 veces |

El campo `subStatus` merece atención. `0xC000006A` significa que el usuario es válido pero la contraseña es incorrecta. Si fuera `0xC0000064`, la cuenta no existiría — eso sería enumeración, no spray. Este campo solo dice si el atacante ya sabe a quién está apuntando.

## Regla Wazuh

```
Rule ID:    60122
Level:      5
Grupos:     windows, windows_security, authentication_failed
Compliance: PCI-DSS 10.2.4 / 10.2.5 · HIPAA 164.312.b · NIST AU.14 / AC.7
```

## Qué hice

1. Instalé el agente Wazuh en el endpoint Windows 11
2. Activé la auditoría de inicio de sesión (éxito + fallo) desde `gpedit.msc`
3. Creé 8 cuentas locales con nombres realistas: `jgarcia`, `mlopez`, `aperez`, `rmartin`, `cfernandez`, `dsanchez`, `lrodriguez`, `admin_svc`
4. Ejecuté `net use \\127.0.0.1\ipc$` contra cada cuenta con la misma contraseña incorrecta, una tras otra, en menos de 2 minutos
5. Revisé Wazuh Threat Hunting con el filtro `rule.id: 60122` y confirmé 8 hits
6. Abrí el detalle del evento para verificar el subStatus y confirmar que era spray, no fuerza bruta

## Evidencias

| Archivo | Qué muestra |
|---------|------------|
| `evidence-01-threat-hunting.png` | 8 hits de la regla 60122 en ventana de 2 minutos |
| `evidence-02-event-detail.png` | Campos del evento: targetUserName, subStatus, logonType |
| `evidence-03-agent-active.png` | Agente windows-victim activo en Wazuh |

## Lo que me llevo

Lo que hace difícil de detectar el password spray es que, visto desde una sola cuenta, parece ruido normal. Un fallo de inicio de sesión no es nada — los usuarios se equivocan a diario con su contraseña. El ataque solo se vuelve visible cuando amplías el foco y miras el patrón entre cuentas: ocho usuarios distintos, mismo origen, misma ventana de dos minutos, todos fallando con el mismo código de error.

Por eso el campo subStatus importa más que el número de intentos. 0xC000006A significa que la contraseña era incorrecta pero el usuario sí existe — es decir, quien mandó esas peticiones ya sabía de antemano qué cuentas hay en el sistema. Eso no es un empleado con el teclado bloqueado. Es alguien que investigó antes de atacar.

Si tuviera que escribir una regla de detección propia, buscaría cinco o más eventos 4625 en menos de 60 segundos donde subStatus sea 0xC000006A y aparezcan al menos tres valores distintos de targetUserName. Esa combinación no es una coincidencia.
