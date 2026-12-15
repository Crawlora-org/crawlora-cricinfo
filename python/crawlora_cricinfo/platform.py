"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CricinfoClient(CrawloraClient):
    """Synchronous ESPNcricinfo API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cricinfo-python/0.1.0')
        super().__init__(*args, **kwargs)

    def ball_by_ball(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-ball-by-ball', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def commentary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-commentary', params, response_type=response_type, timeout=timeout, headers=headers)

    def grounds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-grounds', params, response_type=response_type, timeout=timeout, headers=headers)

    def live_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-live-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    def match(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-match', params, response_type=response_type, timeout=timeout, headers=headers)

    def match_impact_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-match-impact-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def match_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-match-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-records', params, response_type=response_type, timeout=timeout, headers=headers)

    def records_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-records-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def rss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-rss', params, response_type=response_type, timeout=timeout, headers=headers)

    def scores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-scores', params, response_type=response_type, timeout=timeout, headers=headers)

    def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-series', params, response_type=response_type, timeout=timeout, headers=headers)

    def squads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-squads', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-story', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-team-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-venue', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-venue-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cricinfo-videos', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCricinfoClient(AsyncCrawloraClient):
    """Asynchronous ESPNcricinfo API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cricinfo-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def ball_by_ball(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-ball-by-ball', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def commentary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-commentary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def grounds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-grounds', params, response_type=response_type, timeout=timeout, headers=headers)

    async def live_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-live-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-match', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match_impact_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-match-impact-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-match-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-records', params, response_type=response_type, timeout=timeout, headers=headers)

    async def records_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-records-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-rss', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-scores', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-series', params, response_type=response_type, timeout=timeout, headers=headers)

    async def squads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-squads', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-story', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-team-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-venue', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-venue-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    async def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cricinfo-videos', params, response_type=response_type, timeout=timeout, headers=headers)
