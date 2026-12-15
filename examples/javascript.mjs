import { CricinfoClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CricinfoClient({ apiKey });

  const teams = await client.teams({  });
  console.log("teams", teams);
  const recordsIndex = await client.recordsIndex({  });
  console.log("recordsIndex", recordsIndex);
