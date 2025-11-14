#!/usr/bin/env python
import arxiv
import tinydb
import yaml

ingesteddb = tinydb.TinyDB("ingestion/ingested.json")


search = arxiv.Search(
    query = "LLM Security",
    max_results = 10,
    sort_by = arxiv.SortCriterion.SubmittedDate
)

client = arxiv.Client()

# client.results returns a generator, so we need to convert it to a list
results: list[arxiv.Result] = list(client.results(search))


r: arxiv.Result
for r in results:
    print(r.title)
    print(r.summary)
    print(r.published)
    print(r.updated)
    print(r.pdf_url)
    print("\n\n")
