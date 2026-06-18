# Cinesis Good Fit Test

Small solution for the Cinesis dispatcher fit test.

## Driver Profile

| Field | Extracted value |
| --- | --- |
| Current location | Dallas, TX |
| Current lat/lon | 32.7767, -96.7970 |
| Home base | San Antonio, TX |
| Home lat/lon | 29.4241, -98.4936 |
| Minimum rate | Above $2.00 per mile |
| Equipment | Hotshot / gooseneck / flatbed |
| Weight capacity | 14,500 lb assumed from hotshot gooseneck context |

I treated the capacity as an inferred value because the driver never states an exact number. The driver says he runs a hotshot gooseneck, asks about hotshot flatbeds/goosenecks, and talks in South Texas hotshot lanes rather than 44,000 lb tractor-trailer work.

## Top 3 Eligible Loads

Effective rate/mile = price / (deadhead to origin + loaded miles + deadhead home), using haversine miles.

| Rank | Load ID | Effective rate/mile |
| --- | --- | --- |
| 1 | L03 | 3.098 |
| 2 | L05 | 2.514 |
| 3 | L08 | 2.480 |

## Notes

I extracted the profile from the raw conversation, then filtered before ranking by equipment, weight, valid price/destination, and the driver's stated minimum rate. Incomplete rows are skipped instead of crashing. For example, L07 has no destination coordinates, so it cannot be safely scored. L06 has a missing price and is also over the assumed hotshot capacity. The highest gross price is not enough by itself; the return-home deadhead changes the ranking.

