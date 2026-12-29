# SEO Faceted Navigation

**Can we remove links to sorted pages without hiding products?** This Agent Skill checks catalog filters, sorting and pagination for Google and Yandex. Give it a mockup, a saved crawl or a list of product IDs in page order. It identifies which selections and paths would change and gives the developer a way to test the result.

[Examples](examples/english.md) · [Skill instructions](SKILL.md) · [Browse all SEO skills for Google and Yandex](https://github.com/bogzak/seo-skills)

## Six cards, four products

At `shop.example` the main listing should show products A through F exactly once. The team wants to remove links to second pages and links to the price sort. Here are all three recorded paths at the same stock level.

| Listing | Page 1 | Page 2 | Distinct products |
|---|---|---|---|
| Main | A, B, C | B, C, D | 4 |
| By price | D, A, F | B, C, E | 6 |
| Red | B, F | Ends on page 1 | 2 |

**Keep both groups of links for now.** The main listing repeats B and C and misses E and F. Only the second page of the price sort leads to E. D appears on page 2 of the main list and page 1 of the price sort.

| Links removed in the simulation | Products that lose every recorded route | Products still reachable |
|---|---|---|
| Both second pages (`page`) | E | 5 |
| Both price URLs (`sort`) | E | 5 |
| Both changes together | D, E | 4 |

**Developer check.** Keep A, B and C on page 1 of the main list. Follow its Next link, then open the destination directly in a fresh session. Both visits should show D, E and F once each and no further Next link.

Repeat the simulation with the corrected list. Removing price links alone should now leave all six products reachable. Removing both groups would still lose D and E. Keep pagination and check that shoppers can still choose and share the price order before changing its links.

## Start in chat

Attach the single Markdown edition and paste the listing table above, or use the installed skill with [the sample data](examples/listings.json). Ask in your own language.

> The main list must show A through F once each. Which products would we lose if we removed links to page 2, the price sort, or both? Trace D in each case and give me a test for the main list.

## Run from the folder

From the root of the assembled folder or extracted ZIP, run the [optional calculator](scripts/compare_listings.py) with Python 3.10 or later. It reads the sample offline using only the standard library and prints JSON.

```sh
python3 -IB scripts/compare_listings.py examples/listings.json --details
```

This synthetic example requests labels, URLs and item IDs. Omit `--details` to see only counts and stop reasons in input order. Keep detailed reports private.

All three series should have `stop` set to `end`. Expect **6** for `baseline.distinct_items` and **12** for `baseline.series_item_pairs` (4 + 6 + 2). Both `cuts.page.lost_ids` and `cuts.sort.lost_ids` should contain only `E`. Look for `["D", "E"]` in `combined.lost_ids`.

The calculator follows the recorded links and simulates removing exact targets. Other routes, browser behavior and search index status require separate checks.

## Install

Review the [skill instructions](SKILL.md). From your project directory, run the [skills CLI](https://github.com/vercel-labs/skills) for the agents you use.

```sh
npx skills add bogzak/seo-faceted-navigation --project --agent codex --agent claude-code
npx skills list --project
```

Open a new session. Use `$seo-faceted-navigation` in Codex or `/seo-faceted-navigation` in Claude Code.

For a specific version, open the [releases](https://github.com/bogzak/seo-faceted-navigation/releases), download `seo-faceted-navigation.zip` and verify it against `SHA256SUMS`. Extract the ZIP into an empty folder. Place the entire `seo-faceted-navigation` folder in `.agents/skills/` for Codex or `.claude/skills/` for Claude Code.

For a manual update, save your edits outside the skills directory. Move the previous skill folder out of that directory before installing the new one. Extracting over an old copy can leave retired files in place.

If you extracted the folder next to your project, you can also install it from there.

```sh
npx skills add ../seo-faceted-navigation --project --agent codex --agent claude-code
```

## Included guides

- [Decide which listings to keep](references/faceted-navigation.md) using filter behavior, item coverage and search engine guidance.
- [Prepare data and release tests](references/faceted-navigation-cases.md) for the JSON calculator, partial exports or multiple lists.
- [Check the evidence](references/evidence.md) for a change against owner goals, observed responses and search engine reports.
- Inspect an optional OpenLinx schema 1 snapshot with read-only queries for [listing paths](references/facet-sql.md) and [response details](references/openlinx.md).

[Change history](CHANGELOG.md) · [License](LICENSE)
