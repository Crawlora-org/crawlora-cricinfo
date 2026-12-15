# ESPNcricinfo API endpoint reference and client usage

This reference lists all 25 public ESPNcricinfo API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/cricinfo`, `crawlora-cricinfo`, and `crawlora-cricinfo` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape ESPNcricinfo locally; Crawlora is independent from and not endorsed by ESPNcricinfo or its owners.

The package tracks the public API contract revision `sha256:48bff2c2701b05378d4065929e1394c420ad0a347b9ef78f68131e37abe98be2` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `cricinfo`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `ballByBall` | `ball_by_ball` | `cricinfo.ball_by_ball` | `GET /cricinfo/ball-by-ball` | `url` (query, required) | Get a bounded Cricinfo ball-by-ball window |
| `calendar` | `calendar` | `cricinfo.calendar` | `GET /cricinfo/calendar` | — | Get the Cricinfo international calendar |
| `commentary` | `commentary` | `cricinfo.commentary` | `GET /cricinfo/commentary` | `url` (query, required), `limit` (query, optional) | Get Cricinfo match commentary |
| `grounds` | `grounds` | `cricinfo.grounds` | `GET /cricinfo/grounds` | `limit` (query, optional) | List Cricinfo grounds |
| `liveMatches` | `live_matches` | `cricinfo.live_matches` | `GET /cricinfo/live` | — | Get Cricinfo live matches |
| `match` | `match` | `cricinfo.match_` | `GET /cricinfo/match` | `url` (query, required) | Get a Cricinfo match scorecard |
| `matchImpactPlayer` | `match_impact_player` | `cricinfo.match_impact_player` | `GET /cricinfo/match-impact-player` | `url` (query, required) | Get Cricinfo match impact-player ratings |
| `matchStatistics` | `match_statistics` | `cricinfo.match_statistics` | `GET /cricinfo/match-statistics` | `url` (query, required) | Get Cricinfo match statistics |
| `news` | `news` | `cricinfo.news` | `GET /cricinfo/news` | `limit` (query, optional) | Get latest Cricinfo news |
| `photos` | `photos` | `cricinfo.photos` | `GET /cricinfo/photos` | `limit` (query, optional) | Get latest Cricinfo photos |
| `rankings` | `rankings` | `cricinfo.rankings` | `GET /cricinfo/rankings` | `url` (query, required) | Get ICC rankings from Cricinfo |
| `records` | `records` | `cricinfo.records` | `GET /cricinfo/records` | `record` (query, required), `class` (query, required; values: `1`, `2`, `3`, `4`, `5`, `6`, `8`, `9`, `10`, `11`, `12`, `20`, `21`, `22`, `23`), `id` (query, required), `type` (query, required), `current` (query, optional) | Get a Cricinfo record table |
| `recordsIndex` | `records_index` | `cricinfo.records_index` | `GET /cricinfo/records/index` | — | List Cricinfo records catalog |
| `rss` | `rss` | `cricinfo.rss` | `GET /cricinfo/rss` | `url` (query, required) | Read a Cricinfo RSS feed |
| `scores` | `scores` | `cricinfo.scores` | `GET /cricinfo/scores` | — | Get current Cricinfo match scores |
| `series` | `series` | `cricinfo.series` | `GET /cricinfo/series` | `series_id` (query, required) | Get a Cricinfo series schedule and standings |
| `squads` | `squads` | `cricinfo.squads` | `GET /cricinfo/squads` | `url` (query, required) | Get a Cricinfo team squad |
| `stats` | `stats` | `cricinfo.stats` | `GET /cricinfo/stats` | `class` (query, required; values: `1`, `2`, `3`, `4`, `5`, `6`, `8`, `9`, `10`, `11`, `12`, `20`, `21`, `22`, `23`), `type` (query, required; values: `batting`, `bowling`, `fielding`, `allround`, `fow`, `team`, `official`, `aggregate`), `player` (query, optional), `team` (query, optional), `opposition` (query, optional), `host` (query, optional), `ground` (query, optional), `season` (query, optional), `span_min` (query, optional), `span_max` (query, optional), `view` (query, optional; values: `innings`, `match`, `series`, `ground`, `host`, `opposition`, `year`, `season`), `orderby` (query, optional), `orderby_desc` (query, optional), `limit` (query, optional) | Query Cricinfo Statsguru |
| `story` | `story` | `cricinfo.story` | `GET /cricinfo/story` | `url` (query, required) | Get a Cricinfo story |
| `team` | `team` | `cricinfo.team` | `GET /cricinfo/team` | `url` (query, required) | Get a Cricinfo team profile |
| `teams` | `teams` | `cricinfo.teams` | `GET /cricinfo/teams` | — | List Cricinfo teams |
| `teamSchedule` | `team_schedule` | `cricinfo.team_schedule` | `GET /cricinfo/team/schedule` | `url` (query, required) | Get a Cricinfo team match schedule |
| `venue` | `venue` | `cricinfo.venue` | `GET /cricinfo/venue` | `url` (query, required) | Get a Cricinfo cricket-ground profile |
| `venueMatches` | `venue_matches` | `cricinfo.venue_matches` | `GET /cricinfo/venue/matches` | `url` (query, required) | Get matches at a Cricinfo venue |
| `videos` | `videos` | `cricinfo.videos` | `GET /cricinfo/videos` | `limit` (query, optional) | Get Cricinfo videos |

## Client forms

- JavaScript: import `CricinfoClient` (also exported as `Client`) from `@crawlora-org/cricinfo`; use `new CricinfoClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CricinfoClient` (also exported as `Client`) from `crawlora_cricinfo`; use `with CricinfoClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCricinfoClient`, used with `async with` and `await`.
- Rust: add `crawlora-cricinfo` with Cargo; import `Client` and the generated operation parameter struct, then call `client.cricinfo.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
