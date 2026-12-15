# ESPNcricinfo clients for Crawlora

Official Crawlora client packages for the hosted ESPNcricinfo API. Access 25 API endpoints covering cricket scores, match commentary, calendars, teams, and records from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape ESPNcricinfo locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by ESPNcricinfo or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/cricinfo`](javascript/README.md)
- Python: [`crawlora-cricinfo`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-cricinfo`](go.mod)
- Ruby: [`crawlora-cricinfo`](ruby/README.md)
- Java: [`net.crawlora:crawlora-cricinfo:0.1.0`](java/README.md)
- PHP: [`crawlora/cricinfo`](php/README.md)
- Rust: [`crawlora-cricinfo`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 25 selected public ESPNcricinfo API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
