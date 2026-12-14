# Greenhouse, Lever & Ashby Jobs API

Get every open job from any company that hosts its career page on **Greenhouse**, **Lever** or **Ashby** — as clean JSON, with one API call. No login, no API key for the job boards, no proxies.

**Run it here:** https://apify.com/dealerstealer/greenhouse-lever-ashby-jobs

- **Input:** company career URLs (`https://boards.greenhouse.io/gitlab`) or short tokens (`lever:netflix`, `ashby:openai`)
- **Output per job:** `ats`, `company`, `id`, `title`, `department`, `location`, `remote`, `url`, `postedAt`, `salary` (when published), `isNew`
- **Only-new mode:** the first run returns all jobs; every later run returns only jobs that were not there before — ready-made job alerts
- **Price:** $1.29 per 1,000 jobs. Failed boards and errors are free.

## Who uses this

- Recruiters and sourcers tracking hiring at target companies
- Job boards and newsletters that need fresh postings every day
- Sales teams using hiring as a buying signal ("company X just opened 5 data-engineer roles")
- AI agents that need structured job data (works with the Apify MCP server)

## Quick start (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~greenhouse-lever-ashby-jobs/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"boards":["https://boards.greenhouse.io/gitlab","lever:netflix","ashby:openai"],"onlyNew":false,"maxJobsPerBoard":50}'
```

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/greenhouse-lever-ashby-jobs").call(run_input={
    "boards": ["greenhouse:gitlab", "lever:netflix", "ashby:openai"],
    "titleContains": ["engineer"],
    "remoteOnly": True,
    "onlyNew": False,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["company"], "|", job["title"], "|", job["location"], "|", job["url"])
```

## Node.js

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/greenhouse-lever-ashby-jobs').call({
  boards: ['greenhouse:gitlab', 'lever:netflix', 'ashby:openai'],
  onlyNew: true, // daily schedule = only jobs posted since the last run
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length, 'jobs');
```

## Input options

| Field | Type | What it does |
|---|---|---|
| `boards` | array | Career page URLs or `ats:token` |
| `onlyNew` | boolean | Return only jobs not seen in earlier runs (default `true`) |
| `titleContains` | array | Keep jobs whose title contains any of these words |
| `locationContains` | array | Keep jobs whose location contains any of these words |
| `remoteOnly` | boolean | Only jobs marked remote |
| `maxJobsPerBoard` | integer | Cap per board (default 1000) |

## Daily job alerts in 2 minutes

1. Open the actor on Apify and save your boards as a task.
2. Add a schedule (for example every morning) with `onlyNew: true`.
3. Send the dataset to Slack, email, Google Sheets or a webhook with Apify integrations.

A free Apify account includes monthly credits, enough to try this without a card.

## More job data

- Workable, Recruitee and SmartRecruiters jobs: https://apify.com/dealerstealer/smb-ats-jobs-workable-recruitee-smartrecruiters
- Remote jobs feed from 5 boards: https://apify.com/dealerstealer/remote-jobs-feed-5-boards

Data comes from the public job-board APIs of the ATS vendors. Questions or a missing ATS? Open an issue.
