# SmartCamper Level Monitor

![SmartCamper Level Monitor](assets/logo.svg)

Digitale Bluetooth-Wasserwaage für Wohnmobile in Home Assistant. Entwickelt und praktisch getestet mit dem Berger SmartLevel RVS01 (Firmware 1.00).

## Funktionen

- Live-Messung über Bluetooth, auch über ESPHome-Bluetooth-Proxys.
- Längs- und Querneigung sowie Batteriestand.
- Individuelle Fahrzeugmaße und Nullpunktkalibrierung.
- Berechnete Anhebehöhen für alle vier Räder (optionale Sensoren).
- Eigenes Dashboard im SmartCamper-Design.
- Messbetrieb mit automatischer Abschaltung nach zehn Minuten.
- Automatische Wiederverbindungsversuche und Anzeige fehlender Messwerte.
- Eigenes Integrationslogo.

## Installation und Dokumentation

- [Installation auf Deutsch](docs/installation-de.md)
- [Installation auf Englisch](docs/installation-en.md)
- [Dashboard-Konfiguration](docs/dashboard.md)
- [Praxistest und Sensorausrichtung](docs/hardware-test-de.md)
- [Bluetooth-Protokoll](docs/protocol.md)

Die Anhebehöhen sind rechnerische Schätzwerte. Vor der Nutzung die Sensorausrichtung am stehenden Fahrzeug prüfen.

## Entwicklung

Automatisierte Python-, Home-Assistant-, HACS- und Chromium-Tests finden sich unter Actions.

Das Bluetooth-Protokoll basiert auf Erkenntnissen des Projekts [Libell](https://github.com/moggleif/libell). MIT-Lizenz; Lizenzhinweise unter LICENSES.
