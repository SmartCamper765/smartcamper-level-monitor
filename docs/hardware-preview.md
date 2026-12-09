# Hardware preview handoff

Candidate commit: `42081b0faf9b47735f16c467cd80dafedb764de7` (all four CI workflows passed). This is not a released beta.

Use a separate Home Assistant test instance with a connectable Bluetooth adapter or dedicated ESPHome proxy. Do not modify the production instance. Copy the candidate integration directory into custom_components, restart the test instance, and follow [hardware acceptance](hardware-test-de.md). Record HA version, sensor firmware, connection path, signed pitch/roll, battery, disconnect/reconnect, session timeout, and calibration after restart. Do not publish device MAC addresses. Keep wheel lift sensors disabled until geometry and sign conventions are verified.

Release gate: review hardware results before tagging or publishing a beta. No production installation authorized.
