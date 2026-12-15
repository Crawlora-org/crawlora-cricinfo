# crawlora-cricinfo — ESPNcricinfo API client for Python

Python client for Crawlora's hosted ESPNcricinfo API. It exposes 25 API endpoints covering cricket scores, match commentary, calendars, teams, and records. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-homepage); the package does not run a browser or scrape
ESPNcricinfo locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
ESPNcricinfo or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-pricing)

## Install

```sh
python -m pip install crawlora-cricinfo
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_cricinfo import CricinfoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CricinfoClient(api_key=api_key) as client:
    result_1 = client.teams()
    print(result_1)
    result_2 = client.records_index()
    print(result_2)
```

The package also exports `Client` as an alias for `CricinfoClient`. Operation
methods are available directly in snake_case and through the `cricinfo`
group. The async package client is `AsyncCricinfoClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_cricinfo import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.teams()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/examples/python.py) for a complete usage example.

## Supported ESPNcricinfo API endpoints

This package exposes every route below through direct snake_case methods and the `cricinfo` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cricinfo/ball-by-ball` | `cricinfo-ball-by-ball` | Get a bounded Cricinfo ball-by-ball window |
| `GET` | `/cricinfo/calendar` | `cricinfo-calendar` | Get the Cricinfo international calendar |
| `GET` | `/cricinfo/commentary` | `cricinfo-commentary` | Get Cricinfo match commentary |
| `GET` | `/cricinfo/grounds` | `cricinfo-grounds` | List Cricinfo grounds |
| `GET` | `/cricinfo/live` | `cricinfo-live-matches` | Get Cricinfo live matches |
| `GET` | `/cricinfo/match` | `cricinfo-match` | Get a Cricinfo match scorecard |
| `GET` | `/cricinfo/match-impact-player` | `cricinfo-match-impact-player` | Get Cricinfo match impact-player ratings |
| `GET` | `/cricinfo/match-statistics` | `cricinfo-match-statistics` | Get Cricinfo match statistics |
| `GET` | `/cricinfo/news` | `cricinfo-news` | Get latest Cricinfo news |
| `GET` | `/cricinfo/photos` | `cricinfo-photos` | Get latest Cricinfo photos |
| `GET` | `/cricinfo/rankings` | `cricinfo-rankings` | Get ICC rankings from Cricinfo |
| `GET` | `/cricinfo/records` | `cricinfo-records` | Get a Cricinfo record table |
| `GET` | `/cricinfo/records/index` | `cricinfo-records-index` | List Cricinfo records catalog |
| `GET` | `/cricinfo/rss` | `cricinfo-rss` | Read a Cricinfo RSS feed |
| `GET` | `/cricinfo/scores` | `cricinfo-scores` | Get current Cricinfo match scores |
| `GET` | `/cricinfo/series` | `cricinfo-series` | Get a Cricinfo series schedule and standings |
| `GET` | `/cricinfo/squads` | `cricinfo-squads` | Get a Cricinfo team squad |
| `GET` | `/cricinfo/stats` | `cricinfo-stats` | Query Cricinfo Statsguru |
| `GET` | `/cricinfo/story` | `cricinfo-story` | Get a Cricinfo story |
| `GET` | `/cricinfo/team` | `cricinfo-team` | Get a Cricinfo team profile |
| `GET` | `/cricinfo/team/schedule` | `cricinfo-team-schedule` | Get a Cricinfo team match schedule |
| `GET` | `/cricinfo/teams` | `cricinfo-teams` | List Cricinfo teams |
| `GET` | `/cricinfo/venue` | `cricinfo-venue` | Get a Cricinfo cricket-ground profile |
| `GET` | `/cricinfo/venue/matches` | `cricinfo-venue-matches` | Get matches at a Cricinfo venue |
| `GET` | `/cricinfo/videos` | `cricinfo-videos` | Get Cricinfo videos |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
