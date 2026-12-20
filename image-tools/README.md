# Benchmark #1 — Bulk image resizers for e-commerce product photos

Status: **5/10 tools measured** (first batch 2026-12-11, published 2026-12-21). N/A = not run yet, never estimated.

## Method
Same 12 SKU product photos for every tool (mixed portrait/landscape/square; SKU-008 1000x1000 and SKU-010 800x800 already below target). Target: longest side 1200 px, smaller images must not be enlarged. Every output file's dimensions and filename checked manually from the downloaded ZIP — not the tool's success screen. Full write-up: https://dev.to/visionwei/i-ran-the-same-12-sku-photos-through-4-bulk-resizers-one-made-the-small-images-bigger-54ba

## Results (first batch, 2026-12-11)

| # | Tool | Sizes correct | Small enlarged? | Filenames | Free batch limit |
|---|------|---------------|-----------------|-----------|------------------|
| 1 | ImageBulk | 12/12 | No (default on) | Original kept | 200 files |
| 2 | iLoveIMG | 12/12 | No (must tick option) | Original kept | 30/task |
| 3 | ResizeImage.dev | 10/12 | Yes — no such option | .jpg→.jpeg | 50 images, 50MB/file |
| 4 | Batch Images (ours, disclosed) | 12/12 after fix | No | Original kept (fixed 2026-12-11) | Local, no upload |
| 5 | weserv images (wsrv.nl) | 12/12 | No | URL transform | N/A |
| 6 | TinyPNG | N/A | N/A | N/A | Not run: no resize control (20 images, 5MB) |
| 7 | Squoosh | N/A | N/A | N/A | Not run: single-image only |
| 8 | Compressor.io | N/A | N/A | N/A | Not run: compression only (10MB/file) |
| 9 | Bulk Resize Photos | N/A | N/A | N/A | Not run yet |
| 10 | Photoroom | N/A | N/A | N/A | Not run: batch behind login |

## Compression datapoint
SnapShrink (ours) on a 12-SKU set: 2,887,280 → 943,620 bytes (**-67.3%**), measured 2026-12.

## Badge
`Benchmarked: 5/10` — second batch (rows 6-10) pending; count rises only with real runs.

## Fixed 10-tool roster (2026-12-21 plan)
First five: ResizePixel, RedKetchup, CompressOrDie, SimpleImageResizer, Optimizilla — all N/A, not yet run with the 12-image set. Remaining five: SVGOMG, Squoosh, TinyPNG, iLoveIMG (measured above: 12/12), CloudConvert. Fixed-roster progress: **1/10**; the 5 measured tools above are the prior batch.
