# Crawlora ESPNcricinfo JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `25`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cricinfo | `cricinfo.ballByBall` | `cricinfo-ball-by-ball` | `GET /cricinfo/ball-by-ball` | `url` (query string required) | `ApiKeyAuth` | `CricinfoBallByBallResponse` |  |
| cricinfo | `cricinfo.calendar` | `cricinfo-calendar` | `GET /cricinfo/calendar` | none | `ApiKeyAuth` | `CricinfoCalendarResponse` |  |
| cricinfo | `cricinfo.commentary` | `cricinfo-commentary` | `GET /cricinfo/commentary` | `url` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `CricinfoCommentaryResponse` |  |
| cricinfo | `cricinfo.grounds` | `cricinfo-grounds` | `GET /cricinfo/grounds` | `limit` (query number) | `ApiKeyAuth` | `CricinfoGroundsResponse` |  |
| cricinfo | `cricinfo.liveMatches` | `cricinfo-live-matches` | `GET /cricinfo/live` | none | `ApiKeyAuth` | `CricinfoLiveMatchesResponse` |  |
| cricinfo | `cricinfo.match` | `cricinfo-match` | `GET /cricinfo/match` | `url` (query string required) | `ApiKeyAuth` | `CricinfoMatchResponse` |  |
| cricinfo | `cricinfo.matchImpactPlayer` | `cricinfo-match-impact-player` | `GET /cricinfo/match-impact-player` | `url` (query string required) | `ApiKeyAuth` | `CricinfoMatchImpactPlayerResponse` |  |
| cricinfo | `cricinfo.matchStatistics` | `cricinfo-match-statistics` | `GET /cricinfo/match-statistics` | `url` (query string required) | `ApiKeyAuth` | `CricinfoMatchStatisticsResponse` |  |
| cricinfo | `cricinfo.news` | `cricinfo-news` | `GET /cricinfo/news` | `limit` (query number) | `ApiKeyAuth` | `CricinfoNewsResponse` |  |
| cricinfo | `cricinfo.photos` | `cricinfo-photos` | `GET /cricinfo/photos` | `limit` (query number) | `ApiKeyAuth` | `CricinfoPhotosResponse` |  |
| cricinfo | `cricinfo.rankings` | `cricinfo-rankings` | `GET /cricinfo/rankings` | `url` (query string required) | `ApiKeyAuth` | `CricinfoRankingsResponse` |  |
| cricinfo | `cricinfo.records` | `cricinfo-records` | `GET /cricinfo/records` | `record` (query string required)<br>`class` (query 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 8 \| 9 \| 10 \| 11 \| 12 \| 20 \| 21 \| 22 \| 23 required)<br>`id` (query string required)<br>`type` (query string required)<br>`current` (query string) | `ApiKeyAuth` | `CricinfoRecordsResponse` |  |
| cricinfo | `cricinfo.recordsIndex` | `cricinfo-records-index` | `GET /cricinfo/records/index` | none | `ApiKeyAuth` | `CricinfoRecordsIndexResponse` |  |
| cricinfo | `cricinfo.rss` | `cricinfo-rss` | `GET /cricinfo/rss` | `url` (query string required) | `ApiKeyAuth` | `CricinfoRssResponse` |  |
| cricinfo | `cricinfo.scores` | `cricinfo-scores` | `GET /cricinfo/scores` | none | `ApiKeyAuth` | `CricinfoScoresResponse` |  |
| cricinfo | `cricinfo.series` | `cricinfo-series` | `GET /cricinfo/series` | `series_id` (query string required) | `ApiKeyAuth` | `CricinfoSeriesResponse` |  |
| cricinfo | `cricinfo.squads` | `cricinfo-squads` | `GET /cricinfo/squads` | `url` (query string required) | `ApiKeyAuth` | `CricinfoSquadsResponse` |  |
| cricinfo | `cricinfo.stats` | `cricinfo-stats` | `GET /cricinfo/stats` | `class` (query 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 8 \| 9 \| 10 \| 11 \| 12 \| 20 \| 21 \| 22 \| 23 required)<br>`type` (query "batting" \| "bowling" \| "fielding" \| "allround" \| "fow" \| "team" \| "official" \| "aggregate" required)<br>`player` (query string)<br>`team` (query string)<br>`opposition` (query string)<br>`host` (query string)<br>`ground` (query string)<br>`season` (query string)<br>`span_min` (query string)<br>`span_max` (query string)<br>`view` (query "innings" \| "match" \| "series" \| "ground" \| "host" \| "opposition" \| "year" \| "season")<br>`orderby` (query string)<br>`orderby_desc` (query boolean)<br>`limit` (query number) | `ApiKeyAuth` | `CricinfoStatsResponse` |  |
| cricinfo | `cricinfo.story` | `cricinfo-story` | `GET /cricinfo/story` | `url` (query string required) | `ApiKeyAuth` | `CricinfoStoryResponse` |  |
| cricinfo | `cricinfo.team` | `cricinfo-team` | `GET /cricinfo/team` | `url` (query string required) | `ApiKeyAuth` | `CricinfoTeamResponse` |  |
| cricinfo | `cricinfo.teamSchedule` | `cricinfo-team-schedule` | `GET /cricinfo/team/schedule` | `url` (query string required) | `ApiKeyAuth` | `CricinfoTeamScheduleResponse` |  |
| cricinfo | `cricinfo.teams` | `cricinfo-teams` | `GET /cricinfo/teams` | none | `ApiKeyAuth` | `CricinfoTeamsResponse` |  |
| cricinfo | `cricinfo.venue` | `cricinfo-venue` | `GET /cricinfo/venue` | `url` (query string required) | `ApiKeyAuth` | `CricinfoVenueResponse` |  |
| cricinfo | `cricinfo.venueMatches` | `cricinfo-venue-matches` | `GET /cricinfo/venue/matches` | `url` (query string required) | `ApiKeyAuth` | `CricinfoVenueMatchesResponse` |  |
| cricinfo | `cricinfo.videos` | `cricinfo-videos` | `GET /cricinfo/videos` | `limit` (query number) | `ApiKeyAuth` | `CricinfoVideosResponse` |  |
