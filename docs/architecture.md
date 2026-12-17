# Database design

```mermaid
erDiagram
 PRIMARY_PRICES {
 string date PK
 string region PK
 string type PK
 float average_price
 float total_volume
 string source
 }
 SECONDARY_PRICES {
 string date PK
 string region PK
 string type PK
 float average_price
 float total_volume
 string source
 }
```

These are independent fact tables, not a foreign-key relationship. Primary-only volume breakdown fields are omitted from the diagram for readability; see `sql/schema.sql` for the complete schema. A comparison join is available in the SQL examples. SQLite is generated locally, not distributed.
