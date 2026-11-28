# Sicce ContrAll for Home Assistant

<img src="logo.png" alt="Sicce Studio" width="96" align="right">

This custom component brings Sicce ContrAll cloud-connected devices into Home
Assistant. It signs in using the same email address and password as ContrAll
and uses production API locations found in ContrAll 2.33
(`sicce.thingscloud.it/api`, `/mobile/login`, `/v2/settings`,
`/v2/pauseDevice`) rather than an unverified BLE protocol.

> [!WARNING]
> Diese frühe Version verwendet die Sicce-Cloud-API. Die Steuerung einer Pumpe
> kann Wasserbewegung sofort verändern. Teste neue Automationen zunächst bei
> Anwesenheit und verwende keine kritischen Sicherheitsfunktionen als alleinige
> Home-Assistant-Automation.

## Funktionen

- Entdeckung aller zum ContrAll-Konto gehörenden Cloud-Geräte
- Pumpenleistung, Eco- und Pause-Leistung, wenn vom Controller gemeldet
- Pause-/Feed-Modus über den aus der App belegten ContrAll-v2-Befehl
- Modus-, Energie- und Halb-Leistungs-Steuerung, sofern unterstützt
- Temperatur-, Status- und Firmware-Entitäten
- Robustes dynamisches Feld-Mapping für verschiedene Sicce-Produktfamilien
- Sicherer Fallback auf die bestätigte Geräteantwort, wenn ein Controller
  keine separate Settings-Route anbietet
- eigener **Sicce Studio**-Eintrag in der Home-Assistant-Seitenleiste mit
  Pumpensteuerung und Statusübersicht

## Installation

Copy `custom_components/sicce_contrall` to Home Assistant's
`config/custom_components/` directory and restart Home Assistant. Then add
**Sicce ContrAll** in *Settings → Devices & services*.

Use the email address and password of your ContrAll account. The integration
logs in via the mobile API when Home Assistant starts; credentials are never
written to logs. Treat Home Assistant configuration backups as sensitive,
because config-entry credentials are included. The default API URL is already
set.

Ausführliche Hinweise: [Einrichtung](docs/SETUP.md),
[Architektur](docs/ARCHITECTURE.md) und
[Protokollstand](docs/PROTOCOL_RESEARCH.md).

## Sicce Studio Dashboard

Eine Vectra-Studio-inspirierte, dunkle Home-Assistant-Oberfläche mit
Seitenmenü, großer Flow-Anzeige und Schnellaktionen ist als
[Sicce Studio Dashboard](docs/DASHBOARD.md) enthalten.
Es umfasst auch einen sicheren Pause-/Wiederanlauf-Timer.

Ab Version 0.3.0 liefert die Integration außerdem das direkt integrierte
[Sicce Studio Seitenleisten-Panel](docs/PANEL.md). Nach einem vollständigen
Home-Assistant-Neustart erscheint es automatisch in der linken Seitenleiste;
kein YAML-Import ist erforderlich.

## Entitäten

The component discovers fields returned by each controller, so it works across
the supported pump, heater and controller families without inventing controls
for a device that does not offer them:

- pump speed, Eco speed and pause speed numbers (when supplied by the cloud)
- pause/feed-mode switch (`/v2/pauseDevice`)
- Eco/half-power switches and mode selector where the device reports them
- temperature, status and firmware sensors
- per-device refresh button

Devices are polled every 30 seconds. A command is followed by a refresh;
Home Assistant only presents controls whose matching field was returned by
the controller.

## Protokollgrenze

The APK shows that Bluetooth is used for setup/discovery, while the ongoing
controller interface uses ThingsCloud. This component deliberately does not
attempt to send guessed BLE writes to a water pump. Capturing one authenticated
ContrAll session for a specific model would allow remaining controller request
bodies and responses to be verified.

## Entwicklung

```sh
python -m compileall custom_components/sicce_contrall
git diff --check
```

Siehe auch [CONTRIBUTING.md](CONTRIBUTING.md).

## Aquarium Design 0.4.0

Diese Version verwendet die gemeinsame Aquarium-Designsprache 0.2.0 mit Hell-/Dunkelmodus, türkisem Akzent, einheitlichen Karten und mindestens 44 Pixel hohen Standardbedienelementen. Die Gestaltung ist im Paket enthalten; kein Zugriff auf eine zentrale Website ist erforderlich. Vorhandene Gerätefunktionen und Freigabegrenzen gelten weiter. Nach dem Update Home Assistant vollständig neu starten und die Ansicht neu laden. ESP-Oberflächen benötigen die zugehörige neue Firmware; ein HA-Update flasht keinen ESP automatisch.
