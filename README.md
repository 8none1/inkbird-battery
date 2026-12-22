# inkbird with iBBQ battery

HA 2026.12.2's core `inkbird` integration with a patched, bundled copy of
`inkbird-ble` 1.7.1. Adds an opt-in "Also collect battery" option for iBBQ probes:
while the probe is broadcasting, HA connects every N minutes (default 10), logs in on
fff2, writes `08 24 00 00 00 00` to fff5, reads the `0x24` reply on fff1, disconnects.

Install: copy `custom_components/inkbird` to `/config/custom_components/inkbird` and
restart HA. Remove that directory and restart to go back to core.

Battery % is a linear current/max voltage ratio for now; enable debug logging for
`custom_components.inkbird` to see the raw replies for calibration.
