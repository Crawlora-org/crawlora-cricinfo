from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCricinfoVideosResponseDoc = TypedDict('ModelCricinfoVideosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoVideosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoVideosResponse = TypedDict('ModelCricinfoVideosResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'genres': NotRequired[list[ModelCricinfoVideoGenre]],
    'source_url': NotRequired[str],
    'videos': NotRequired[list[ModelCricinfoVideo]],
}, total=False)

ModelCricinfoVideo = TypedDict('ModelCricinfoVideo', {
    'duration_seconds': NotRequired[int],
    'genre': NotRequired[str],
    'genre_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'modified_at': NotRequired[str],
    'published_at': NotRequired[str],
    'subtitle': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCricinfoVideoGenre = TypedDict('ModelCricinfoVideoGenre', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCricinfoVenueMatchesResponseDoc = TypedDict('ModelCricinfoVenueMatchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoVenueMatchesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoVenueMatchesResponse = TypedDict('ModelCricinfoVenueMatchesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelCricinfoMatchSummary]],
    'source_url': NotRequired[str],
    'venue': NotRequired[ModelCricinfoVenue],
}, total=False)

ModelCricinfoVenue = TypedDict('ModelCricinfoVenue', {
    'address': NotRequired[str],
    'capacity': NotRequired[str],
    'country': NotRequired[str],
    'end_names': NotRequired[list[str]],
    'established': NotRequired[str],
    'floodlights': NotRequired[str],
    'has_stats': NotRequired[bool],
    'id': NotRequired[str],
    'long_name': NotRequired[str],
    'name': NotRequired[str],
    'pitch': NotRequired[str],
    'slug': NotRequired[str],
    'small_name': NotRequired[str],
    'timezone': NotRequired[str],
    'total_images': NotRequired[int],
    'total_stories': NotRequired[int],
    'total_videos': NotRequired[int],
    'town': NotRequired[str],
}, total=False)

ModelCricinfoMatchSummary = TypedDict('ModelCricinfoMatchSummary', {
    'format': NotRequired[str],
    'id': NotRequired[str],
    'series': NotRequired[ModelCricinfoSeries],
    'start_date': NotRequired[str],
    'state': NotRequired[str],
    'status': NotRequired[str],
    'status_text': NotRequired[str],
    'teams': NotRequired[list[ModelCricinfoTeamScore]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCricinfoTeamScore = TypedDict('ModelCricinfoTeamScore', {
    'home': NotRequired[bool],
    'id': NotRequired[str],
    'live': NotRequired[bool],
    'name': NotRequired[str],
    'score': NotRequired[str],
    'score_info': NotRequired[str],
    'short_name': NotRequired[str],
}, total=False)

ModelCricinfoSeries = TypedDict('ModelCricinfoSeries', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoVenueResponseDoc = TypedDict('ModelCricinfoVenueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoVenueResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoVenueResponse = TypedDict('ModelCricinfoVenueResponse', {
    'fetched_at': NotRequired[str],
    'home_teams': NotRequired[list[ModelCricinfoVenueTeam]],
    'profile': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'venue': NotRequired[ModelCricinfoVenue],
}, total=False)

ModelCricinfoVenueTeam = TypedDict('ModelCricinfoVenueTeam', {
    'abbreviation': NotRequired[str],
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoTeamsResponseDoc = TypedDict('ModelCricinfoTeamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoTeamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoTeamsResponse = TypedDict('ModelCricinfoTeamsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelCricinfoTeamGroup]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoTeamGroup = TypedDict('ModelCricinfoTeamGroup', {
    'teams': NotRequired[list[ModelCricinfoTeamProfileBrief]],
    'title': NotRequired[str],
}, total=False)

ModelCricinfoTeamProfileBrief = TypedDict('ModelCricinfoTeamProfileBrief', {
    'abbreviation': NotRequired[str],
    'country': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_country': NotRequired[bool],
    'name': NotRequired[str],
    'primary_color': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoTeamScheduleResponseDoc = TypedDict('ModelCricinfoTeamScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoTeamScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoTeamScheduleResponse = TypedDict('ModelCricinfoTeamScheduleResponse', {
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelCricinfoMatchSummary]],
    'team': NotRequired[ModelCricinfoTeamInfo],
}, total=False)

ModelCricinfoTeamInfo = TypedDict('ModelCricinfoTeamInfo', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoTeamProfileResponseDoc = TypedDict('ModelCricinfoTeamProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoTeamProfileResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoTeamProfileResponse = TypedDict('ModelCricinfoTeamProfileResponse', {
    'fetched_at': NotRequired[str],
    'profile': NotRequired[str],
    'recent_fixtures': NotRequired[list[ModelCricinfoMatchSummary]],
    'recent_results': NotRequired[list[ModelCricinfoMatchSummary]],
    'source_url': NotRequired[str],
    'team': NotRequired[ModelCricinfoTeamProfile],
    'top_batsmen': NotRequired[list[ModelCricinfoTeamStatLeader]],
    'top_bowlers': NotRequired[list[ModelCricinfoTeamStatLeader]],
}, total=False)

ModelCricinfoTeamStatLeader = TypedDict('ModelCricinfoTeamStatLeader', {
    'average': NotRequired[float],
    'balls': NotRequired[int],
    'conceded': NotRequired[int],
    'economy': NotRequired[float],
    'innings': NotRequired[int],
    'match_class': NotRequired[str],
    'matches': NotRequired[int],
    'player_id': NotRequired[str],
    'player_name': NotRequired[str],
    'runs': NotRequired[int],
    'strike_rate': NotRequired[float],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoTeamProfile = TypedDict('ModelCricinfoTeamProfile', {
    'abbreviation': NotRequired[str],
    'country': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_country': NotRequired[bool],
    'name': NotRequired[str],
    'primary_color': NotRequired[str],
    'slug': NotRequired[str],
    'total_images': NotRequired[int],
    'total_players': NotRequired[int],
    'total_squads': NotRequired[int],
    'total_stories': NotRequired[int],
    'total_videos': NotRequired[int],
}, total=False)

ModelCricinfoStoryResponseDoc = TypedDict('ModelCricinfoStoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoStoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoStoryResponse = TypedDict('ModelCricinfoStoryResponse', {
    'blocks': NotRequired[list[ModelCricinfoStoryBlock]],
    'blog_entries': NotRequired[list[ModelCricinfoStoryBlog]],
    'fetched_at': NotRequired[str],
    'related': NotRequired[list[ModelCricinfoStoryLink]],
    'source_url': NotRequired[str],
    'story': NotRequired[ModelCricinfoNewsStory],
}, total=False)

ModelCricinfoNewsStory = TypedDict('ModelCricinfoNewsStory', {
    'byline': NotRequired[str],
    'genre': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'live': NotRequired[bool],
    'live_blog': NotRequired[bool],
    'match_id': NotRequired[str],
    'modified_at': NotRequired[str],
    'published_at': NotRequired[str],
    'series_id': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCricinfoStoryLink = TypedDict('ModelCricinfoStoryLink', {
    'id': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCricinfoStoryBlog = TypedDict('ModelCricinfoStoryBlog', {
    'blocks': NotRequired[list[ModelCricinfoStoryBlock]],
    'id': NotRequired[str],
    'pinned': NotRequired[bool],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCricinfoStoryBlock = TypedDict('ModelCricinfoStoryBlock', {
    'caption': NotRequired[str],
    'html': NotRequired[str],
    'image_url': NotRequired[str],
    'type': NotRequired[str],
    'video_id': NotRequired[str],
    'video_title': NotRequired[str],
}, total=False)

ModelCricinfoStatsResponseDoc = TypedDict('ModelCricinfoStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoStatsResponse = TypedDict('ModelCricinfoStatsResponse', {
    'class': NotRequired[int],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'headers': NotRequired[list[str]],
    'rows': NotRequired[list[ModelCricinfoStatsRow]],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelCricinfoStatsRow = dict[str, str]

ModelCricinfoSquadsResponseDoc = TypedDict('ModelCricinfoSquadsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoSquadsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoSquadsResponse = TypedDict('ModelCricinfoSquadsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'squads': NotRequired[list[ModelCricinfoSquad]],
    'team': NotRequired[ModelCricinfoTeamInfo],
}, total=False)

ModelCricinfoSquad = TypedDict('ModelCricinfoSquad', {
    'announced_at': NotRequired[str],
    'id': NotRequired[str],
    'modified_at': NotRequired[str],
    'players': NotRequired[list[ModelCricinfoSquadPlayer]],
    'series_id': NotRequired[str],
    'series_slug': NotRequired[str],
    'slug': NotRequired[str],
    'team_id': NotRequired[str],
    'team_name': NotRequired[str],
    'team_slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCricinfoSquadPlayer = TypedDict('ModelCricinfoSquadPlayer', {
    'headshot_url': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_overseas': NotRequired[bool],
    'is_withdrawn': NotRequired[bool],
    'long_name': NotRequired[str],
    'name': NotRequired[str],
    'note': NotRequired[str],
    'playing_roles': NotRequired[list[str]],
    'role': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoSeriesResponseDoc = TypedDict('ModelCricinfoSeriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoSeriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoSeriesResponse = TypedDict('ModelCricinfoSeriesResponse', {
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelCricinfoMatchSummary]],
    'series': NotRequired[ModelCricinfoSeries],
    'standings': NotRequired[list[ModelCricinfoStandingsEntry]],
}, total=False)

ModelCricinfoStandingsEntry = TypedDict('ModelCricinfoStandingsEntry', {
    'losses': NotRequired[int],
    'net_run_rate': NotRequired[float],
    'no_result': NotRequired[int],
    'played': NotRequired[int],
    'points': NotRequired[int],
    'position': NotRequired[int],
    'team_id': NotRequired[str],
    'team_name': NotRequired[str],
    'team_slug': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelCricinfoScoresResponseDoc = TypedDict('ModelCricinfoScoresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoScoresResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoScoresResponse = TypedDict('ModelCricinfoScoresResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelCricinfoMatchSummary]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoRssResponseDoc = TypedDict('ModelCricinfoRssResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoRssresponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoRssresponse = TypedDict('ModelCricinfoRssresponse', {
    'count': NotRequired[int],
    'description': NotRequired[str],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelCricinfoRssitem]],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCricinfoRssitem = TypedDict('ModelCricinfoRssitem', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCricinfoRecordsIndexResponseDoc = TypedDict('ModelCricinfoRecordsIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoRecordsIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoRecordsIndexResponse = TypedDict('ModelCricinfoRecordsIndexResponse', {
    'ask_suggestions': NotRequired[list[str]],
    'categories': NotRequired[list[ModelCricinfoRecordCategory]],
    'classes': NotRequired[list[ModelCricinfoRecordClass]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelCricinfoRecordEntityGroup]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoRecordEntityGroup = TypedDict('ModelCricinfoRecordEntityGroup', {
    'entities': NotRequired[list[ModelCricinfoRecordEntity]],
    'type_id': NotRequired[int],
}, total=False)

ModelCricinfoRecordEntity = TypedDict('ModelCricinfoRecordEntity', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoRecordClass = TypedDict('ModelCricinfoRecordClass', {
    'id': NotRequired[int],
    'long_name': NotRequired[str],
    'multiple_class': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelCricinfoRecordCategory = TypedDict('ModelCricinfoRecordCategory', {
    'id': NotRequired[int],
    'long_name': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoRecordsResponseDoc = TypedDict('ModelCricinfoRecordsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoRecordsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoRecordsResponse = TypedDict('ModelCricinfoRecordsResponse', {
    'class': NotRequired[int],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'headers': NotRequired[list[str]],
    'record': NotRequired[str],
    'rows': NotRequired[list[ModelCricinfoStatsRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoRankingsResponseDoc = TypedDict('ModelCricinfoRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoRankingsResponse = TypedDict('ModelCricinfoRankingsResponse', {
    'fetched_at': NotRequired[str],
    'rankings': NotRequired[list[ModelCricinfoRankingEntry]],
}, total=False)

ModelCricinfoRankingEntry = TypedDict('ModelCricinfoRankingEntry', {
    'country': NotRequired[str],
    'format': NotRequired[str],
    'matches': NotRequired[int],
    'name': NotRequired[str],
    'player_id': NotRequired[str],
    'points': NotRequired[int],
    'rank': NotRequired[int],
    'rating': NotRequired[int],
    'team_id': NotRequired[str],
}, total=False)

ModelCricinfoPhotosResponseDoc = TypedDict('ModelCricinfoPhotosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoPhotosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoPhotosResponse = TypedDict('ModelCricinfoPhotosResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'photos': NotRequired[list[ModelCricinfoPhoto]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCricinfoPhoto = TypedDict('ModelCricinfoPhoto', {
    'caption': NotRequired[str],
    'credit': NotRequired[str],
    'date_taken': NotRequired[str],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'long_caption': NotRequired[str],
    'peer_urls': NotRequired[dict[str, str]],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelCricinfoNewsResponseDoc = TypedDict('ModelCricinfoNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoNewsResponse = TypedDict('ModelCricinfoNewsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'stories': NotRequired[list[ModelCricinfoNewsStory]],
    'total': NotRequired[int],
}, total=False)

ModelCricinfoMatchStatisticsResponseDoc = TypedDict('ModelCricinfoMatchStatisticsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoMatchStatisticsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoMatchStatisticsResponse = TypedDict('ModelCricinfoMatchStatisticsResponse', {
    'fetched_at': NotRequired[str],
    'head_to_head': NotRequired[list[ModelCricinfoMatchSummary]],
    'innings': NotRequired[list[ModelCricinfoStatisticsInning]],
    'match': NotRequired[ModelCricinfoMatchSummary],
    'players_of_match': NotRequired[list[ModelCricinfoPlayerRef]],
    'source_url': NotRequired[str],
    'top_batters': NotRequired[list[ModelCricinfoStatisticsBatter]],
    'top_bowlers': NotRequired[list[ModelCricinfoStatisticsBowler]],
}, total=False)

ModelCricinfoStatisticsBowler = TypedDict('ModelCricinfoStatisticsBowler', {
    'balls': NotRequired[int],
    'conceded': NotRequired[int],
    'dots': NotRequired[int],
    'economy': NotRequired[float],
    'maidens': NotRequired[int],
    'overs': NotRequired[float],
    'pitch_map': NotRequired[list[ModelCricinfoPitchMapCell]],
    'player': NotRequired[ModelCricinfoPlayerRef],
    'team': NotRequired[str],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoPlayerRef = TypedDict('ModelCricinfoPlayerRef', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoPitchMapCell = TypedDict('ModelCricinfoPitchMapCell', {
    'balls': NotRequired[int],
    'batter_hand': NotRequired[str],
    'length': NotRequired[int],
    'line': NotRequired[int],
    'runs': NotRequired[int],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoStatisticsBatter = TypedDict('ModelCricinfoStatisticsBatter', {
    'balls': NotRequired[int],
    'best_shot': NotRequired[str],
    'best_shot_fours': NotRequired[int],
    'best_shot_runs': NotRequired[int],
    'best_shot_sixes': NotRequired[int],
    'control_percent': NotRequired[int],
    'fours': NotRequired[int],
    'inning': NotRequired[int],
    'player': NotRequired[ModelCricinfoPlayerRef],
    'runs': NotRequired[int],
    'sixes': NotRequired[int],
    'strike_rate': NotRequired[float],
    'team': NotRequired[str],
    'wagon_zone_runs': NotRequired[list[int]],
}, total=False)

ModelCricinfoStatisticsInning = TypedDict('ModelCricinfoStatisticsInning', {
    'balls': NotRequired[int],
    'byes': NotRequired[int],
    'catches': NotRequired[int],
    'catches_dropped': NotRequired[int],
    'drs_reviews': NotRequired[list[ModelCricinfoDrsreview]],
    'extras': NotRequired[int],
    'fall_of_wickets': NotRequired[list[ModelCricinfoFallOfWicket]],
    'fours': NotRequired[int],
    'leg_byes': NotRequired[int],
    'no_balls': NotRequired[int],
    'number': NotRequired[int],
    'over_by_over': NotRequired[list[ModelCricinfoOverSummary]],
    'overs': NotRequired[float],
    'partnerships': NotRequired[list[ModelCricinfoPartnership]],
    'penalties': NotRequired[int],
    'phases': NotRequired[list[ModelCricinfoOverPhase]],
    'runs': NotRequired[int],
    'runs_saved': NotRequired[int],
    'sixes': NotRequired[int],
    'target': NotRequired[int],
    'team': NotRequired[ModelCricinfoTeamRef],
    'wickets': NotRequired[int],
    'wides': NotRequired[int],
}, total=False)

ModelCricinfoTeamRef = TypedDict('ModelCricinfoTeamRef', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCricinfoOverPhase = TypedDict('ModelCricinfoOverPhase', {
    'end_over': NotRequired[int],
    'is_complete': NotRequired[bool],
    'runs': NotRequired[int],
    'start_over': NotRequired[int],
    'total_runs': NotRequired[int],
    'total_wickets': NotRequired[int],
    'type': NotRequired[str],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoPartnership = TypedDict('ModelCricinfoPartnership', {
    'balls': NotRequired[int],
    'batter1': NotRequired[ModelCricinfoPlayerRef],
    'batter1_balls': NotRequired[int],
    'batter1_runs': NotRequired[int],
    'batter2': NotRequired[ModelCricinfoPlayerRef],
    'batter2_balls': NotRequired[int],
    'batter2_runs': NotRequired[int],
    'is_live': NotRequired[bool],
    'runs': NotRequired[int],
}, total=False)

ModelCricinfoOverSummary = TypedDict('ModelCricinfoOverSummary', {
    'bowlers': NotRequired[list[str]],
    'is_complete': NotRequired[bool],
    'over': NotRequired[int],
    'remaining_balls': NotRequired[int],
    'required_run_rate': NotRequired[float],
    'required_runs': NotRequired[int],
    'run_rate': NotRequired[float],
    'runs': NotRequired[int],
    'total_runs': NotRequired[int],
    'total_wickets': NotRequired[int],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoFallOfWicket = TypedDict('ModelCricinfoFallOfWicket', {
    'batter': NotRequired[ModelCricinfoPlayerRef],
    'overs': NotRequired[float],
    'runs': NotRequired[int],
    'wicket': NotRequired[int],
}, total=False)

ModelCricinfoDrsreview = TypedDict('ModelCricinfoDrsreview', {
    'batter': NotRequired[str],
    'bowler': NotRequired[str],
    'decision': NotRequired[str],
    'is_umpires_call': NotRequired[bool],
    'original_decision': NotRequired[str],
    'overs': NotRequired[float],
    'result': NotRequired[str],
    'reviewing_team': NotRequired[str],
    'reviews_remaining': NotRequired[int],
    'side': NotRequired[str],
    'umpire': NotRequired[str],
}, total=False)

ModelCricinfoMatchImpactPlayerResponseDoc = TypedDict('ModelCricinfoMatchImpactPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoMatchImpactPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoMatchImpactPlayerResponse = TypedDict('ModelCricinfoMatchImpactPlayerResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'match': NotRequired[ModelCricinfoMatchSummary],
    'most_valued_player': NotRequired[ModelCricinfoImpactPlayerStat],
    'players': NotRequired[list[ModelCricinfoImpactPlayerStat]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoImpactPlayerStat = TypedDict('ModelCricinfoImpactPlayerStat', {
    'balls_faced': NotRequired[int],
    'batted': NotRequired[str],
    'batting_impact': NotRequired[float],
    'bowled': NotRequired[str],
    'bowling_impact': NotRequired[float],
    'conceded': NotRequired[int],
    'fielded': NotRequired[str],
    'player': NotRequired[ModelCricinfoPlayerRef],
    'runs': NotRequired[int],
    'smart_runs': NotRequired[float],
    'smart_wickets': NotRequired[float],
    'team': NotRequired[ModelCricinfoTeamRef],
    'total_impact': NotRequired[float],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoMatchResponseDoc = TypedDict('ModelCricinfoMatchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoMatchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoMatchResponse = TypedDict('ModelCricinfoMatchResponse', {
    'end_date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'id': NotRequired[str],
    'innings': NotRequired[list[ModelCricinfoInning]],
    'series': NotRequired[ModelCricinfoSeries],
    'start_date': NotRequired[str],
    'state': NotRequired[str],
    'status': NotRequired[str],
    'status_text': NotRequired[str],
    'teams': NotRequired[list[ModelCricinfoTeamScore]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[str],
}, total=False)

ModelCricinfoInning = TypedDict('ModelCricinfoInning', {
    'batters': NotRequired[list[ModelCricinfoPlayerInning]],
    'bowlers': NotRequired[list[ModelCricinfoBowlingInning]],
    'number': NotRequired[int],
    'overs': NotRequired[float],
    'runs': NotRequired[int],
    'team': NotRequired[str],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoBowlingInning = TypedDict('ModelCricinfoBowlingInning', {
    'maidens': NotRequired[int],
    'overs': NotRequired[float],
    'player': NotRequired[str],
    'runs': NotRequired[int],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoPlayerInning = TypedDict('ModelCricinfoPlayerInning', {
    'balls': NotRequired[int],
    'fours': NotRequired[int],
    'out': NotRequired[bool],
    'player': NotRequired[str],
    'runs': NotRequired[int],
    'sixes': NotRequired[int],
}, total=False)

ModelCricinfoLiveMatchesResponseDoc = TypedDict('ModelCricinfoLiveMatchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoLiveMatchesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoLiveMatchesResponse = TypedDict('ModelCricinfoLiveMatchesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelCricinfoMatchSummary]],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoGroundsResponseDoc = TypedDict('ModelCricinfoGroundsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoGroundsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoGroundsResponse = TypedDict('ModelCricinfoGroundsResponse', {
    'count': NotRequired[int],
    'countries': NotRequired[list[ModelCricinfoGroundCountry]],
    'fetched_at': NotRequired[str],
    'grounds': NotRequired[list[ModelCricinfoVenue]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCricinfoGroundCountry = TypedDict('ModelCricinfoGroundCountry', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelCricinfoCommentaryResponseDoc = TypedDict('ModelCricinfoCommentaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoCommentaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoCommentaryResponse = TypedDict('ModelCricinfoCommentaryResponse', {
    'count': NotRequired[int],
    'entries': NotRequired[list[ModelCricinfoCommentaryEntry]],
    'fetched_at': NotRequired[str],
    'match': NotRequired[ModelCricinfoMatchSummary],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoCommentaryEntry = TypedDict('ModelCricinfoCommentaryEntry', {
    'ball': NotRequired[int],
    'batsman_runs': NotRequired[int],
    'dismissal': NotRequired[str],
    'id': NotRequired[str],
    'inning': NotRequired[int],
    'is_boundary': NotRequired[bool],
    'is_wicket': NotRequired[bool],
    'over': NotRequired[float],
    'runs': NotRequired[int],
    'text': NotRequired[str],
    'timestamp': NotRequired[str],
    'title': NotRequired[str],
    'total_inning_runs': NotRequired[int],
    'total_inning_wickets': NotRequired[int],
}, total=False)

ModelCricinfoCalendarResponseDoc = TypedDict('ModelCricinfoCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoCalendarResponse = TypedDict('ModelCricinfoCalendarResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelCricinfoCalendarEvent]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelCricinfoCalendarEvent = TypedDict('ModelCricinfoCalendarEvent', {
    'date': NotRequired[str],
    'name': NotRequired[str],
    'series': NotRequired[list[str]],
}, total=False)

ModelCricinfoBallByBallResponseDoc = TypedDict('ModelCricinfoBallByBallResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCricinfoBallByBallResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCricinfoBallByBallResponse = TypedDict('ModelCricinfoBallByBallResponse', {
    'balls': NotRequired[list[ModelCricinfoBallEvent]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'innings': NotRequired[list[ModelCricinfoBallByBallInning]],
    'match': NotRequired[ModelCricinfoMatchSummary],
    'source_url': NotRequired[str],
    'window': NotRequired[ModelCricinfoBallWindow],
}, total=False)

ModelCricinfoBallWindow = TypedDict('ModelCricinfoBallWindow', {
    'ball_count': NotRequired[int],
    'covers_full_innings': NotRequired[bool],
    'first_over': NotRequired[int],
    'has_older_balls': NotRequired[bool],
    'inning': NotRequired[int],
    'last_over': NotRequired[int],
    'next_older_over': NotRequired[int],
    'other_innings_included': NotRequired[bool],
    'over_count': NotRequired[int],
    'paging_supported': NotRequired[bool],
    'team': NotRequired[str],
}, total=False)

ModelCricinfoBallByBallInning = TypedDict('ModelCricinfoBallByBallInning', {
    'in_window': NotRequired[bool],
    'is_current': NotRequired[bool],
    'number': NotRequired[int],
    'overs': NotRequired[float],
    'runs': NotRequired[int],
    'team': NotRequired[str],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoBallEvent = TypedDict('ModelCricinfoBallEvent', {
    'ball': NotRequired[int],
    'batter': NotRequired[ModelCricinfoPlayerRef],
    'batter_runs': NotRequired[int],
    'bowler': NotRequired[ModelCricinfoPlayerRef],
    'byes': NotRequired[int],
    'dismissal': NotRequired[ModelCricinfoBallDismissal],
    'end_of_over': NotRequired[ModelCricinfoOverEnd],
    'id': NotRequired[str],
    'inning': NotRequired[int],
    'is_four': NotRequired[bool],
    'is_six': NotRequired[bool],
    'is_wicket': NotRequired[bool],
    'leg_byes': NotRequired[int],
    'no_balls': NotRequired[int],
    'non_striker': NotRequired[ModelCricinfoPlayerRef],
    'over': NotRequired[int],
    'overs_actual': NotRequired[float],
    'penalties': NotRequired[int],
    'pitch_length': NotRequired[str],
    'pitch_line': NotRequired[str],
    'post_text': NotRequired[str],
    'pre_text': NotRequired[str],
    'runs': NotRequired[int],
    'shot_control': NotRequired[int],
    'shot_type': NotRequired[str],
    'text': NotRequired[str],
    'timestamp': NotRequired[str],
    'title': NotRequired[str],
    'total_inning_runs': NotRequired[int],
    'total_inning_wickets': NotRequired[int],
    'wagon_x': NotRequired[int],
    'wagon_y': NotRequired[int],
    'wagon_zone': NotRequired[int],
    'wides': NotRequired[int],
}, total=False)

ModelCricinfoOverEnd = TypedDict('ModelCricinfoOverEnd', {
    'is_maiden': NotRequired[bool],
    'over': NotRequired[int],
    'runs': NotRequired[int],
    'target': NotRequired[int],
    'total_runs': NotRequired[int],
    'total_wickets': NotRequired[int],
    'wickets': NotRequired[int],
}, total=False)

ModelCricinfoBallDismissal = TypedDict('ModelCricinfoBallDismissal', {
    'commentary': NotRequired[str],
    'long': NotRequired[str],
    'player': NotRequired[ModelCricinfoPlayerRef],
    'short': NotRequired[str],
}, total=False)

CricinfoBallByBallResponse = ModelCricinfoBallByBallResponseDoc
CricinfoBallByBallParams = TypedDict('CricinfoBallByBallParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoCalendarResponse = ModelCricinfoCalendarResponseDoc
CricinfoCalendarParams = TypedDict('CricinfoCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CricinfoCommentaryResponse = ModelCricinfoCommentaryResponseDoc
CricinfoCommentaryParams = TypedDict('CricinfoCommentaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'limit': NotRequired[int],
}, total=False)

CricinfoGroundsResponse = ModelCricinfoGroundsResponseDoc
CricinfoGroundsParams = TypedDict('CricinfoGroundsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CricinfoLiveMatchesResponse = ModelCricinfoLiveMatchesResponseDoc
CricinfoLiveMatchesParams = TypedDict('CricinfoLiveMatchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CricinfoMatchResponse = ModelCricinfoMatchResponseDoc
CricinfoMatchParams = TypedDict('CricinfoMatchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoMatchImpactPlayerResponse = ModelCricinfoMatchImpactPlayerResponseDoc
CricinfoMatchImpactPlayerParams = TypedDict('CricinfoMatchImpactPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoMatchStatisticsResponse = ModelCricinfoMatchStatisticsResponseDoc
CricinfoMatchStatisticsParams = TypedDict('CricinfoMatchStatisticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoNewsResponse = ModelCricinfoNewsResponseDoc
CricinfoNewsParams = TypedDict('CricinfoNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CricinfoPhotosResponse = ModelCricinfoPhotosResponseDoc
CricinfoPhotosParams = TypedDict('CricinfoPhotosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CricinfoRankingsResponse = ModelCricinfoRankingsResponseDoc
CricinfoRankingsParams = TypedDict('CricinfoRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoRecordsResponse = ModelCricinfoRecordsResponseDoc
CricinfoRecordsParams = TypedDict('CricinfoRecordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'record': Required[str],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'id': Required[str],
    'type': Required[str],
    'current': NotRequired[str],
}, total=False)

CricinfoRecordsIndexResponse = ModelCricinfoRecordsIndexResponseDoc
CricinfoRecordsIndexParams = TypedDict('CricinfoRecordsIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CricinfoRssResponse = ModelCricinfoRssResponseDoc
CricinfoRssParams = TypedDict('CricinfoRssParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoScoresResponse = ModelCricinfoScoresResponseDoc
CricinfoScoresParams = TypedDict('CricinfoScoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CricinfoSeriesResponse = ModelCricinfoSeriesResponseDoc
CricinfoSeriesParams = TypedDict('CricinfoSeriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series_id': Required[str],
}, total=False)

CricinfoSquadsResponse = ModelCricinfoSquadsResponseDoc
CricinfoSquadsParams = TypedDict('CricinfoSquadsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoStatsResponse = ModelCricinfoStatsResponseDoc
CricinfoStatsParams = TypedDict('CricinfoStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'type': Required[Literal['batting', 'bowling', 'fielding', 'allround', 'fow', 'team', 'official', 'aggregate']],
    'player': NotRequired[str],
    'team': NotRequired[str],
    'opposition': NotRequired[str],
    'host': NotRequired[str],
    'ground': NotRequired[str],
    'season': NotRequired[str],
    'span_min': NotRequired[str],
    'span_max': NotRequired[str],
    'view': NotRequired[Literal['innings', 'match', 'series', 'ground', 'host', 'opposition', 'year', 'season']],
    'orderby': NotRequired[str],
    'orderby_desc': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

CricinfoStoryResponse = ModelCricinfoStoryResponseDoc
CricinfoStoryParams = TypedDict('CricinfoStoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoTeamResponse = ModelCricinfoTeamProfileResponseDoc
CricinfoTeamParams = TypedDict('CricinfoTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoTeamScheduleResponse = ModelCricinfoTeamScheduleResponseDoc
CricinfoTeamScheduleParams = TypedDict('CricinfoTeamScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoTeamsResponse = ModelCricinfoTeamsResponseDoc
CricinfoTeamsParams = TypedDict('CricinfoTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CricinfoVenueResponse = ModelCricinfoVenueResponseDoc
CricinfoVenueParams = TypedDict('CricinfoVenueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoVenueMatchesResponse = ModelCricinfoVenueMatchesResponseDoc
CricinfoVenueMatchesParams = TypedDict('CricinfoVenueMatchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CricinfoVideosResponse = ModelCricinfoVideosResponseDoc
CricinfoVideosParams = TypedDict('CricinfoVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

class CricinfoGroup:
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallStreamParams]) -> BinaryIO: ...
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallTextResponseParams]) -> str: ...
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallDefaultParams]) -> CricinfoBallByBallResponse: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarDefaultParams]) -> CricinfoCalendarResponse: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryTextResponseParams]) -> str: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryDefaultParams]) -> CricinfoCommentaryResponse: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsStreamParams]) -> BinaryIO: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsTextResponseParams]) -> str: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsDefaultParams]) -> CricinfoGroundsResponse: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesTextResponseParams]) -> str: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesDefaultParams]) -> CricinfoLiveMatchesResponse: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchDefaultParams]) -> CricinfoMatchResponse: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerTextResponseParams]) -> str: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerDefaultParams]) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsTextResponseParams]) -> str: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsDefaultParams]) -> CricinfoMatchStatisticsResponse: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsDefaultParams]) -> CricinfoNewsResponse: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosTextResponseParams]) -> str: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosDefaultParams]) -> CricinfoPhotosResponse: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsDefaultParams]) -> CricinfoRankingsResponse: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsTextResponseParams]) -> str: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsDefaultParams]) -> CricinfoRecordsResponse: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexStreamParams]) -> BinaryIO: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexTextResponseParams]) -> str: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexDefaultParams]) -> CricinfoRecordsIndexResponse: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssStreamParams]) -> BinaryIO: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssTextResponseParams]) -> str: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssDefaultParams]) -> CricinfoRssResponse: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresDefaultParams]) -> CricinfoScoresResponse: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesDefaultParams]) -> CricinfoSeriesResponse: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsStreamParams]) -> BinaryIO: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsTextResponseParams]) -> str: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsDefaultParams]) -> CricinfoSquadsResponse: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsDefaultParams]) -> CricinfoStatsResponse: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryStreamParams]) -> BinaryIO: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryTextResponseParams]) -> str: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryDefaultParams]) -> CricinfoStoryResponse: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamDefaultParams]) -> CricinfoTeamResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleDefaultParams]) -> CricinfoTeamScheduleResponse: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsDefaultParams]) -> CricinfoTeamsResponse: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueDefaultParams]) -> CricinfoVenueResponse: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesTextResponseParams]) -> str: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesDefaultParams]) -> CricinfoVenueMatchesResponse: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosDefaultParams]) -> CricinfoVideosResponse: ...

OperationId = Literal[
    'cricinfo-ball-by-ball',
    'cricinfo-calendar',
    'cricinfo-commentary',
    'cricinfo-grounds',
    'cricinfo-live-matches',
    'cricinfo-match',
    'cricinfo-match-impact-player',
    'cricinfo-match-statistics',
    'cricinfo-news',
    'cricinfo-photos',
    'cricinfo-rankings',
    'cricinfo-records',
    'cricinfo-records-index',
    'cricinfo-rss',
    'cricinfo-scores',
    'cricinfo-series',
    'cricinfo-squads',
    'cricinfo-stats',
    'cricinfo-story',
    'cricinfo-team',
    'cricinfo-team-schedule',
    'cricinfo-teams',
    'cricinfo-venue',
    'cricinfo-venue-matches',
    'cricinfo-videos',
]

class CrawloraClient:
    cricinfo: CricinfoGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-ball-by-ball'],
        params: CricinfoBallByBallParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoBallByBallResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-calendar'],
        params: CricinfoCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-commentary'],
        params: CricinfoCommentaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoCommentaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-grounds'],
        params: CricinfoGroundsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoGroundsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-live-matches'],
        params: CricinfoLiveMatchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoLiveMatchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-match'],
        params: CricinfoMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-match-impact-player'],
        params: CricinfoMatchImpactPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-match-statistics'],
        params: CricinfoMatchStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchStatisticsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-news'],
        params: CricinfoNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-photos'],
        params: CricinfoPhotosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoPhotosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-rankings'],
        params: CricinfoRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-records'],
        params: CricinfoRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRecordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-records-index'],
        params: CricinfoRecordsIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRecordsIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-rss'],
        params: CricinfoRssParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRssResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-scores'],
        params: CricinfoScoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoScoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-series'],
        params: CricinfoSeriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoSeriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-squads'],
        params: CricinfoSquadsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoSquadsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-stats'],
        params: CricinfoStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-story'],
        params: CricinfoStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoStoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-team'],
        params: CricinfoTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-team-schedule'],
        params: CricinfoTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-teams'],
        params: CricinfoTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-venue'],
        params: CricinfoVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVenueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-venue-matches'],
        params: CricinfoVenueMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVenueMatchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cricinfo-videos'],
        params: CricinfoVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-ball-by-ball'],
        params: CricinfoBallByBallParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoBallByBallResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-calendar'],
        params: CricinfoCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-commentary'],
        params: CricinfoCommentaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoCommentaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-grounds'],
        params: CricinfoGroundsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoGroundsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-live-matches'],
        params: CricinfoLiveMatchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoLiveMatchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-match'],
        params: CricinfoMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-match-impact-player'],
        params: CricinfoMatchImpactPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-match-statistics'],
        params: CricinfoMatchStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoMatchStatisticsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-news'],
        params: CricinfoNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-photos'],
        params: CricinfoPhotosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoPhotosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-rankings'],
        params: CricinfoRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-records'],
        params: CricinfoRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRecordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-records-index'],
        params: CricinfoRecordsIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRecordsIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-rss'],
        params: CricinfoRssParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoRssResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-scores'],
        params: CricinfoScoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoScoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-series'],
        params: CricinfoSeriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoSeriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-squads'],
        params: CricinfoSquadsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoSquadsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-stats'],
        params: CricinfoStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-story'],
        params: CricinfoStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoStoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-team'],
        params: CricinfoTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-team-schedule'],
        params: CricinfoTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-teams'],
        params: CricinfoTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-venue'],
        params: CricinfoVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVenueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-venue-matches'],
        params: CricinfoVenueMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVenueMatchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cricinfo-videos'],
        params: CricinfoVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CricinfoVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CricinfoClient(CrawloraClient):
    def __enter__(self) -> CricinfoClient: ...
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallStreamParams]) -> BinaryIO: ...
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallTextResponseParams]) -> str: ...
    @overload
    def ball_by_ball(self, **params: Unpack[CricinfoBallByBallDefaultParams]) -> CricinfoBallByBallResponse: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[CricinfoCalendarDefaultParams]) -> CricinfoCalendarResponse: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryTextResponseParams]) -> str: ...
    @overload
    def commentary(self, **params: Unpack[CricinfoCommentaryDefaultParams]) -> CricinfoCommentaryResponse: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsStreamParams]) -> BinaryIO: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsTextResponseParams]) -> str: ...
    @overload
    def grounds(self, **params: Unpack[CricinfoGroundsDefaultParams]) -> CricinfoGroundsResponse: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesTextResponseParams]) -> str: ...
    @overload
    def live_matches(self, **params: Unpack[CricinfoLiveMatchesDefaultParams]) -> CricinfoLiveMatchesResponse: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[CricinfoMatchDefaultParams]) -> CricinfoMatchResponse: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerTextResponseParams]) -> str: ...
    @overload
    def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerDefaultParams]) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsTextResponseParams]) -> str: ...
    @overload
    def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsDefaultParams]) -> CricinfoMatchStatisticsResponse: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CricinfoNewsDefaultParams]) -> CricinfoNewsResponse: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosTextResponseParams]) -> str: ...
    @overload
    def photos(self, **params: Unpack[CricinfoPhotosDefaultParams]) -> CricinfoPhotosResponse: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[CricinfoRankingsDefaultParams]) -> CricinfoRankingsResponse: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsTextResponseParams]) -> str: ...
    @overload
    def records(self, **params: Unpack[CricinfoRecordsDefaultParams]) -> CricinfoRecordsResponse: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexStreamParams]) -> BinaryIO: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexTextResponseParams]) -> str: ...
    @overload
    def records_index(self, **params: Unpack[CricinfoRecordsIndexDefaultParams]) -> CricinfoRecordsIndexResponse: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssStreamParams]) -> BinaryIO: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssTextResponseParams]) -> str: ...
    @overload
    def rss(self, **params: Unpack[CricinfoRssDefaultParams]) -> CricinfoRssResponse: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[CricinfoScoresDefaultParams]) -> CricinfoScoresResponse: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[CricinfoSeriesDefaultParams]) -> CricinfoSeriesResponse: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsStreamParams]) -> BinaryIO: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsTextResponseParams]) -> str: ...
    @overload
    def squads(self, **params: Unpack[CricinfoSquadsDefaultParams]) -> CricinfoSquadsResponse: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[CricinfoStatsDefaultParams]) -> CricinfoStatsResponse: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryStreamParams]) -> BinaryIO: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryTextResponseParams]) -> str: ...
    @overload
    def story(self, **params: Unpack[CricinfoStoryDefaultParams]) -> CricinfoStoryResponse: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[CricinfoTeamDefaultParams]) -> CricinfoTeamResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[CricinfoTeamScheduleDefaultParams]) -> CricinfoTeamScheduleResponse: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[CricinfoTeamsDefaultParams]) -> CricinfoTeamsResponse: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[CricinfoVenueDefaultParams]) -> CricinfoVenueResponse: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesTextResponseParams]) -> str: ...
    @overload
    def venue_matches(self, **params: Unpack[CricinfoVenueMatchesDefaultParams]) -> CricinfoVenueMatchesResponse: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[CricinfoVideosDefaultParams]) -> CricinfoVideosResponse: ...

class AsyncCricinfoClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCricinfoClient: ...
    cricinfo: _AsyncCricinfoGroup
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallStreamParams]) -> BinaryIO: ...
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallTextResponseParams]) -> str: ...
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallDefaultParams]) -> CricinfoBallByBallResponse: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarDefaultParams]) -> CricinfoCalendarResponse: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryTextResponseParams]) -> str: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryDefaultParams]) -> CricinfoCommentaryResponse: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsStreamParams]) -> BinaryIO: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsTextResponseParams]) -> str: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsDefaultParams]) -> CricinfoGroundsResponse: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesTextResponseParams]) -> str: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesDefaultParams]) -> CricinfoLiveMatchesResponse: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchDefaultParams]) -> CricinfoMatchResponse: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerTextResponseParams]) -> str: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerDefaultParams]) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsTextResponseParams]) -> str: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsDefaultParams]) -> CricinfoMatchStatisticsResponse: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsDefaultParams]) -> CricinfoNewsResponse: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosTextResponseParams]) -> str: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosDefaultParams]) -> CricinfoPhotosResponse: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsDefaultParams]) -> CricinfoRankingsResponse: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsTextResponseParams]) -> str: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsDefaultParams]) -> CricinfoRecordsResponse: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexTextResponseParams]) -> str: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexDefaultParams]) -> CricinfoRecordsIndexResponse: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssStreamParams]) -> BinaryIO: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssTextResponseParams]) -> str: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssDefaultParams]) -> CricinfoRssResponse: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresDefaultParams]) -> CricinfoScoresResponse: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesDefaultParams]) -> CricinfoSeriesResponse: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsStreamParams]) -> BinaryIO: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsTextResponseParams]) -> str: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsDefaultParams]) -> CricinfoSquadsResponse: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsDefaultParams]) -> CricinfoStatsResponse: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryTextResponseParams]) -> str: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryDefaultParams]) -> CricinfoStoryResponse: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamDefaultParams]) -> CricinfoTeamResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleDefaultParams]) -> CricinfoTeamScheduleResponse: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsDefaultParams]) -> CricinfoTeamsResponse: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueDefaultParams]) -> CricinfoVenueResponse: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesTextResponseParams]) -> str: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesDefaultParams]) -> CricinfoVenueMatchesResponse: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosDefaultParams]) -> CricinfoVideosResponse: ...

class _AsyncCricinfoGroup:
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallStreamParams]) -> BinaryIO: ...
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallTextResponseParams]) -> str: ...
    @overload
    async def ball_by_ball(self, **params: Unpack[CricinfoBallByBallDefaultParams]) -> CricinfoBallByBallResponse: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[CricinfoCalendarDefaultParams]) -> CricinfoCalendarResponse: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryStreamParams]) -> BinaryIO: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryTextResponseParams]) -> str: ...
    @overload
    async def commentary(self, **params: Unpack[CricinfoCommentaryDefaultParams]) -> CricinfoCommentaryResponse: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsStreamParams]) -> BinaryIO: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsTextResponseParams]) -> str: ...
    @overload
    async def grounds(self, **params: Unpack[CricinfoGroundsDefaultParams]) -> CricinfoGroundsResponse: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesTextResponseParams]) -> str: ...
    @overload
    async def live_matches(self, **params: Unpack[CricinfoLiveMatchesDefaultParams]) -> CricinfoLiveMatchesResponse: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[CricinfoMatchDefaultParams]) -> CricinfoMatchResponse: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerTextResponseParams]) -> str: ...
    @overload
    async def match_impact_player(self, **params: Unpack[CricinfoMatchImpactPlayerDefaultParams]) -> CricinfoMatchImpactPlayerResponse: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsTextResponseParams]) -> str: ...
    @overload
    async def match_statistics(self, **params: Unpack[CricinfoMatchStatisticsDefaultParams]) -> CricinfoMatchStatisticsResponse: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CricinfoNewsDefaultParams]) -> CricinfoNewsResponse: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosTextResponseParams]) -> str: ...
    @overload
    async def photos(self, **params: Unpack[CricinfoPhotosDefaultParams]) -> CricinfoPhotosResponse: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[CricinfoRankingsDefaultParams]) -> CricinfoRankingsResponse: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsTextResponseParams]) -> str: ...
    @overload
    async def records(self, **params: Unpack[CricinfoRecordsDefaultParams]) -> CricinfoRecordsResponse: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexTextResponseParams]) -> str: ...
    @overload
    async def records_index(self, **params: Unpack[CricinfoRecordsIndexDefaultParams]) -> CricinfoRecordsIndexResponse: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssStreamParams]) -> BinaryIO: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssTextResponseParams]) -> str: ...
    @overload
    async def rss(self, **params: Unpack[CricinfoRssDefaultParams]) -> CricinfoRssResponse: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[CricinfoScoresDefaultParams]) -> CricinfoScoresResponse: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[CricinfoSeriesDefaultParams]) -> CricinfoSeriesResponse: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsStreamParams]) -> BinaryIO: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsTextResponseParams]) -> str: ...
    @overload
    async def squads(self, **params: Unpack[CricinfoSquadsDefaultParams]) -> CricinfoSquadsResponse: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[CricinfoStatsDefaultParams]) -> CricinfoStatsResponse: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryTextResponseParams]) -> str: ...
    @overload
    async def story(self, **params: Unpack[CricinfoStoryDefaultParams]) -> CricinfoStoryResponse: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[CricinfoTeamDefaultParams]) -> CricinfoTeamResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[CricinfoTeamScheduleDefaultParams]) -> CricinfoTeamScheduleResponse: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[CricinfoTeamsDefaultParams]) -> CricinfoTeamsResponse: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[CricinfoVenueDefaultParams]) -> CricinfoVenueResponse: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesTextResponseParams]) -> str: ...
    @overload
    async def venue_matches(self, **params: Unpack[CricinfoVenueMatchesDefaultParams]) -> CricinfoVenueMatchesResponse: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[CricinfoVideosDefaultParams]) -> CricinfoVideosResponse: ...

CricinfoBallByBallDefaultParams = TypedDict('CricinfoBallByBallDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoBallByBallTextResponseParams = TypedDict('CricinfoBallByBallTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoBallByBallStreamParams = TypedDict('CricinfoBallByBallStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoCalendarDefaultParams = TypedDict('CricinfoCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CricinfoCalendarTextResponseParams = TypedDict('CricinfoCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CricinfoCalendarStreamParams = TypedDict('CricinfoCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CricinfoCommentaryDefaultParams = TypedDict('CricinfoCommentaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'limit': NotRequired[int],
}, total=False)

CricinfoCommentaryTextResponseParams = TypedDict('CricinfoCommentaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'limit': NotRequired[int],
}, total=False)

CricinfoCommentaryStreamParams = TypedDict('CricinfoCommentaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'limit': NotRequired[int],
}, total=False)

CricinfoGroundsDefaultParams = TypedDict('CricinfoGroundsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoGroundsTextResponseParams = TypedDict('CricinfoGroundsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoGroundsStreamParams = TypedDict('CricinfoGroundsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoLiveMatchesDefaultParams = TypedDict('CricinfoLiveMatchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CricinfoLiveMatchesTextResponseParams = TypedDict('CricinfoLiveMatchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CricinfoLiveMatchesStreamParams = TypedDict('CricinfoLiveMatchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CricinfoMatchDefaultParams = TypedDict('CricinfoMatchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoMatchTextResponseParams = TypedDict('CricinfoMatchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoMatchStreamParams = TypedDict('CricinfoMatchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoMatchImpactPlayerDefaultParams = TypedDict('CricinfoMatchImpactPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoMatchImpactPlayerTextResponseParams = TypedDict('CricinfoMatchImpactPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoMatchImpactPlayerStreamParams = TypedDict('CricinfoMatchImpactPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoMatchStatisticsDefaultParams = TypedDict('CricinfoMatchStatisticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoMatchStatisticsTextResponseParams = TypedDict('CricinfoMatchStatisticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoMatchStatisticsStreamParams = TypedDict('CricinfoMatchStatisticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoNewsDefaultParams = TypedDict('CricinfoNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoNewsTextResponseParams = TypedDict('CricinfoNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoNewsStreamParams = TypedDict('CricinfoNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoPhotosDefaultParams = TypedDict('CricinfoPhotosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoPhotosTextResponseParams = TypedDict('CricinfoPhotosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoPhotosStreamParams = TypedDict('CricinfoPhotosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoRankingsDefaultParams = TypedDict('CricinfoRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoRankingsTextResponseParams = TypedDict('CricinfoRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoRankingsStreamParams = TypedDict('CricinfoRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoRecordsDefaultParams = TypedDict('CricinfoRecordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'record': Required[str],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'id': Required[str],
    'type': Required[str],
    'current': NotRequired[str],
}, total=False)

CricinfoRecordsTextResponseParams = TypedDict('CricinfoRecordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'record': Required[str],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'id': Required[str],
    'type': Required[str],
    'current': NotRequired[str],
}, total=False)

CricinfoRecordsStreamParams = TypedDict('CricinfoRecordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'record': Required[str],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'id': Required[str],
    'type': Required[str],
    'current': NotRequired[str],
}, total=False)

CricinfoRecordsIndexDefaultParams = TypedDict('CricinfoRecordsIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CricinfoRecordsIndexTextResponseParams = TypedDict('CricinfoRecordsIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CricinfoRecordsIndexStreamParams = TypedDict('CricinfoRecordsIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CricinfoRssDefaultParams = TypedDict('CricinfoRssDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoRssTextResponseParams = TypedDict('CricinfoRssTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoRssStreamParams = TypedDict('CricinfoRssStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoScoresDefaultParams = TypedDict('CricinfoScoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CricinfoScoresTextResponseParams = TypedDict('CricinfoScoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CricinfoScoresStreamParams = TypedDict('CricinfoScoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CricinfoSeriesDefaultParams = TypedDict('CricinfoSeriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series_id': Required[str],
}, total=False)

CricinfoSeriesTextResponseParams = TypedDict('CricinfoSeriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series_id': Required[str],
}, total=False)

CricinfoSeriesStreamParams = TypedDict('CricinfoSeriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series_id': Required[str],
}, total=False)

CricinfoSquadsDefaultParams = TypedDict('CricinfoSquadsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoSquadsTextResponseParams = TypedDict('CricinfoSquadsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoSquadsStreamParams = TypedDict('CricinfoSquadsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoStatsDefaultParams = TypedDict('CricinfoStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'type': Required[Literal['batting', 'bowling', 'fielding', 'allround', 'fow', 'team', 'official', 'aggregate']],
    'player': NotRequired[str],
    'team': NotRequired[str],
    'opposition': NotRequired[str],
    'host': NotRequired[str],
    'ground': NotRequired[str],
    'season': NotRequired[str],
    'span_min': NotRequired[str],
    'span_max': NotRequired[str],
    'view': NotRequired[Literal['innings', 'match', 'series', 'ground', 'host', 'opposition', 'year', 'season']],
    'orderby': NotRequired[str],
    'orderby_desc': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

CricinfoStatsTextResponseParams = TypedDict('CricinfoStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'type': Required[Literal['batting', 'bowling', 'fielding', 'allround', 'fow', 'team', 'official', 'aggregate']],
    'player': NotRequired[str],
    'team': NotRequired[str],
    'opposition': NotRequired[str],
    'host': NotRequired[str],
    'ground': NotRequired[str],
    'season': NotRequired[str],
    'span_min': NotRequired[str],
    'span_max': NotRequired[str],
    'view': NotRequired[Literal['innings', 'match', 'series', 'ground', 'host', 'opposition', 'year', 'season']],
    'orderby': NotRequired[str],
    'orderby_desc': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

CricinfoStatsStreamParams = TypedDict('CricinfoStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'class': Required[Literal[1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 20, 21, 22, 23]],
    'type': Required[Literal['batting', 'bowling', 'fielding', 'allround', 'fow', 'team', 'official', 'aggregate']],
    'player': NotRequired[str],
    'team': NotRequired[str],
    'opposition': NotRequired[str],
    'host': NotRequired[str],
    'ground': NotRequired[str],
    'season': NotRequired[str],
    'span_min': NotRequired[str],
    'span_max': NotRequired[str],
    'view': NotRequired[Literal['innings', 'match', 'series', 'ground', 'host', 'opposition', 'year', 'season']],
    'orderby': NotRequired[str],
    'orderby_desc': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

CricinfoStoryDefaultParams = TypedDict('CricinfoStoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoStoryTextResponseParams = TypedDict('CricinfoStoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoStoryStreamParams = TypedDict('CricinfoStoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoTeamDefaultParams = TypedDict('CricinfoTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoTeamTextResponseParams = TypedDict('CricinfoTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoTeamStreamParams = TypedDict('CricinfoTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoTeamScheduleDefaultParams = TypedDict('CricinfoTeamScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoTeamScheduleTextResponseParams = TypedDict('CricinfoTeamScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoTeamScheduleStreamParams = TypedDict('CricinfoTeamScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoTeamsDefaultParams = TypedDict('CricinfoTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CricinfoTeamsTextResponseParams = TypedDict('CricinfoTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CricinfoTeamsStreamParams = TypedDict('CricinfoTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CricinfoVenueDefaultParams = TypedDict('CricinfoVenueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoVenueTextResponseParams = TypedDict('CricinfoVenueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoVenueStreamParams = TypedDict('CricinfoVenueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoVenueMatchesDefaultParams = TypedDict('CricinfoVenueMatchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CricinfoVenueMatchesTextResponseParams = TypedDict('CricinfoVenueMatchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CricinfoVenueMatchesStreamParams = TypedDict('CricinfoVenueMatchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CricinfoVideosDefaultParams = TypedDict('CricinfoVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoVideosTextResponseParams = TypedDict('CricinfoVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CricinfoVideosStreamParams = TypedDict('CricinfoVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)
