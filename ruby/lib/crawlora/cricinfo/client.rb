require "json"
require "net/http"
require "uri"

module Crawlora
  module Cricinfo
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"cricinfo-ball-by-ball": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-ball-by-ball", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/india-in-new-zealand-2026-27-1539421/new-zealand-vs-india-5th-odi-1539441/full-scorecard"}], "path": "/cricinfo/ball-by-ball", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-calendar": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-calendar", "method": "GET", "params": [], "path": "/cricinfo/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-commentary": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-commentary", "method": "GET", "params": [{"description": "Canonical Cricinfo full-scorecard or live-score URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/ahmad-shah-abdali-4-day-tournament-2026-1551329/maiwand-champions-vs-mah-e-par-stars-1st-match-1551332/live-cricket-score"}, {"description": "Maximum commentary entries returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cricinfo/commentary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-grounds": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-grounds", "method": "GET", "params": [{"description": "Maximum featured grounds returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/grounds", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-live-matches": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-live-matches", "method": "GET", "params": [], "path": "/cricinfo/live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-match": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match", "method": "GET", "params": [{"description": "Canonical Cricinfo full-scorecard or live-cricket-score URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/caribbean-premier-league-2026-1534175/trinbago-knight-riders-vs-barbados-tridents-19th-match-1534197/full-scorecard"}], "path": "/cricinfo/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-match-impact-player": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match-impact-player", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/england-in-australia-2026-27-1528677/australia-vs-england-2nd-odi-1528704/full-scorecard"}], "path": "/cricinfo/match-impact-player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-match-statistics": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-match-statistics", "method": "GET", "params": [{"description": "Canonical Cricinfo match URL (full-scorecard, live-cricket-score or any match tab)", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/series/india-in-new-zealand-2026-27-1539421/new-zealand-vs-india-5th-odi-1539441/full-scorecard"}], "path": "/cricinfo/match-statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-news": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-news", "method": "GET", "params": [{"description": "Maximum stories returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-photos": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-photos", "method": "GET", "params": [{"description": "Maximum photos returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-rankings": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-rankings", "method": "GET", "params": [{"description": "Canonical Cricinfo rankings URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/rankings/content/page/211271.html"}], "path": "/cricinfo/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-records": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-records", "method": "GET", "params": [{"description": "Relative Statsguru record path", "in": "query", "name": "record", "required": true, "type": "string", "x-example": "batting/most_runs_career.html"}, {"description": "Record match-class. Allowed values: 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23", "enum": [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23], "in": "query", "name": "class", "required": true, "type": "integer", "x-example": 1}, {"description": "Numeric record subject identifier, such as a team id or a year", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6"}, {"description": "Record subject type, such as team or year", "in": "query", "name": "type", "required": true, "type": "string", "x-example": "team"}, {"description": "Record currentness selector", "in": "query", "name": "current", "type": "string", "x-example": "2"}], "path": "/cricinfo/records", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "record", "required": true, "type": "string"}, {"enum": ["1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"], "in": "query", "name": "class", "required": true, "type": "integer"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "current", "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-records-index": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-records-index", "method": "GET", "params": [], "path": "/cricinfo/records/index", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-rss": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-rss", "method": "GET", "params": [{"description": "Official Cricinfo RSS feed URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/rss/content/feeds/news/0.xml"}], "path": "/cricinfo/rss", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-scores": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-scores", "method": "GET", "params": [], "path": "/cricinfo/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-series": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-series", "method": "GET", "params": [{"description": "Slug-and-ID portion of a canonical series URL", "in": "query", "name": "series_id", "required": true, "type": "string", "x-example": "indian-premier-league-2024-1410320"}], "path": "/cricinfo/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-squads": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-squads", "method": "GET", "params": [{"description": "Canonical Cricinfo team profile URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/squads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-stats": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-stats", "method": "GET", "params": [{"description": "Statsguru match-class. Allowed values: 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23", "enum": [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23], "in": "query", "name": "class", "required": true, "type": "integer", "x-example": 1}, {"description": "Statsguru statistic family", "enum": ["batting", "bowling", "fielding", "allround", "fow", "team", "official", "aggregate"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "batting"}, {"description": "Numeric Cricinfo player identifier", "in": "query", "name": "player", "type": "string", "x-example": "45789"}, {"description": "Numeric Cricinfo team identifier", "in": "query", "name": "team", "type": "string", "x-example": "6"}, {"description": "Numeric opposition team identifier", "in": "query", "name": "opposition", "type": "string", "x-example": "2"}, {"description": "Numeric host-country identifier", "in": "query", "name": "host", "type": "string", "x-example": "6"}, {"description": "Numeric ground identifier", "in": "query", "name": "ground", "type": "string", "x-example": "713"}, {"description": "Season formatted as YYYY or YYYY/YY", "in": "query", "name": "season", "type": "string", "x-example": "2025"}, {"description": "Statsguru starting date", "in": "query", "name": "span_min", "type": "string", "x-example": "01 Jan 2020"}, {"description": "Statsguru ending date", "in": "query", "name": "span_max", "type": "string", "x-example": "31 Dec 2025"}, {"description": "Statsguru table view", "enum": ["innings", "match", "series", "ground", "host", "opposition", "year", "season"], "in": "query", "name": "view", "type": "string", "x-example": "innings"}, {"description": "Statsguru sort column", "in": "query", "name": "orderby", "type": "string", "x-example": "runs"}, {"description": "Sort descending when true", "in": "query", "name": "orderby_desc", "type": "boolean", "x-example": true}, {"description": "Maximum rows returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cricinfo/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["1", "2", "3", "4", "5", "6", "8", "9", "10", "11", "12", "20", "21", "22", "23"], "in": "query", "name": "class", "required": true, "type": "integer"}, {"enum": ["batting", "bowling", "fielding", "allround", "fow", "team", "official", "aggregate"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "player", "type": "string"}, {"in": "query", "name": "team", "type": "string"}, {"in": "query", "name": "opposition", "type": "string"}, {"in": "query", "name": "host", "type": "string"}, {"in": "query", "name": "ground", "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "span_min", "type": "string"}, {"in": "query", "name": "span_max", "type": "string"}, {"enum": ["innings", "match", "series", "ground", "host", "opposition", "year", "season"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "orderby", "type": "string"}, {"in": "query", "name": "orderby_desc", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cricinfo-story": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-story", "method": "GET", "params": [{"description": "Canonical Cricinfo story, report, preview, or live-blog URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/story/lutho-sipamla-ruled-out-of-namibia-tri-series-with-hamstring-injury-1552225"}], "path": "/cricinfo/story", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-team": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-team", "method": "GET", "params": [{"description": "Canonical Cricinfo team profile URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-team-schedule", "method": "GET", "params": [{"description": "Canonical Cricinfo team URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/team/india-6"}], "path": "/cricinfo/team/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-teams": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-teams", "method": "GET", "params": [], "path": "/cricinfo/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cricinfo-venue": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-venue", "method": "GET", "params": [{"description": "Canonical Cricinfo cricket-ground URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/cricket-grounds/wankhede-stadium-mumbai-58324"}], "path": "/cricinfo/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-venue-matches": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-venue-matches", "method": "GET", "params": [{"description": "Canonical Cricinfo cricket-ground URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.cricinfo.com/cricket-grounds/wankhede-stadium-mumbai-58324"}], "path": "/cricinfo/venue/matches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cricinfo-videos": {"bodyParam": null, "bodyRequired": false, "id": "cricinfo-videos", "method": "GET", "params": [{"description": "Maximum videos returned, from 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cricinfo/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["cricinfo-ball-by-ball", "cricinfo-calendar", "cricinfo-commentary", "cricinfo-grounds", "cricinfo-live-matches", "cricinfo-match", "cricinfo-match-impact-player", "cricinfo-match-statistics", "cricinfo-news", "cricinfo-photos", "cricinfo-rankings", "cricinfo-records", "cricinfo-records-index", "cricinfo-rss", "cricinfo-scores", "cricinfo-series", "cricinfo-squads", "cricinfo-stats", "cricinfo-story", "cricinfo-team", "cricinfo-team-schedule", "cricinfo-teams", "cricinfo-venue", "cricinfo-venue-matches", "cricinfo-videos"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-cricinfo-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('ball_by_ball') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-ball-by-ball', params, response_type: response_type)
      end
      define_method('calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-calendar', params, response_type: response_type)
      end
      define_method('commentary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-commentary', params, response_type: response_type)
      end
      define_method('grounds') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-grounds', params, response_type: response_type)
      end
      define_method('live_matches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-live-matches', params, response_type: response_type)
      end
      define_method('match') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-match', params, response_type: response_type)
      end
      define_method('match_impact_player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-match-impact-player', params, response_type: response_type)
      end
      define_method('match_statistics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-match-statistics', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-news', params, response_type: response_type)
      end
      define_method('photos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-photos', params, response_type: response_type)
      end
      define_method('rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-rankings', params, response_type: response_type)
      end
      define_method('records') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-records', params, response_type: response_type)
      end
      define_method('records_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-records-index', params, response_type: response_type)
      end
      define_method('rss') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-rss', params, response_type: response_type)
      end
      define_method('scores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-scores', params, response_type: response_type)
      end
      define_method('series') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-series', params, response_type: response_type)
      end
      define_method('squads') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-squads', params, response_type: response_type)
      end
      define_method('stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-stats', params, response_type: response_type)
      end
      define_method('story') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-story', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-team', params, response_type: response_type)
      end
      define_method('team_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-team-schedule', params, response_type: response_type)
      end
      define_method('teams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-teams', params, response_type: response_type)
      end
      define_method('venue') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-venue', params, response_type: response_type)
      end
      define_method('venue_matches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-venue-matches', params, response_type: response_type)
      end
      define_method('videos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cricinfo-videos', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
