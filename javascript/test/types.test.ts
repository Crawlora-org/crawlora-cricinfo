import { CricinfoClient } from "../src/index.js";

const client = new CricinfoClient({ apiKey: "test-key" });
void client.ballByBall({"url": "sample"});
void client.request("cricinfo-ball-by-ball", {"url": "sample"});
const streamResponse: Promise<Response> = client.request("cricinfo-ball-by-ball", {"url": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("cricinfo-ball-by-ball", {"url": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.ballByBall({"url": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("cricinfo-ball-by-ball", {"url": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("cricinfo-ball-by-ball", {"url": "sample"}, { responseType: "text" });
void rawText;


void client.calendar();
void client.request("cricinfo-calendar");
// @ts-expect-error The selected operation requires its documented params.
void client.ballByBall();
