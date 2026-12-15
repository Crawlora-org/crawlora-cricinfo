import os

from crawlora_cricinfo import CricinfoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CricinfoClient(api_key=api_key) as client:
    teams = client.teams()
    print('teams', teams)
    records_index = client.records_index()
    print('records_index', records_index)
