# Switch-Sentry

**Switch-Sentry** is a high-performance NOC tool designed to monitor network interface health across multi-vendor environments using SNMPv2c/v3. It focuses on identifying 'silent' failures like CRC errors and intermittent port flapping that traditional up/down monitoring might miss.

## Features
- **Interface Error Tracking**: Monitors `ifInErrors` and `ifOutErrors` to detect faulty cabling or optics.
- **Flap Detection**: Tracks `ifLastChange` to identify ports cycling between up/down states.
- **Bandwidth Analysis**: Calculates real-time utilization percentages based on `ifSpeed` and octet counters.
- **Multi-Vendor Support**: Uses standard MIB-II OIDs compatible with Cisco, Juniper, Arista, and HP.
- **Alerting**: Supports Slack webhooks and JSON logging for SIEM integration.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Configure your devices in `config.yaml`.
3. Run the monitor: `python src/cli.py monitor --config config.yaml`

## CLI Usage
```bash
# Single check of all devices
python src/cli.py check --target 192.168.1.1 --community public

# Continuous monitoring mode
python src/cli.py monitor --interval 60
```