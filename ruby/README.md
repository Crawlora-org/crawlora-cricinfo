# Crawlora ESPNcricinfo API client for Ruby (`crawlora-cricinfo`)

This Ruby gem calls Crawlora's hosted ESPNcricinfo API at `https://api.crawlora.net/api/v1`. It exposes 25 endpoints covering cricket scores, match commentary, calendars, teams, and records; it does not call or scrape ESPNcricinfo directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-pricing)

## Install

```ruby
gem "crawlora-cricinfo"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/cricinfo"

client = Crawlora::Cricinfo::Client.new
result = client.request("cricinfo-teams", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 25 API operations.

```ruby
client = Crawlora::Cricinfo::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported ESPNcricinfo API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-cricinfo) for account setup, the API operation reference, and release history.
