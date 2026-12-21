---
name: literature-search-strategy
description: Builds a reproducible literature search strategy with defined scope, search strings, and screening criteria for a research question.
category: research
version: 1.0.0
tags: [literature-review, search-strategy, research-methods]
triggers: [literature search, find related work, search strategy for review]
---

# Literature Search Strategy

## When to use
Use at the start of a review, thesis chapter, or new research direction, when the search must be defensible and repeatable rather than a pile of bookmarks.

## Inputs
- The research question stated precisely enough to derive concepts from it
- Scope decisions: date range, publication types, languages, and venues
- Databases and indexes available, plus citation-chasing tools
- Inclusion and exclusion criteria drafted before searching begins

## Workflow
1. Break the question into concepts, then list synonyms, abbreviations, and older terminology for each concept.
2. Build a search string per database, adapting syntax to that index while keeping the logic identical.
3. Pilot the string and inspect the first results for relevance; adjust terms that pull in noise or miss known key papers.
4. Validate recall by checking that a seed set of papers you already know must be found is actually retrieved.
5. Run the final searches, export results with full metadata, and deduplicate across databases.
6. Screen titles and abstracts against the criteria, recording a reason for every exclusion at full-text stage.
7. Chase citations forward and backward from included papers until new rounds stop adding relevant work.
8. Document everything: strings, dates run, hit counts, and screening decisions, so another researcher can reproduce the search.

## Output format
A search protocol document containing: the research question and scope, concept and synonym table, exact string per database with date run and hits returned, screening criteria, a flow summary of records at each stage, and the final included set with bibliographic details.

## Quality checks
- Seed papers known in advance are all retrieved by the final strings
- Criteria were fixed before screening and applied consistently
- Exclusion reasons at full-text stage are recorded per paper
- The protocol is complete enough for independent reproduction

## Pitfalls
- Searching one database and treating its coverage as the whole field
- Using only current terminology and missing earlier work under different names
- Loosening criteria mid-screening to include a favoured paper
- Reporting hit counts without the strings and dates that produced them
- Stopping at the first page of results sorted by relevance rather than screening systematically
- Losing track of which database each included paper came from
