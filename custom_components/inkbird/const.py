"""Constants for the INKBIRD Bluetooth integration."""

DOMAIN = "inkbird"

CONF_DEVICE_TYPE = "device_type"
CONF_DEVICE_DATA = "device_data"
CONF_COLLECT_BATTERY = "collect_battery"
CONF_BATTERY_INTERVAL = "battery_interval"
DEFAULT_BATTERY_INTERVAL = 10  # minutes
MIN_BATTERY_INTERVAL = 5
MAX_BATTERY_INTERVAL = 120
BBQ_DEVICE_TYPES = {"iBBQ-1", "iBBQ-2", "iBBQ-4", "iBBQ-6"}
