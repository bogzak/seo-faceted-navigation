# Field workflows for catalog decisions

Use [listing decisions](faceted-navigation.md) for the comparison rules and search guidance.

## New catalog, mockup or release

Specify examples per control. Give the initial state, action, saved URL, expected selected options and IDs, available next step, behavior on direct entry, crawler path and end condition. Label untested behavior as a requirement. Include a selection worth sharing, an unwanted variant and a boundary. A change of URL format requires an explicit goal and a mapping of old selections to working destinations.

For example, select red and sort by price, open the second segment, share its address and use Back. Verify the same list, color and order, the intended page and a way to clear the filter. With equal prices test a stable secondary key. If stock changed between samples, repeat with fixed data before diagnosing a gap.

For two lists on one page, vary each paginator independently and together. Check the ID sequence of each component after every action. Advancing reviews must preserve the product state unless a reset is intentional. When a new filter invalidates page 5, verify the filter action resets its own page or cursor to a valid start. A direct request for an impossible segment is a separate HTTP test.

On a retest compare the same states, paths and source settings, including an unaffected family. Separate a template change from stock movement and crawl configuration. Accept unchanged behavior when the requirements are already met. Report a rollback condition for each risky change.

## Other exports and partial data

Match requested URL, source, raw link target, final response and any redirects without dropping query values. Keep the independent inventory on the left side of the join. A table of page totals alone lacks links, component identity and product membership. Check exclusions, URL normalization, rendering, pagination limits and how blanks are coded. If only direct responses are available, compare their contents and leave route continuity unresolved.

Use a separate series for each list, order and entrance under comparable conditions. For a cumulative load-more DOM take the incoming segment from the response or verified append boundary. Counting the whole growing DOM on every step invents repeats. A cursor that expires before direct reopening needs a separate stability check.

## Optional calculation on many series

Use the Python 3.10+ standard-library helper from the extracted skill ZIP when there is a known ordered continuation path per series. From the skill directory run `python3 -IB scripts/compare_listings.py input.json`. The default JSON omits labels, URLs and product IDs. It lists series and cuts in input order. `repeated` and `repeated_within` count distinct IDs that repeat, `lost` counts distinct missing items. Missing expectations stay null. Add `--details` for the named series, exact ID lists and URLs described below. Keep this output local and remove sensitive values before sharing. The same comparison works by hand.

- Give each series its own name, `start`, optional independent `expected` IDs and a `pages` map keyed by exact address. Supply stable string IDs in observed order. Omit `expected` when unknown. An empty array records a known empty set.
- Set `next` to the next address or to `null` for a verified end. Omit the field for an unknown next step. Omit an unobserved page from `pages`, keeping its known incoming link. Resolve relative links before matching. Model only a single continuation per component. Use a graph for alternate links, replacements, branching or redirects.
- Optional `cuts` name sets of **exact listing targets** whose incoming links, including entry links, would disappear across all supplied series. A cut stops that path. No URL normalization, query rewriting, redirects or inference of robot behavior occurs. Use different inputs for component-specific controls that share a URL. For a single widget change, edit only that series' observed transition in a separate proposed-state copy and compare with the baseline.

```json
{
  "series": {
    "main": {
      "start": "/list",
      "expected": ["A", "B", "C", "D", "E", "F"],
      "pages": {
        "/list": {"ids": ["A", "B", "C"], "next": "/list?page=2"},
        "/list?page=2": {"ids": ["B", "C", "D"], "next": null}
      }
    },
    "price": {
      "start": "/list?sort=price",
      "pages": {
        "/list?sort=price": {"ids": ["D", "A", "F"], "next": "/list?sort=price&page=2"},
        "/list?sort=price&page=2": {"ids": ["B", "C", "E"], "next": null}
      }
    },
    "red": {
      "start": "/list/red",
      "expected": ["B", "F"],
      "pages": {"/list/red": {"ids": ["B", "F"], "next": null}}
    }
  },
  "cuts": {
    "page": ["/list?page=2", "/list?sort=price&page=2"],
    "sort": ["/list?sort=price", "/list?sort=price&page=2"]
  }
}
```

The baseline has six distinct items and twelve series-item pairs. The main sequence repeats B and C and lacks E and F. Either cut alone removes the last observed route to E. Together they lose D and E across these entrances. Restore main coverage before reducing variants.

Read each step separately. `repeated_within` maps an ID repeated in this portion to its full occurrence count. `overlap_previous` lists IDs shared with the last portion. `overlap_earlier` covers all prior portions including the last. For `ABB → C → AA`, the last step has two occurrences of A, no immediate overlap and a return of A from the first step. For `ABB → C → AB` it returns A and B without a local duplicate. Both series have the same aggregate `repeated_ids`. Retest pinned cards separately from unstable ordering.

Inspect `stop` and `at` first. Only `end` reaches a declared end. `cycle`, `unknown_next`, `unobserved` and `cut` mark boundaries. A step with zero new IDs does not end a series. `unseen_expected` and `outside_expected` are null without an inventory. `lost_ids` describes the loss of observed paths only. Check `unmatched_targets` for URL or coverage mismatches. Other paths may exist outside the supplied data.
