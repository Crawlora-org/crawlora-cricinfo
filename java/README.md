# Crawlora ESPNcricinfo API client for Java

The official Java client for Crawlora's hosted ESPNcricinfo API. It exposes 25 endpoints covering cricket scores, match commentary, calendars, teams, and records. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-cricinfo</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-console) to get an API key.

```java
import net.crawlora.cricinfo.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.teams(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported ESPNcricinfo API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cricinfo/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-cricinfo)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=cricinfo-java-api-docs)
