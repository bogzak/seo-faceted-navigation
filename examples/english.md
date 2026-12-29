# Catalog filter and pagination examples

These fictional shops use stable product IDs. Stock and sort order stay fixed within each test.

## Next drops one of two colors

> Shoppers can choose red and blue together. Next leads to a 404. Should we redirect empty pages to page one?

The shop shows two mugs per page. Selecting both colors should include the two red mugs (R1 and R2) and the two blue mugs (B1 and B2).

| How we opened the page | URL | Result |
|---|---|---|
| Select both colors | `https://mugs.example/cups?color=red&color=blue` | 200, R1 and B1 |
| Follow Next | `https://mugs.example/cups?color=blue&page=2` | 404 |
| Open the second page with both colors directly | `https://mugs.example/cups?color=red&color=blue&page=2` | 200, R2 and B2, end |

**Fix the Next link.** It drops the first color. Blue alone fits on one page, so its second page should still return 404. Redirecting to page one would leave R2 and B2 out of the combined route.

**Retest.** Inspect the link target and follow it. Both colors must stay selected and the four IDs must appear once each across two pages. Open the same target in a fresh session. Expect R2 and B2 and no Next link. Select blue alone and check that B1 and B2 appear without a Next link.

## Load more appears to duplicate two lamps

> Our report adds the card counts before and after a click. It shows six cards for four lamps. Do we need to remove duplicates? We also need a link to the last two lamps that works with JavaScript off.

At `https://lights.example/lamps` the initial list contains L1 and L2. The only control is a button with no link in the source or rendered page. Clicking it returns L3 and L4 and leaves L1, L2, L3 and L4 on screen. Opening `https://lights.example/lamps?page=2` directly returns 200 with L3 and L4 and no further page.

**Correct the count.** The report adds two snapshots of the same growing list (2 + 4). Count the two initial IDs and the two appended IDs once. All four lamps appear exactly once after the click.

**Use a link for Load more.** Replace the button with `<a href="https://lights.example/lamps?page=2">Load more</a>` and enhance it to append results when JavaScript runs. With scripts off, follow the link and verify L3 and L4. With scripts on, check that the list grows to four unique lamps and the control disappears.

## A crawler reports a loop

> The export shows the small backpacks page linking to itself. Do we need to change the pagination template?

The expected small backpacks are S1, S2 and S3. The first page at `https://bags.example/packs?size=s` shows S1 and S2. Its saved HTML links to `https://bags.example/packs?size=s&page=2`. The crawler strips `page` before storing and requesting URLs. Its export records the first address as both source and target. There is no response for the original target.

**Repeat the measurement.** Removing `page` explains the recorded loop. S3 remains unverified. Keep the template unchanged and repeat the same crawl with `page` preserved. Check the original link and final URL for a redirect or a lost size filter.

**Pass condition.** Page two returns 200, keeps size S selected and shows only S3 with no Next link. That gives three of three expected IDs. If the original link sends the visitor back to page one, record the redirect or page behavior before choosing a fix.

## No parameter issues after resuming an old crawl

> OpenLinx reports zero matches for `url-parameters`. Did Next lose the page number?

The shop expects P1, P2 and P3. The first page shows P1 and P2. The recorded Next link targets `/catalog?page=2`. That address returned 200, with `parsed = 1`, `url_query = 'page=2'` and `flagged = 0`. An independent capture of the same response shows P3 and no further link.

**Keep the link.** The [saved rule check](../references/facet-sql.md) returns `enabled = 1` and `preview_placeholder = 1`. The original preview rule could never report a match. Resuming the crawl preserved it. All three expected items are reachable.

**Retest the report.** In an authorized fresh rc1 crawl of just those two pages, keep the page parameter and enable the current rule. Expect one match for page two and the same three items. Removing the parameter would break the route to P3.

## A returning item or a duplicated card?

> The first two portions show `ABB` and `C`. In one build the last portion shows `AA`, in the next it shows `AB`. Did the repeat disappear?

**Partly.** A no longer appears twice within the last portion. Both A and B have returned from the first portion. A comparison only with C misses both returns. Recheck the intended order, pinned cards and the expected assortment.
