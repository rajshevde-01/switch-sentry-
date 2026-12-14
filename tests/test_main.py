import unittest
from unittest.mock import patch, MagicMock
from src.triage import HealthAnalyzer

class TestSwitchSentry(unittest.TestCase):
    def test_analyzer_detects_errors(self):
        mock_data = {
            '1': {
                'ifName': 'GigabitEthernet0/1',
                'ifOperStatus': 1,
                'ifInErrors': 50,
                'ifOutErrors': 0
            }
        }
        issues = HealthAnalyzer.analyze_interfaces(mock_data, {})
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0]['interface'], 'GigabitEthernet0/1')
        self.assertIn('50', issues[0]['details'])

    def test_analyzer_healthy_port(self):
        mock_data = {
            '1': {
                'ifName': 'GigabitEthernet0/1',
                'ifOperStatus': 1,
                'ifInErrors': 0,
                'ifOutErrors': 0
            }
        }
        issues = HealthAnalyzer.analyze_interfaces(mock_data, {})
        self.assertEqual(len(issues), 0)

if __name__ == '__main__':
    unittest.main()