package net.crawlora.cricinfo;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the ESPNcricinfo endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 25;
    public static final List<String> OPERATION_IDS = List.of(
            "cricinfo-ball-by-ball",
            "cricinfo-calendar",
            "cricinfo-commentary",
            "cricinfo-grounds",
            "cricinfo-live-matches",
            "cricinfo-match",
            "cricinfo-match-impact-player",
            "cricinfo-match-statistics",
            "cricinfo-news",
            "cricinfo-photos",
            "cricinfo-rankings",
            "cricinfo-records",
            "cricinfo-records-index",
            "cricinfo-rss",
            "cricinfo-scores",
            "cricinfo-series",
            "cricinfo-squads",
            "cricinfo-stats",
            "cricinfo-story",
            "cricinfo-team",
            "cricinfo-team-schedule",
            "cricinfo-teams",
            "cricinfo-venue",
            "cricinfo-venue-matches",
            "cricinfo-videos"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("cricinfo-ball-by-ball", new Operation("cricinfo-ball-by-ball", "GET", "/cricinfo/ball-by-ball", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-calendar", new Operation("cricinfo-calendar", "GET", "/cricinfo/calendar", Map.of(), List.of("application/json")));
        operations.put("cricinfo-commentary", new Operation("cricinfo-commentary", "GET", "/cricinfo/commentary", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-grounds", new Operation("cricinfo-grounds", "GET", "/cricinfo/grounds", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-live-matches", new Operation("cricinfo-live-matches", "GET", "/cricinfo/live", Map.of(), List.of("application/json")));
        operations.put("cricinfo-match", new Operation("cricinfo-match", "GET", "/cricinfo/match", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-match-impact-player", new Operation("cricinfo-match-impact-player", "GET", "/cricinfo/match-impact-player", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-match-statistics", new Operation("cricinfo-match-statistics", "GET", "/cricinfo/match-statistics", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-news", new Operation("cricinfo-news", "GET", "/cricinfo/news", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-photos", new Operation("cricinfo-photos", "GET", "/cricinfo/photos", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-rankings", new Operation("cricinfo-rankings", "GET", "/cricinfo/rankings", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-records", new Operation("cricinfo-records", "GET", "/cricinfo/records", Map.ofEntries(Map.entry("record", new Param("record", "query", true, "string", List.of(), "csv")), Map.entry("class", new Param("class", "query", true, "integer", List.of("1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", true, "string", List.of(), "csv")), Map.entry("current", new Param("current", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-records-index", new Operation("cricinfo-records-index", "GET", "/cricinfo/records/index", Map.of(), List.of("application/json")));
        operations.put("cricinfo-rss", new Operation("cricinfo-rss", "GET", "/cricinfo/rss", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-scores", new Operation("cricinfo-scores", "GET", "/cricinfo/scores", Map.of(), List.of("application/json")));
        operations.put("cricinfo-series", new Operation("cricinfo-series", "GET", "/cricinfo/series", Map.ofEntries(Map.entry("series_id", new Param("series_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-squads", new Operation("cricinfo-squads", "GET", "/cricinfo/squads", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-stats", new Operation("cricinfo-stats", "GET", "/cricinfo/stats", Map.ofEntries(Map.entry("class", new Param("class", "query", true, "integer", List.of("1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"), "csv")), Map.entry("type", new Param("type", "query", true, "string", List.of("batting", "bowling", "fielding", "allround", "fow", "team", "official", "aggregate"), "csv")), Map.entry("player", new Param("player", "query", false, "string", List.of(), "csv")), Map.entry("team", new Param("team", "query", false, "string", List.of(), "csv")), Map.entry("opposition", new Param("opposition", "query", false, "string", List.of(), "csv")), Map.entry("host", new Param("host", "query", false, "string", List.of(), "csv")), Map.entry("ground", new Param("ground", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("span_min", new Param("span_min", "query", false, "string", List.of(), "csv")), Map.entry("span_max", new Param("span_max", "query", false, "string", List.of(), "csv")), Map.entry("view", new Param("view", "query", false, "string", List.of("innings", "match", "series", "ground", "host", "opposition", "year", "season"), "csv")), Map.entry("orderby", new Param("orderby", "query", false, "string", List.of(), "csv")), Map.entry("orderby_desc", new Param("orderby_desc", "query", false, "boolean", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-story", new Operation("cricinfo-story", "GET", "/cricinfo/story", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-team", new Operation("cricinfo-team", "GET", "/cricinfo/team", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-team-schedule", new Operation("cricinfo-team-schedule", "GET", "/cricinfo/team/schedule", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-teams", new Operation("cricinfo-teams", "GET", "/cricinfo/teams", Map.of(), List.of("application/json")));
        operations.put("cricinfo-venue", new Operation("cricinfo-venue", "GET", "/cricinfo/venue", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-venue-matches", new Operation("cricinfo-venue-matches", "GET", "/cricinfo/venue/matches", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cricinfo-videos", new Operation("cricinfo-videos", "GET", "/cricinfo/videos", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown ESPNcricinfo operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object ballByBall(Map<String, ?> params) { return request("cricinfo-ball-by-ball", params); }
    public Object calendar(Map<String, ?> params) { return request("cricinfo-calendar", params); }
    public Object commentary(Map<String, ?> params) { return request("cricinfo-commentary", params); }
    public Object grounds(Map<String, ?> params) { return request("cricinfo-grounds", params); }
    public Object liveMatches(Map<String, ?> params) { return request("cricinfo-live-matches", params); }
    public Object match(Map<String, ?> params) { return request("cricinfo-match", params); }
    public Object matchImpactPlayer(Map<String, ?> params) { return request("cricinfo-match-impact-player", params); }
    public Object matchStatistics(Map<String, ?> params) { return request("cricinfo-match-statistics", params); }
    public Object news(Map<String, ?> params) { return request("cricinfo-news", params); }
    public Object photos(Map<String, ?> params) { return request("cricinfo-photos", params); }
    public Object rankings(Map<String, ?> params) { return request("cricinfo-rankings", params); }
    public Object records(Map<String, ?> params) { return request("cricinfo-records", params); }
    public Object recordsIndex(Map<String, ?> params) { return request("cricinfo-records-index", params); }
    public Object rss(Map<String, ?> params) { return request("cricinfo-rss", params); }
    public Object scores(Map<String, ?> params) { return request("cricinfo-scores", params); }
    public Object series(Map<String, ?> params) { return request("cricinfo-series", params); }
    public Object squads(Map<String, ?> params) { return request("cricinfo-squads", params); }
    public Object stats(Map<String, ?> params) { return request("cricinfo-stats", params); }
    public Object story(Map<String, ?> params) { return request("cricinfo-story", params); }
    public Object team(Map<String, ?> params) { return request("cricinfo-team", params); }
    public Object teamSchedule(Map<String, ?> params) { return request("cricinfo-team-schedule", params); }
    public Object teams(Map<String, ?> params) { return request("cricinfo-teams", params); }
    public Object venue(Map<String, ?> params) { return request("cricinfo-venue", params); }
    public Object venueMatches(Map<String, ?> params) { return request("cricinfo-venue-matches", params); }
    public Object videos(Map<String, ?> params) { return request("cricinfo-videos", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
