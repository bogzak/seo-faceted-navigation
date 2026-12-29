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

## Could the parameter rule report a match?

Use the same stable copy for all queries. Read the setting saved with the crawl. `linx rules show` can reflect today's settings. Compare the stored definition as text. Never run SQL taken from an unknown file.

```sql
SELECT enabled,
       reproduce_sql = 'SELECT id AS url_id, NULL AS detail FROM urls WHERE 0' AS preview_placeholder
FROM rules
WHERE id = 'url-parameters'
```

- With `enabled = 0` the rule was disabled. No row means the rule is missing from this table. If the export omits the table or a required column, mark the check unavailable.
- A value of 1 in `preview_placeholder` identifies an older definition that always returned zero rows, even when enabled. Resuming the original 18-rule preview crawl preserves it. A zero excludes only this exact definition. A null value leaves the definition unknown.
- A stopped crawl can have partial coverage. During resume, saved matches can still belong to an earlier pass. Check the addresses and responses below independently. Use a fresh crawl only with authorization.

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

`flagged` means a stored match of `url-parameters`. For a new rc1 crawl, compare it with `parsed = 1` and a nonempty `url_query`. A zero in `flagged` alone cannot establish that the address has no parameters. Include path facets, skipped URLs, errors and unparsed responses via `urls`. A blocked target may have a link but no observed status or canonical. For raw directives and canonical occurrences see [response and declaration queries](openlinx.md).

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
