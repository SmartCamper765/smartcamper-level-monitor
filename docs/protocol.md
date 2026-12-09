# RVS01 protocol notes

Source: [Libell Xparkle codec](https://github.com/moggleif/libell/blob/main/src/sensor/xparkleProtocol.ts) and [sensor](https://github.com/moggleif/libell/blob/main/src/sensor/xparkleSensor.ts), MIT.

Service FFF0, live characteristic FFF2 (GATT read, not notification). Bytes 0 and 3 are direction flags; bytes 1–2 and 4–5 are big-endian unsigned hundredths of a degree; byte 6 is battery percent. Positive pitch means front high; positive roll means left low. Verify both signs on the Berger hardware before showing wheel guidance.

Libell reports a physical Xparkle unit allows live reads without password. Start with read-only polling; no automatic configuration writes, zeroing or password commands. Berger compatibility remains unverified. Prefer an on-demand session to avoid unnecessary battery drain. Tests use synthetic packets, not captured Berger measurements.
