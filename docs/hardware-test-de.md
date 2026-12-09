# Hardware-Abnahme: Berger SmartLevel RVS01

Nur in einer freigegebenen Testumgebung durchführen. Keine produktive Installation allein aufgrund bestandener CI-Tests.

## Vorbereitung

- Wohnmobil sicher abstellen und gegen Wegrollen sichern.
- Berger-App schließen, um konkurrierende BLE-Verbindungen zu vermeiden.
- Tatsächlichen Radstand und Spurweiten vorne/hinten zwischen Radmitten ermitteln; keine Außenabmessungen verwenden.
- Radhebesensoren bis zur geometrischen Validierung deaktiviert lassen.

## Messprotokoll

| Prüfung | Soll | Ist / Ergebnis |
|---|---|---|
| Bluetooth-Erkennung | RVLevel-Gerät mit FFF0 | |
| Messbetrieb starten | Gültige Werte über FFF2 | |
| Längsneigung | Front höher = positiver Winkel | |
| Querneigung | Rechts höher = positiver Winkel | |
| Batterie | Plausibler Prozentwert, Vergleich mit App | |
| Nullstellung | Beide korrigierten Winkel nahe null | |
| Neustart | Kalibrierung und Geometrie erhalten | |
| Verbindungsverlust | Werte nicht verfügbar | |
| Wiederverbindung | Neue Messwerte ohne manuelle Neueinrichtung | |
| Messbetrieb beenden | BLE-Verbindung getrennt | |
| Zeitlimit | Automatisches Ende nach zehn Minuten | |

Winkelrichtung zunächst am losen Sensor mit bekannter Orientierung prüfen, ohne das Fahrzeug anzuheben. Anschließend die Einbaulage mit einer unabhängigen Wasserwaage vergleichen. Keine Fahrzeugbewegung allein anhand experimenteller Messwerte durchführen.

Radhebeangaben sind geometrische Schätzwerte, keine Freigabe für Hebe- oder Rangierarbeiten. Ergebnisse mit Datum, Firmware, HA-Version und Proxy-Typ dokumentieren; keine individuellen MAC-Adressen veröffentlichen.
