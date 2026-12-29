# Changelog

## 1.0.0-rc.7

- Check the saved OpenLinx parameter rule for a disabled setting or a preview definition that always returned zero matches.
- Verify pagination against recorded links, responses and item IDs when the Issues report is empty.

## 1.0.0-rc.6

- Verify filter values and the selected items before merging listing URLs that a crawl stored under one key.
- Show the number of parameter filters, Page availability and response completeness in the shared OpenLinx queries.
- Explain how to replace a manual installation without retaining files from older versions.

## 1.0.0-rc.5

- Ship the instructions, examples and agent prompts in English. Use the repository or a versioned download to install the skill.

## 1.0.0-rc.4

- Require the full `--details` option before including private listing identifiers.

## 1.0.0-rc.3

### Changed

- Report counts in input order by default. Use `--details` for named series, URLs and item IDs.

## 1.0.0-rc.2

### Changed

- Separate duplicate occurrences in one listing segment from returns across any earlier segment. Retain the immediate previous overlap and aggregate counts.
- Choose search engines from the requested market and page language independently of the conversation language.

## 1.0.0-rc.1

Local release candidate dated 2026-12-27.

### Added

- Compare expected product IDs with the items reached through each filter, sort order and sequence of pages.
- Simulate removing links separately and together with an optional offline Python calculator and a sample catalog.
- Test direct visits, continuation links, Load more and infinite scroll, including the last valid page.
- Apply Google and Yandex guidance with worked examples.
- Inspect recorded links, responses and crawl settings with read-only queries for saved OpenLinx crawls.
