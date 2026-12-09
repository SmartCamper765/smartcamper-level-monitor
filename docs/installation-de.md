# Installation (Vorschau)

Noch keine veröffentlichte Beta. Die folgenden Schritte sind für eine später freigegebene Testinstallation vorgesehen, nicht für das produktive System.

1. In HACS das Repository https://github.com/SmartCamper765/smartcamper-level-monitor als benutzerdefiniertes Repository der Kategorie Integration hinzufügen.
2. Nach Freigabe die veröffentlichte Testversion installieren und Home Assistant neu starten.
3. Bluetooth aktivieren und einen verbindungsfähigen Bluetooth-Adapter oder ESPHome-Proxy bereitstellen.
4. Das erkannte RVLevel-Gerät unter Geräte und Dienste konfigurieren. Tatsächlichen Radstand und beide Spurweiten in Zentimetern eingeben.
5. Die Messsitzung per Schalter starten. Die Hersteller-App vorher schließen.
6. Erst nach Richtungsprüfung den Sensor auf einer unabhängig überprüften ebenen Referenz kalibrieren.
7. Die [Dashboard-Ressource](dashboard.md) manuell einrichten.

Die Messsitzung endet automatisch nach zehn Minuten. Die vier optionalen Radhebesensoren bleiben bis zur Hardware- und Geometrieprüfung deaktiviert.

Bei fehlender Verbindung keine alten Messwerte verwenden. Zum Entfernen die Integration entladen/entfernen und die manuell registrierte Dashboard-Ressource löschen.

[Hardware-Abnahme](hardware-test-de.md)
