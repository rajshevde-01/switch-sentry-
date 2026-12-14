import json
import requests
from rich.console import Console
from rich.table import Table

console = Console()

class Reporter:
    @staticmethod
    def to_console(target, issues):
        if not issues:
            console.print(f"[green]✔[/green] {target}: All interfaces healthy.")
            return

        table = Table(title=f"Issues Found on {target}")
        table.add_column("Interface", style="cyan")
        table.add_column("Type", style="magenta")
        table.add_column("Severity", style="red")
        table.add_column("Details")

        for issue in issues:
            table.add_row(
                issue['interface'], 
                issue['type'], 
                issue['severity'], 
                issue['details']
            )
        console.print(table)

    @staticmethod
    def send_webhook(url, target, issues):
        if not url or not issues:
            return
        payload = {
            "text": f"🚨 Switch-Sentry Alert: {target}",
            "attachments": [{
                "color": "danger",
                "fields": [{"title": i['interface'], "value": i['details']} for i in issues]
            }]
        }
        try:
            requests.post(url, json=payload, timeout=5)
        except Exception as e:
            console.print(f"[red]Failed to send alert: {e}[/red]")