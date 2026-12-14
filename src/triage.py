class HealthAnalyzer:
    """Analyzes raw SNMP data for anomalies."""

    @staticmethod
    def analyze_interfaces(data, thresholds):
        issues = []
        for idx, stats in data.items():
            ifName = str(stats.get('ifName', idx))
            
            # Check for operational status (1 is Up)
            status = int(stats.get('ifOperStatus', 0))
            
            # Check for Errors
            in_errors = int(stats.get('ifInErrors', 0))
            out_errors = int(stats.get('ifOutErrors', 0))
            
            if in_errors > 0 or out_errors > 0:
                issues.append({
                    'interface': ifName,
                    'type': 'INTERFACE_ERRORS',
                    'severity': 'WARNING',
                    'details': f"Inbound Errors: {in_errors}, Outbound Errors: {out_errors}"
                })
            
            # Flap detection logic (ifLastChange is sysUpTime at time of last change)
            # In production, this would compare against a baseline sysUpTime
            
        return issues