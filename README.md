# Task 01: Clean Transaction Records

Swynex Data Analyst Internship, by Akshaya R. The data is **synthetic** practice data.

## Tools and setup
Python 3.8+ (standard library only, nothing to install).

```
python src/clean.py data/retail-sales-raw.csv output
python tests/run_tests.py
```

## Workflow
raw CSV → remove exact duplicates (keep first) → validate → quarantine bad rows → standardise category → calculate sales → reconcile

The raw file is never modified.

## Results
```
input_rows=525
exact_duplicates_removed=25
rows_after_dedup=500
quarantined=17
  invalid date=9
  invalid date; missing unit_price=1
  missing unit_price=7
accepted=483
returned_in_accepted=39
categories_standardised=8
conflicting_order_ids=0
non_returned_sales_total=699180.00
reconciled=True
```

## Files
| Path | Contents |
|---|---|
| data/ | Original input and data dictionary |
| src/clean.py | Cleaning script |
| output/retail-sales-clean.csv | Accepted rows |
| output/quarantine.csv | Rejected rows with reasons |
| output/quality-log.csv | Every removal, quarantine, change and flag |
| output/summary.txt | Row reconciliation |
| tests/ | Test script, synthetic inputs, results and logs |

## Assumptions
- A duplicate means all 8 fields match. Matching amounts alone are kept.
- Dates must be real dates in YYYY-MM-DD form.
- Quantity must be a positive integer, unit_price positive, returned 0 or 1.
- Category labels are trimmed and title-cased.
- sales_amount = quantity × unit_price. Returned rows are kept with it left blank.
- A repeated order_id with differing values would be flagged, not deleted.

## Limitations
- unit_cost is not validated and profit is not calculated.
- Region values are not validated.
- Missing prices and invalid dates are quarantined, not imputed.
- The data dictionary is supplied as .xlsx (the learning guide mentions .csv).
