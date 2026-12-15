import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CricinfoClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-cricinfo-js/0.1.0" });
    this["ballByBall"] = (...args) => this.request("cricinfo-ball-by-ball", ...args);
    this["calendar"] = (...args) => this.request("cricinfo-calendar", ...args);
    this["commentary"] = (...args) => this.request("cricinfo-commentary", ...args);
    this["grounds"] = (...args) => this.request("cricinfo-grounds", ...args);
    this["liveMatches"] = (...args) => this.request("cricinfo-live-matches", ...args);
    this["match"] = (...args) => this.request("cricinfo-match", ...args);
    this["matchImpactPlayer"] = (...args) => this.request("cricinfo-match-impact-player", ...args);
    this["matchStatistics"] = (...args) => this.request("cricinfo-match-statistics", ...args);
    this["news"] = (...args) => this.request("cricinfo-news", ...args);
    this["photos"] = (...args) => this.request("cricinfo-photos", ...args);
    this["rankings"] = (...args) => this.request("cricinfo-rankings", ...args);
    this["records"] = (...args) => this.request("cricinfo-records", ...args);
    this["recordsIndex"] = (...args) => this.request("cricinfo-records-index", ...args);
    this["rss"] = (...args) => this.request("cricinfo-rss", ...args);
    this["scores"] = (...args) => this.request("cricinfo-scores", ...args);
    this["series"] = (...args) => this.request("cricinfo-series", ...args);
    this["squads"] = (...args) => this.request("cricinfo-squads", ...args);
    this["stats"] = (...args) => this.request("cricinfo-stats", ...args);
    this["story"] = (...args) => this.request("cricinfo-story", ...args);
    this["team"] = (...args) => this.request("cricinfo-team", ...args);
    this["teamSchedule"] = (...args) => this.request("cricinfo-team-schedule", ...args);
    this["teams"] = (...args) => this.request("cricinfo-teams", ...args);
    this["venue"] = (...args) => this.request("cricinfo-venue", ...args);
    this["venueMatches"] = (...args) => this.request("cricinfo-venue-matches", ...args);
    this["videos"] = (...args) => this.request("cricinfo-videos", ...args);
  }
}

export { CricinfoClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CricinfoClient;
