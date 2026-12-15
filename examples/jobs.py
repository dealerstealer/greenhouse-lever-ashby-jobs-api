"""Print open jobs from Greenhouse, Lever and Ashby boards.
pip install apify-client ; export APIFY_TOKEN=...
"""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("dealerstealer/greenhouse-lever-ashby-jobs").call(run_input={
    "boards": ["greenhouse:gitlab", "lever:netflix", "ashby:openai"],
    "onlyNew": False,
    "maxJobsPerBoard": 50,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job.get("company"), "|", job.get("title"), "|", job.get("location"), "|", job.get("url"))
