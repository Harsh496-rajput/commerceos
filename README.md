# CommerceOS

Track quantities and item valuations without a full point-of-sale platform.

## Overview and existing setup

Local inventory tracker with stock, unit prices, valuation, search and export. No checkout or payment processing.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. 

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and localStorage.

## System architecture

```mermaid
flowchart TD
    N0["Product details and stock quantity"] --> N1
    N1["Unit price validation"] --> N2
    N2["Inventory records"] --> N3
    N3["Quantity times unit price"] --> N4
    N4["Search and JSON export"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Create inventory item"] --> N1
    N1["Enter stock and unit price"] --> N2
    N2["Review item valuation"] --> N3
    N3["Update active or archived status"] --> N4
    N4["Export inventory"]
```

## How to use

1. Create inventory item.
2. Enter stock and unit price.
3. Review item valuation.
4. Update active or archived status.
5. Export inventory.

## Project structure

```text
commerceos/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Add quantity 5 at unit price 20 and verify valuation.
- [ ] Update status and search records.
- [ ] Refresh and inspect export.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/commerceos) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
