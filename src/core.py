import time
from pysnmp.hlapi import *

class SNMPCollector:
    """Handles SNMP polling for interface statistics."""
    
    OIDS = {
        'ifName': '1.3.6.1.2.1.31.1.1.1.1',
        'ifOperStatus': '1.3.6.1.2.1.2.2.1.8',
        'ifInErrors': '1.3.6.1.2.1.2.2.1.14',
        'ifOutErrors': '1.3.6.1.2.1.2.2.1.20',
        'ifLastChange': '1.3.6.1.2.1.2.2.1.9'
    }

    def __init__(self, target, community, port=161):
        self.target = target
        self.community = community
        self.port = port

    def fetch_bulk(self):
        """Fetches interface table data using GetBulk."""
        results = {}
        for name, oid in self.OIDS.items():
            iterator = nextCmd(
                SnmpEngine(),
                CommunityData(self.community),
                UdpTransportTarget((self.target, self.port)),
                ContextData(),
                ObjectType(ObjectIdentity(oid)),
                lexicographicMode=False
            )
            
            for errorIndication, errorStatus, errorIndex, varBinds in iterator:
                if errorIndication:
                    break
                for varBind in varBinds:
                    idx = str(varBind[0]).split('.')[-1]
                    val = varBind[1]
                    if idx not in results: results[idx] = {}
                    results[idx][name] = val
        return results