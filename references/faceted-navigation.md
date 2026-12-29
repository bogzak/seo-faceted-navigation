# Decide what a catalog change would remove

Topic `faceted-navigation.listings`. Google and Yandex web search, reviewed 2026-12-27. Use with [evidence and acceptance](evidence.md).

## Compare each selection

Freeze time, market, locale, availability, user state and sort as far as the data allow. Keep one series per entrance, listing component, selection and order. The same URL can host several lists. Identify the main results from markup or a reliable mapping. Keep promotions, recommendations and navigation separate. Match by the agreed item, SKU or entity ID. When only card URLs are available, report distinct URLs and the identity limitation.

1. Start at the agreed entrance. Follow actual continuation links for that list. Verify the filter, order and component persist. A guessed page address that loads directly proves only direct access. Mark an unresolved next step, cap, skipped response, state reset or cycle as a boundary. Test the final valid segment and the behavior beyond it when authorized.
2. Keep ordered IDs per segment. Count distinct IDs across the series, repetitions within and between segments, and differences from the expected set. Check stability at ties and stock changes. Different first pages can belong to sorts with the same overall membership. Without a trusted inventory report observations only. With an unfinished series report expected IDs still unseen, leaving actual absence open.
3. Compare **distinct (series, item) pairs** with **distinct items across series**. Other categories, sort orders or a second widget can hide a broken primary route. Keep feed and sitemap discoveries separate from navigation. Claim site-wide coverage only for a complete graph and agreed inventory.
4. Before limiting routes, replay each proposed change separately and together from the same entrances. Remove only the affected links, model replacement destinations explicitly, or stop that robot at a blocked URL. Canonical and `noindex` do not delete hyperlinks. Name IDs lost from each series and across all scoped routes, along with surviving paths. Restore required access before removing the last route. Recheck user selections even when no ID disappears.

For multiple widgets advance each separately and in both orders. Check that the other list retains its state on direct entry and return. When the observed states meet the requirements, record a pass. A repeated slice without a known ordering contract calls for verification before assigning a template fix.

## Test what a key controls

Preserve the raw path, repeated keys, value order, escaping and fragments. Vary one thing at a time. For interacting controls compare neither, each alone and both. Test repeated identical values separately from legitimate multi-select and order-sensitive sorting. Compare main results, next link, selected options, price, location and available actions on a fresh direct visit.

| Observation | Decision |
|---|---|
| A repeatable selection addresses a distinct need | Consider a landing page when intent, demand, useful inventory and owner goals support it. Check the actual selection and direct path. Without those signals retain the function and defer the search decision. No universal item threshold applies. |
| A sort or view changes order only across complete series | Preserve the control. Limit generation of unwanted variants only after proving adequate alternative paths. Keep a working address when sharing or returning to that view matters. |
| A tracking key appears inert | Test the same key across relevant templates and mixed URLs, including page 2. Prefer untagged internal destinations where equivalent. Preserve attribution and offers. |
| Path facets and query variants coexist | Compare their behavior before consolidating equivalents. Generate one consistent order for path filters. Use `&` between query parameters. For multi-select ensure repeated values retain their intended meaning. |
| New URLs keep repeating items | Record a bounded trace of source, target, added IDs and the next generated value. Stop at a repeated state or the agreed limit. A finite cycle, a repeated slice and unbounded URL generation are different findings. Inspect the boundary rule before calling it infinite. Use comparable verified robot logs to quantify requests or savings. |

## Protect continuation and empty states

- [Google pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) recommends sequential `<a href>` links, distinct URLs and a canonical for each real page in a series. A second page with different items pointing to page one deserves review even when the crawler followed its links. Google and [Yandex](https://yandex.ru/support/webmaster/ru/yandex-indexing/site-indexing) ignore `rel=next/prev` for this purpose. Check the actual hyperlink.
- For load more or infinite scroll, compare source HTML, rendered links before interaction, the next request and IDs after a click or scroll. Check a fresh direct opening separately from reload and Back. If discovery depends on interaction, supply sequential links to stable segments or verify another required discovery route. [Google's lazy loading guide](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading) covers updating the visible segment's URL via History API. A fragment alone cannot identify a separate page for Google.
- [Google's facet guidance](https://developers.google.com/crawling/docs/faceted-navigation) recommends a 404 at the requested URL for combinations with no results, duplicate filters, impossible combinations and nonexistent pages. End continuation links at the boundary. [An empty retained category](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites) can use `noindex`, or 404 if removed from site navigation and search. Confirm the condition first. Out-of-stock items still listed, an API failure, a region mismatch and an incomplete render require different checks.

## Scope the remedy

- **Google**. For unwanted crawl volume, inspect link generation and narrowly scoped [crawl controls](https://developers.google.com/search/docs/crawling-indexing/robots/intro). A blocked URL can still appear in search. To exclude an accessible page via [`noindex`](https://developers.google.com/search/docs/crawling-indexing/block-indexing), the robot must be able to read it. Compare content before recommending canonical consolidation.
- **Yandex**. Consider [Clean-param](https://yandex.ru/support/webmaster/ru/robot-workings/clean-param) only for keys proven irrelevant to content in the specified path scope. An omitted path applies site-wide. Check [Webmaster GET settings](https://yandex.ru/support/webmaster/ru/indexing-options/get-parameters) separately. In a conflict with robots.txt the prohibiting rule prevails. Missing account data leaves the effective setting uncertain.
- For each proposed rule test an intended match, a meaningful exception, a mixed URL and the last needed card. Report which paths survive and which status, link, selection and IDs must be seen on retest. Revert or narrow the change if it drops a required choice or path.
