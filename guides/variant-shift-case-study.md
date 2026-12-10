# One Shopify handle, three variants, and four changes hiding in a two-row CSV

A merchandiser wants to rename one mug color from Ocean to Deep Ocean. The candidate CSV contains the new spelling and has valid headers. Comparing it with a same-scope baseline reveals three other changes to review before a matching-handle overwrite.

Developer QA Studio makes Variant Shift. This AI-written case study uses a synthetic catalog and reports what its offline checker actually found. The browser demo lets you edit the example without connecting a store. [Interactive Shopify variant demo](https://developer-release-checks.peakedart9.chatgpt.site/variant-shift/)

## Reconstruct the two snapshots

The handle in every row is `camp-mug`. The baseline contains Ocean, Sand and Green with SKUs `001`, `002` and `003`. The candidate contains Deep Ocean and Sand. Keep the SKU and barcode columns as text when reading or editing either file. Numeric conversion changes identity strings such as `001` and strips leading zeros from barcodes.

| Field or row | Baseline | Candidate | What needs a decision |
| --- | --- | --- | --- |
| Vendor on the leading product row | North, Co. | Empty cell in an included column | Restore the value if the vendor should remain |
| Option on SKU 001 | Ocean | Deep Ocean | Confirm the rename and downstream variant-ID dependencies |
| Barcode on SKU 001 | 0012345 | Empty cell in an included column | Retain the original barcode if clearing it was accidental |
| Green variant, SKU 003 | Present | Absent | Confirm the candidate covers the same intended variant set |

The comma in the vendor name is inside a quoted CSV field. Use a CSV parser when comparing these files. A plain split on commas moves fields to the wrong columns.

## Decide which changes are intentional

For this example, match rows inside the same product handle using a unique SKU. Review ambiguous SKU matches manually. Once `001` is matched, comparing the option values identifies a rename even though the row identity you chose stayed stable. Shopify warns that changing option values during CSV import can change variant IDs. This matters when another integration keeps those IDs. [Shopify import guidance](https://help.shopify.com/en/manual/products/import-export/import-products)

Check header presence before comparing values. With a matching-handle overwrite, an included blank field can clear existing data. An omitted optional column has different semantics, and removing columns required by another field can change import behavior. Treat the absent Green row as a snapshot difference until you establish that both exports cover the same products and variants. A local diff alone cannot establish what happened in a live store.

To isolate the intended rename in this fixture, restore the original vendor, barcode and Green row in the candidate. Keep the option rename only if its ID consequences are acceptable. Rehearse the resulting file in a development store before production. [Shopify product CSV format](https://help.shopify.com/en/manual/products/import-export/using-csv)

## Measured results and control

On macOS 26.5.2 arm64 with Python 3.11.0, 30 fresh CLI processes each compared the three-row baseline with the two-row candidate and wrote a new HTML and JSON report directory. After one warm-up, median end-to-end time was **34.5 ms**, with a range of 33.3–40.3 ms. Each run exited 1 with two blank-field findings, one option change and one missing variant. Comparing the baseline against itself exited 0 with zero findings. These measurements describe the included tiny files and include interpreter startup and filesystem writes. [Rendered sample report](https://developer-release-checks.peakedart9.chatgpt.site/samples/variant-example.html)

With the offline edition’s example files, use two fresh output directories to repeat the comparison and its control:

```sh
python3 shift.py examples/before.csv examples/after.csv review-changes
python3 shift.py examples/before.csv examples/before.csv review-control
```

For a single export, the free Action reports repeated SKUs and their record numbers. For this two-snapshot exercise, the browser demo is available immediately. [Free SKU Action](https://github.com/vova12345678910/variant-shift-shopify-csv) · [Try the comparison](https://developer-release-checks.peakedart9.chatgpt.site/variant-shift/)
