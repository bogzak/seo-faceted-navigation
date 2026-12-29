# Inspect one OpenLinx listing snapshot

Tested with OpenLinx 0.1.0rc1, SQLite schema 1. Pin the crawl ID or file. Inspect read-only, for example `linx sql --crawl <id-or-path> --file <query.sql>` per query or local SQLite `mode=ro`. Reduce queries to available fields for partial exports. Check row limits, scope by source and template as needed, and keep status and unresolved targets in the denominator. Redact sensitive parameter values. Avoid exporting the full configuration.

## Did the crawl preserve this state?

```sql
SELECT state, stop_reason, schema_version,
       json_extract(config, '$.crawl.strip_params') AS stripped,
       json_extract(config, '$.crawl.ignore_robots') AS ignore_robots,
       json_extract(config, '$.crawl.max_urls') AS cap
FROM crawl
```

Check seed, mode, exclusions, depth, skips and parser coverage too. A completed run can omit an entire family. `strip_params` removes matching keys before recording and requesting URLs. A next link normalized back to its source may be a measurement artifact. Recover the original href or compare an authorized snapshot without stripping. A missing setting is unknown. A fragment may also disappear in normalization.

## Which addresses have actual responses?

```sql
SELECT u.url, u.in_scope, u.fetch_state, u.skip_reason, u.blocked_by_robots_txt,
       u.status_code, u.parsed, u.parse_error, u.body_truncated,
       p.url_query, p.canonical_url, p.canonical_count, p.indexability_status,
       EXISTS (SELECT 1 FROM affected_urls a
               WHERE a.url_id = u.id AND a.rule_id = 'url-parameters') AS flagged
FROM urls u LEFT JOIN pages p ON p.url_id = u.id
WHERE u.is_internal = 1
ORDER BY u.id
```

`flagged` means a stored match of `url-parameters`. In this version the rule targets parsed pages with nonempty query strings. Check that the rule ran. Include path facets, skipped URLs, errors and unparsed responses via `urls`. A blocked target may have a link but no observed status or canonical. For raw directives and canonical occurrences see [response and declaration queries](openlinx.md).

## Which transitions were recorded?

```sql
SELECT s.url AS source, l.ordinal, l.followed, t.url AS target, t.status_code,
       t.fetch_state, t.skip_reason
FROM links l JOIN urls s ON s.id = l.source_url_id
JOIN urls t ON t.id = l.target_url_id
WHERE l.type = 'hyperlink' AND s.is_internal = 1 AND t.is_internal = 1
ORDER BY s.id, l.ordinal
```

`ordinal` follows response order. Identify the list, item destinations, continuation control and any redirects with independent markup or a reliable mapping before counting. Keep a separate view of recorded versus followed links. OpenLinx alone cannot establish inventory, user interaction, robot traffic, demand or engine selection. Apply [listing decisions](faceted-navigation.md) only to the scope the data support.
