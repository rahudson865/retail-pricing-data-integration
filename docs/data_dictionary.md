# Data dictionary

| Field | Type | Meaning |
|---|---|---|
| date | ISO text | Reporting date |
| region | text | Source market label |
| type | text | Conventional or organic |
| average_price | real | Reported average price, USD |
| total_volume | real | Reported volume |
| source | text | Input filename |
| plu_4046, plu_4225, plu_4770 | real | Primary volume by PLU code |
| total_bags, small_bags, large_bags, xlarge_bags | real | Primary bag volume fields |
| year | integer | Primary reporting year |

Last three rows apply only to primary data. Date, region, and type form the composite key in each table.
