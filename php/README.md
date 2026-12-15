# Crawlora ESPNcricinfo API client for PHP (`crawlora/cricinfo`)

This PHP package calls Crawlora's hosted ESPNcricinfo API at `https://api.crawlora.net/api/v1`. It exposes 25 endpoints covering cricket scores, match commentary, calendars, teams, and records. It does not call or scrape ESPNcricinfo directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-pricing)

## Install

```sh
composer require crawlora/cricinfo
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Cricinfo\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("cricinfo-teams", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 25 API operations.

## Supported ESPNcricinfo API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-cricinfo). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md).
