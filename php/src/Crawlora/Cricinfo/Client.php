<?php

declare(strict_types=1);

namespace Crawlora\Cricinfo;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'cricinfo';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 25;
    public const OPERATION_IDS = ["cricinfo-ball-by-ball", "cricinfo-calendar", "cricinfo-commentary", "cricinfo-grounds", "cricinfo-live-matches", "cricinfo-match", "cricinfo-match-impact-player", "cricinfo-match-statistics", "cricinfo-news", "cricinfo-photos", "cricinfo-rankings", "cricinfo-records", "cricinfo-records-index", "cricinfo-rss", "cricinfo-scores", "cricinfo-series", "cricinfo-squads", "cricinfo-stats", "cricinfo-story", "cricinfo-team", "cricinfo-team-schedule", "cricinfo-teams", "cricinfo-venue", "cricinfo-venue-matches", "cricinfo-videos"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"cricinfo-ball-by-ball": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-ball-by-ball", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/india-in-new-zealand-2026-27-1539421/new-zealand-vs-india-5th-odi-1539441/full-scorecard"}], "path": "/cricinfo/ball-by-ball", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-calendar": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-calendar", "method": "GET", "params": [], "path": "/cricinfo/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-commentary": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-commentary", "method": "GET", "params": [{"description": "Canonical Cricinfo full-scorecard or live-score URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/ahmad-shah-abdali-4-day-tournament-2026-1551329/maiwand-champions-vs-mah-e-par-stars-1st-match-1551332/live-cricket-score"}, {"description": "Maximum commentary entries returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cricinfo/commentary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-grounds": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-grounds", "method": "GET", "params": [{"description": "Maximum featured grounds returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/grounds", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-live-matches": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-live-matches", "method": "GET", "params": [], "path": "/cricinfo/live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-match": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match", "method": "GET", "params": [{"description": "Canonical Cricinfo full-scorecard or live-cricket-score URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/caribbean-premier-league-2026-1534175/trinbago-knight-riders-vs-barbados-tridents-19th-match-1534197/full-scorecard"}], "path": "/cricinfo/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-match-impact-player": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match-impact-player", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/england-in-australia-2026-27-1528677/australia-vs-england-2nd-odi-1528704/full-scorecard"}], "path": "/cricinfo/match-impact-player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-match-statistics": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match-statistics", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/india-in-new-zealand-2026-27-1539421/new-zealand-vs-india-5th-odi-1539441/full-scorecard"}], "path": "/cricinfo/match-statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-news": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-news", "method": "GET", "params": [{"description": "Maximum stories returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-photos": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-photos", "method": "GET", "params": [{"description": "Maximum photos returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-rankings": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-rankings", "method": "GET", "params": [{"description": "Canonical Cricinfo rankings URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/rankings/content/page/211271.html"}], "path": "/cricinfo/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-records": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-records", "method": "GET", "params": [{"description": "Relative Statsguru record path", "in": "query", "name": "record", "required": true, "type": "string", "x-example": "batting/most_runs_career.html"}, {"description": "Record match-class. Allowed values: 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23", "enum": [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23], "in": "query", "name": "class", "required": true, "type": "integer", "x-example": 1}, {"description": "Numeric record subject identifier, such as a team id or a year", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6"}, {"description": "Record subject type, such as team or year", "in": "query", "name": "type", "required": true, "type": "string", "x-example": "team"}, {"description": "Record currentness selector", "in": "query", "name": "current", "type": "string", "x-example": "2"}], "path": "/cricinfo/records", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "record", "required": true, "type": "string"}, {"enum": ["1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"], "in": "query", "name": "class", "required": true, "type": "integer"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "current", "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-records-index": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-records-index", "method": "GET", "params": [], "path": "/cricinfo/records/index", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-rss": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-rss", "method": "GET", "params": [{"description": "Official Cricinfo RSS feed URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/rss/content/feeds/news/0.xml"}], "path": "/cricinfo/rss", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-scores": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-scores", "method": "GET", "params": [], "path": "/cricinfo/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-series": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-series", "method": "GET", "params": [{"description": "Slug-and-ID portion of a canonical series URL", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "indian-premier-league-2024-1410320"}], "path": "/cricinfo/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-squads": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-squads", "method": "GET", "params": [{"description": "Canonical Cricinfo team profile URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/squads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-stats": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-stats", "method": "GET", "params": [{"description": "Statsguru match-class. Allowed values: 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23", "enum": [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23], "in": "query", "name": "class", "required": true, "type": "integer", "x-example": 1}, {"description": "Statsguru statistic family", "enum": ["batting", "bowling", "fielding", "allround", "fow", "team", "official", "aggregate"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "batting"}, {"description": "Numeric Cricinfo player identifier", "in": "query", "name": "player", "type": "string", "x-example": "45789"}, {"description": "Numeric Cricinfo team identifier", "in": "query", "name": "team", "type": "string", "x-example": "6"}, {"description": "Numeric opposition team identifier", "in": "query", "name": "opposition", "type": "string", "x-example": "2"}, {"description": "Numeric host-country identifier", "in": "query", "name": "host", "type": "string", "x-example": "6"}, {"description": "Numeric ground identifier", "in": "query", "name": "ground", "type": "string", "x-example": "713"}, {"description": "Season formatted as YYYY or YYYY/YY", "in": "query", "name": "season", "type": "string", "x-example": "2025"}, {"description": "Statsguru starting date", "in": "query", "name": "span_min", "type": "string", "x-example": "01 Jan 2020"}, {"description": "Statsguru ending date", "in": "query", "name": "span_max", "type": "string", "x-example": "31 Dec 2025"}, {"description": "Statsguru table view", "enum": ["innings", "match", "series", "ground", "host", "opposition", "year", "season"], "in": "query", "name": "view", "type": "string", "x-example": "innings"}, {"description": "Statsguru sort column", "in": "query", "name": "orderby", "type": "string", "x-example": "runs"}, {"description": "Sort descending when true", "in": "query", "name": "orderby_desc", "type": "boolean", "x-example": true}, {"description": "Maximum rows returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cricinfo/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"], "in": "query", "name": "class", "required": true, "type": "integer"}, {"enum": ["batting", "bowling", "fielding", "allround", "fow", "team", "official", "aggregate"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "player", "type": "string"}, {"in": "query", "name": "team", "type": "string"}, {"in": "query", "name": "opposition", "type": "string"}, {"in": "query", "name": "host", "type": "string"}, {"in": "query", "name": "ground", "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "span_min", "type": "string"}, {"in": "query", "name": "span_max", "type": "string"}, {"enum": ["innings", "match", "series", "ground", "host", "opposition", "year", "season"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "orderby", "type": "string"}, {"in": "query", "name": "orderby_desc", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-story": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-story", "method": "GET", "params": [{"description": "Canonical Cricinfo story, report, preview, or live-blog URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/story/lutho-sipamla-ruled-out-of-namibia-tri-series-with-hamstring-injury-1552225"}], "path": "/cricinfo/story", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-team": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-team", "method": "GET", "params": [{"description": "Canonical Cricinfo team profile URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-team-schedule", "method": "GET", "params": [{"description": "Canonical Cricinfo team URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/team/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-teams": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-teams", "method": "GET", "params": [], "path": "/cricinfo/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-venue": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-venue", "method": "GET", "params": [{"description": "Canonical Cricinfo cricket-ground URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/cricket-grounds/wankhede-stadium-mumbai-58324"}], "path": "/cricinfo/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-venue-matches": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-venue-matches", "method": "GET", "params": [{"description": "Canonical Cricinfo cricket-ground URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/cricket-grounds/wankhede-stadium-mumbai-58324"}], "path": "/cricinfo/venue/matches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-videos": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-videos", "method": "GET", "params": [{"description": "Maximum videos returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-cricinfo-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function ball_by_ball(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-ball-by-ball", $params, $responseType);
    }
    public function calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-calendar", $params, $responseType);
    }
    public function commentary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-commentary", $params, $responseType);
    }
    public function grounds(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-grounds", $params, $responseType);
    }
    public function live_matches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-live-matches", $params, $responseType);
    }
    public function match(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-match", $params, $responseType);
    }
    public function match_impact_player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-match-impact-player", $params, $responseType);
    }
    public function match_statistics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-match-statistics", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-news", $params, $responseType);
    }
    public function photos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-photos", $params, $responseType);
    }
    public function rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-rankings", $params, $responseType);
    }
    public function records(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-records", $params, $responseType);
    }
    public function records_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-records-index", $params, $responseType);
    }
    public function rss(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-rss", $params, $responseType);
    }
    public function scores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-scores", $params, $responseType);
    }
    public function series(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-series", $params, $responseType);
    }
    public function squads(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-squads", $params, $responseType);
    }
    public function stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-stats", $params, $responseType);
    }
    public function story(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-story", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-team", $params, $responseType);
    }
    public function team_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-team-schedule", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-teams", $params, $responseType);
    }
    public function venue(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-venue", $params, $responseType);
    }
    public function venue_matches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-venue-matches", $params, $responseType);
    }
    public function videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cricinfo-videos", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
