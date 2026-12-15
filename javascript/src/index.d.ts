import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CricinfoClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ballByBall(params: OperationParamsMap["cricinfo-ball-by-ball"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendar(params?: OperationParamsMap["cricinfo-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  commentary(params: OperationParamsMap["cricinfo-commentary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  grounds(params?: OperationParamsMap["cricinfo-grounds"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  liveMatches(params?: OperationParamsMap["cricinfo-live-matches"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  match(params: OperationParamsMap["cricinfo-match"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchImpactPlayer(params: OperationParamsMap["cricinfo-match-impact-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchStatistics(params: OperationParamsMap["cricinfo-match-statistics"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["cricinfo-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  photos(params?: OperationParamsMap["cricinfo-photos"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rankings(params: OperationParamsMap["cricinfo-rankings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  records(params: OperationParamsMap["cricinfo-records"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recordsIndex(params?: OperationParamsMap["cricinfo-records-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rss(params: OperationParamsMap["cricinfo-rss"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scores(params?: OperationParamsMap["cricinfo-scores"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  series(params: OperationParamsMap["cricinfo-series"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  squads(params: OperationParamsMap["cricinfo-squads"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stats(params: OperationParamsMap["cricinfo-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  story(params: OperationParamsMap["cricinfo-story"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["cricinfo-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamSchedule(params: OperationParamsMap["cricinfo-team-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params?: OperationParamsMap["cricinfo-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venue(params: OperationParamsMap["cricinfo-venue"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueMatches(params: OperationParamsMap["cricinfo-venue-matches"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videos(params?: OperationParamsMap["cricinfo-videos"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ballByBall(params: OperationParamsMap["cricinfo-ball-by-ball"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendar(params?: OperationParamsMap["cricinfo-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  commentary(params: OperationParamsMap["cricinfo-commentary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  grounds(params?: OperationParamsMap["cricinfo-grounds"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  liveMatches(params?: OperationParamsMap["cricinfo-live-matches"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  match(params: OperationParamsMap["cricinfo-match"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchImpactPlayer(params: OperationParamsMap["cricinfo-match-impact-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchStatistics(params: OperationParamsMap["cricinfo-match-statistics"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["cricinfo-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  photos(params?: OperationParamsMap["cricinfo-photos"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rankings(params: OperationParamsMap["cricinfo-rankings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  records(params: OperationParamsMap["cricinfo-records"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recordsIndex(params?: OperationParamsMap["cricinfo-records-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rss(params: OperationParamsMap["cricinfo-rss"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scores(params?: OperationParamsMap["cricinfo-scores"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  series(params: OperationParamsMap["cricinfo-series"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  squads(params: OperationParamsMap["cricinfo-squads"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stats(params: OperationParamsMap["cricinfo-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  story(params: OperationParamsMap["cricinfo-story"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["cricinfo-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamSchedule(params: OperationParamsMap["cricinfo-team-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params?: OperationParamsMap["cricinfo-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venue(params: OperationParamsMap["cricinfo-venue"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueMatches(params: OperationParamsMap["cricinfo-venue-matches"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videos(params?: OperationParamsMap["cricinfo-videos"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  ballByBall(...args: OperationRequestArgs<"cricinfo-ball-by-ball">): Promise<OperationResponseMap["cricinfo-ball-by-ball"]>;
  calendar(...args: OperationRequestArgs<"cricinfo-calendar">): Promise<OperationResponseMap["cricinfo-calendar"]>;
  commentary(...args: OperationRequestArgs<"cricinfo-commentary">): Promise<OperationResponseMap["cricinfo-commentary"]>;
  grounds(...args: OperationRequestArgs<"cricinfo-grounds">): Promise<OperationResponseMap["cricinfo-grounds"]>;
  liveMatches(...args: OperationRequestArgs<"cricinfo-live-matches">): Promise<OperationResponseMap["cricinfo-live-matches"]>;
  match(...args: OperationRequestArgs<"cricinfo-match">): Promise<OperationResponseMap["cricinfo-match"]>;
  matchImpactPlayer(...args: OperationRequestArgs<"cricinfo-match-impact-player">): Promise<OperationResponseMap["cricinfo-match-impact-player"]>;
  matchStatistics(...args: OperationRequestArgs<"cricinfo-match-statistics">): Promise<OperationResponseMap["cricinfo-match-statistics"]>;
  news(...args: OperationRequestArgs<"cricinfo-news">): Promise<OperationResponseMap["cricinfo-news"]>;
  photos(...args: OperationRequestArgs<"cricinfo-photos">): Promise<OperationResponseMap["cricinfo-photos"]>;
  rankings(...args: OperationRequestArgs<"cricinfo-rankings">): Promise<OperationResponseMap["cricinfo-rankings"]>;
  records(...args: OperationRequestArgs<"cricinfo-records">): Promise<OperationResponseMap["cricinfo-records"]>;
  recordsIndex(...args: OperationRequestArgs<"cricinfo-records-index">): Promise<OperationResponseMap["cricinfo-records-index"]>;
  rss(...args: OperationRequestArgs<"cricinfo-rss">): Promise<OperationResponseMap["cricinfo-rss"]>;
  scores(...args: OperationRequestArgs<"cricinfo-scores">): Promise<OperationResponseMap["cricinfo-scores"]>;
  series(...args: OperationRequestArgs<"cricinfo-series">): Promise<OperationResponseMap["cricinfo-series"]>;
  squads(...args: OperationRequestArgs<"cricinfo-squads">): Promise<OperationResponseMap["cricinfo-squads"]>;
  stats(...args: OperationRequestArgs<"cricinfo-stats">): Promise<OperationResponseMap["cricinfo-stats"]>;
  story(...args: OperationRequestArgs<"cricinfo-story">): Promise<OperationResponseMap["cricinfo-story"]>;
  team(...args: OperationRequestArgs<"cricinfo-team">): Promise<OperationResponseMap["cricinfo-team"]>;
  teamSchedule(...args: OperationRequestArgs<"cricinfo-team-schedule">): Promise<OperationResponseMap["cricinfo-team-schedule"]>;
  teams(...args: OperationRequestArgs<"cricinfo-teams">): Promise<OperationResponseMap["cricinfo-teams"]>;
  venue(...args: OperationRequestArgs<"cricinfo-venue">): Promise<OperationResponseMap["cricinfo-venue"]>;
  venueMatches(...args: OperationRequestArgs<"cricinfo-venue-matches">): Promise<OperationResponseMap["cricinfo-venue-matches"]>;
  videos(...args: OperationRequestArgs<"cricinfo-videos">): Promise<OperationResponseMap["cricinfo-videos"]>;
}
export { CricinfoClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CricinfoClient;
