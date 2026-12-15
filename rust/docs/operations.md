# Crawlora ESPNcricinfo Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `25`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cricinfo | `cricinfo.ball_by_ball` | `cricinfo-ball-by-ball` | `GET /cricinfo/ball-by-ball` | `url` (query String required) | `ApiKeyAuth` | `CricinfoBallByBallResponse` |  |
| cricinfo | `cricinfo.calendar` | `cricinfo-calendar` | `GET /cricinfo/calendar` | none | `ApiKeyAuth` | `CricinfoCalendarResponse` |  |
| cricinfo | `cricinfo.commentary` | `cricinfo-commentary` | `GET /cricinfo/commentary` | `url` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `CricinfoCommentaryResponse` |  |
| cricinfo | `cricinfo.grounds` | `cricinfo-grounds` | `GET /cricinfo/grounds` | `limit` (query i64) | `ApiKeyAuth` | `CricinfoGroundsResponse` |  |
| cricinfo | `cricinfo.live_matches` | `cricinfo-live-matches` | `GET /cricinfo/live` | none | `ApiKeyAuth` | `CricinfoLiveMatchesResponse` |  |
| cricinfo | `cricinfo.match_` | `cricinfo-match` | `GET /cricinfo/match` | `url` (query String required) | `ApiKeyAuth` | `CricinfoMatchResponse` |  |
| cricinfo | `cricinfo.match_impact_player` | `cricinfo-match-impact-player` | `GET /cricinfo/match-impact-player` | `url` (query String required) | `ApiKeyAuth` | `CricinfoMatchImpactPlayerResponse` |  |
| cricinfo | `cricinfo.match_statistics` | `cricinfo-match-statistics` | `GET /cricinfo/match-statistics` | `url` (query String required) | `ApiKeyAuth` | `CricinfoMatchStatisticsResponse` |  |
| cricinfo | `cricinfo.news` | `cricinfo-news` | `GET /cricinfo/news` | `limit` (query i64) | `ApiKeyAuth` | `CricinfoNewsResponse` |  |
| cricinfo | `cricinfo.photos` | `cricinfo-photos` | `GET /cricinfo/photos` | `limit` (query i64) | `ApiKeyAuth` | `CricinfoPhotosResponse` |  |
| cricinfo | `cricinfo.rankings` | `cricinfo-rankings` | `GET /cricinfo/rankings` | `url` (query String required) | `ApiKeyAuth` | `CricinfoRankingsResponse` |  |
| cricinfo | `cricinfo.records` | `cricinfo-records` | `GET /cricinfo/records` | `record` (query String required)<br>`class` (query String enum{1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23} required)<br>`id` (query String required)<br>`type` (query String required)<br>`current` (query String) | `ApiKeyAuth` | `CricinfoRecordsResponse` |  |
| cricinfo | `cricinfo.records_index` | `cricinfo-records-index` | `GET /cricinfo/records/index` | none | `ApiKeyAuth` | `CricinfoRecordsIndexResponse` |  |
| cricinfo | `cricinfo.rss` | `cricinfo-rss` | `GET /cricinfo/rss` | `url` (query String required) | `ApiKeyAuth` | `CricinfoRssResponse` |  |
| cricinfo | `cricinfo.scores` | `cricinfo-scores` | `GET /cricinfo/scores` | none | `ApiKeyAuth` | `CricinfoScoresResponse` |  |
| cricinfo | `cricinfo.series` | `cricinfo-series` | `GET /cricinfo/series` | `series_id` (query String required) | `ApiKeyAuth` | `CricinfoSeriesResponse` |  |
| cricinfo | `cricinfo.squads` | `cricinfo-squads` | `GET /cricinfo/squads` | `url` (query String required) | `ApiKeyAuth` | `CricinfoSquadsResponse` |  |
| cricinfo | `cricinfo.stats` | `cricinfo-stats` | `GET /cricinfo/stats` | `class` (query String enum{1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23} required)<br>`type` (query String enum{batting, bowling, fielding, allround, fow, team, official, aggregate} required)<br>`player` (query String)<br>`team` (query String)<br>`opposition` (query String)<br>`host` (query String)<br>`ground` (query String)<br>`season` (query String)<br>`span_min` (query String)<br>`span_max` (query String)<br>`view` (query String enum{innings, match, series, ground, host, opposition, year, season})<br>`orderby` (query String)<br>`orderby_desc` (query bool)<br>`limit` (query i64) | `ApiKeyAuth` | `CricinfoStatsResponse` |  |
| cricinfo | `cricinfo.story` | `cricinfo-story` | `GET /cricinfo/story` | `url` (query String required) | `ApiKeyAuth` | `CricinfoStoryResponse` |  |
| cricinfo | `cricinfo.team` | `cricinfo-team` | `GET /cricinfo/team` | `url` (query String required) | `ApiKeyAuth` | `CricinfoTeamResponse` |  |
| cricinfo | `cricinfo.team_schedule` | `cricinfo-team-schedule` | `GET /cricinfo/team/schedule` | `url` (query String required) | `ApiKeyAuth` | `CricinfoTeamScheduleResponse` |  |
| cricinfo | `cricinfo.teams` | `cricinfo-teams` | `GET /cricinfo/teams` | none | `ApiKeyAuth` | `CricinfoTeamsResponse` |  |
| cricinfo | `cricinfo.venue` | `cricinfo-venue` | `GET /cricinfo/venue` | `url` (query String required) | `ApiKeyAuth` | `CricinfoVenueResponse` |  |
| cricinfo | `cricinfo.venue_matches` | `cricinfo-venue-matches` | `GET /cricinfo/venue/matches` | `url` (query String required) | `ApiKeyAuth` | `CricinfoVenueMatchesResponse` |  |
| cricinfo | `cricinfo.videos` | `cricinfo-videos` | `GET /cricinfo/videos` | `limit` (query i64) | `ApiKeyAuth` | `CricinfoVideosResponse` |  |
