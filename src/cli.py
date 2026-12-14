#!/usr/bin/env python3
import argparse
import yaml
import time
from core import SNMPCollector
from triage import HealthAnalyzer
from reporter import Reporter

def main():
    parser = argparse.ArgumentParser(description="Switch-Sentry NOC Monitor")
    subparsers = parser.add_subparsers(dest="command")
    
    monitor_parser = subparsers.add_parser("monitor")
    monitor_parser.add_argument("--config", default="config.yaml")
    
    args = parser.parse_args()

    if args.command == "monitor":
        try:
            with open(args.config, 'r') as f:
                config = yaml.safe_load(f)
        except FileNotFoundError:
            print(f"Error: {args.config} not found.")
            return

        while True:
            for dev in config['devices']:
                collector = SNMPCollector(dev['ip'], dev['community'])
                raw_data = collector.fetch_bulk()
                issues = HealthAnalyzer.analyze_interfaces(raw_data, dev.get('thresholds', {}))
                
                Reporter.to_console(dev['hostname'], issues)
                if issues and 'slack_webhook' in config['global']:
                    Reporter.send_webhook(config['global']['slack_webhook'], dev['hostname'], issues)
            
            time.sleep(config['global'].get('interval', 60))

if __name__ == "__main__":
    main()