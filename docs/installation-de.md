# Installation

Alpha 3 wurde mit dem Berger SmartLevel RVS01 praktisch getestet. Die Stable-Version befindet sich in Vorbereitung. Verwende nur freigegebene Releases.

1. In HACS das Repository https://github.com/SmartCamper765/smartcamper-level-monitor als benutzerdefiniertes Repository der Kategorie Integration hinzufügen.
2. Die gewünschte freigegebene Version installieren und Home Assistant neu starten.
3. Bluetooth aktivieren und einen verbindungsfähigen Bluetooth-Adapter oder ESPHome-Proxy bereitstellen.
4. Das erkannte RVLevel-Gerät unter Geräte und Dienste konfigurieren. Tatsächlichen Radstand und beide Spurweiten in Zentimetern eingeben.
5. Die Messsitzung per Schalter starten. Die Hersteller-App vorher schließen.
6. Erst nach Richtungsprüfung den Sensor auf einer unabhängig überprüften ebenen Referenz kalibrieren.
7. Die [Dashboard-Ressource](dashboard.md) prüfen und bei Bedarf manuell einrichten. Der Stable-Kandidat versucht die automatische Registrierung im Speichermodus.

Die Messsitzung endet automatisch nach zehn Minuten. Die vier optionalen Radhebesensoren bleiben bis zur Hardware- und Geometrieprüfung deaktiviert.

Die Vergleichshöhe der Auffahrkeile im Karteneditor einstellen. Sie ist keine Sicherheitsfreigabe. Nur im Stand messen und die physische Neigungsrichtung unabhängig überprüfen.

Bei fehlender Verbindung keine alten Messwerte verwenden. Zum Entfernen die Integration entladen/entfernen und die manuell registrierte Dashboard-Ressource löschen.

[Hardware-Abnahme](hardware-test-de.md)
