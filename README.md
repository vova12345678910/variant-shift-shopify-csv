# Variant Shift Shopify SKU Check

[![Verify SKU fixtures](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml?query=branch%3Amain)

[Try the editable Shopify option-change example](https://developer-release-checks.peakedart9.chatgpt.site/variant-shift/).

Check one Shopify product CSV for repeated nonempty SKUs. Matching is exact and case-sensitive, so the SKU values `001`, `1` and ` 001` stay distinct. Duplicate SKUs can be intentional. The checker reports their CSV record numbers for review. It reads legacy `Variant SKU` and current `SKU` headers, including UTF-8 BOM, quoted commas and multiline fields.

Run `python3 check.py products.csv` with Python 3.9 or later. Exit 0 means no duplicates, 1 means repeated SKUs, and 2 means unreadable or malformed input.

Try this two-row CSV locally with the free checker:

```csv
Handle,Variant SKU
shirt,001
coat,001
```

Save it as `products.csv` and run `python3 check.py products.csv`. The checker reports `'001' — records 2, 3` and exits 1. Change the coat SKU to `1` and rerun. The checker reports `0 repeated SKU groups.` and exits 0.

To run the same check in GitHub Actions, commit the CSV to your repository and add these steps to a job:

```yaml
steps:
  - uses: actions/checkout@v4
  - uses: vova12345678910/variant-shift-shopify-csv@bf5f21fbd7a4bbdc6b450bdc5c8c83ee73b03455
    with:
      candidate: products.csv
```

[View the HTML report produced by the paid example](https://developer-release-checks.peakedart9.chatgpt.site/samples/variant-example.html).

**Included sample guarantee.** The paid example compares three before and two after variants. It reports the option change from Ocean to Deep Ocean for SKU 001, the missing Green variant, and the cleared vendor and barcode. Baseline against itself produces zero findings.

Variant Shift ($49 one-time agency license) compares two snapshots and exports an offline HTML review and JSON findings. It flags matching-handle overwrite risks, missing variants, ambiguous option/SKU matches and option changes. The buyer supplies two CSV files and chooses a new output directory.

[Buy Variant Shift Agency · $49 one-time license](https://app.lava.top/products/adc61fed-a162-4a59-b43f-2902aa189191)

Read Shopify’s guidance on matching-handle overwrite, omitted columns and option value changes. [Shopify product imports](https://help.shopify.com/en/manual/products/import-export/import-products)
