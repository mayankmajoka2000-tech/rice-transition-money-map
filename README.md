# Rice transition money map

An interactive dashboard on how Indian governments pay farmers to change the way they grow rice. It covers 122 central and state schemes, what published studies say about farmer income and methane, carbon credits, and the cost of a state payment for AWD (alternate wetting and drying).

**Main finding:** of the 122 schemes reviewed, none pays farmers a fixed cash amount for AWD.

**[Open the live dashboard](https://mayankmajoka2000-tech.github.io/rice-transition-money-map/)**, or download `index.html` and open it in a browser. Nothing needs installing.

Figures come from government tables or published studies, with a link beside each. What no source can prove, such as a target or a payment rate, is marked as your choice.

## What it does

| Tab | Use it to |
|---|---|
| Overview | Click a state on the map to open its full profile beside it, switch between nine map layers, see cash rates by practice, and how well each scheme is proven |
| Find schemes | Enter a state, land size and practice to get yearly cash, documents and where to apply |
| Compare states | Put three states side by side and see gaps across all 36 |
| Design a policy | Cost a state AWD payment, estimate the methane cut and download a policy brief |
| Plan a programme | Work out what an NGO or funder must pay on top of schemes and carbon |
| Evidence and income | Compare studies on income, methane and yield, and see how support measures up to a surveyed loss |
| All schemes | Search and download the full list |
| Verify | Record checks on the 42 schemes that still need one |

Verify saves shared entries only in the Claude artifact version. On the live link and in this file it shows the list, but nothing can be saved.

## Versions

Each one is a commit, so `git log` shows how the dashboard grew.

1. **Combined dashboard:** schemes, map, proof grades, carbon and income on one page
2. **Tools for organisations:** scheme finder, state comparison, programme planner
3. **Team checks:** the Verify tab
4. **Policy:** AWD payment designer, policy brief, government data on groundwater, irrigation, rice area and MSP, and the official carbon rule

5. **Evidence:** illustrative figures replaced by published studies and official values; season length corrected from 120 to 112 days
6. **State explorer:** zoomable map, side panel for each state, water and farmer layers, new look

`archive/schemes-only.html` is an early copy without the study's figures.

## Data

| File | Contents |
|---|---|
| `data/schemes.csv` | The 122 schemes with rates, eligibility, proof grade and source links |
| `data/state_context.csv` | Rice area, irrigation and groundwater for 36 states and UTs |
| `data/evidence.csv` | The 17 rules and studies used, what each found, and whether it was read in full |
| `data/updates.json` | Corrections made after the workbook, applied during the build |
| `data/base.json` | Everything the page reads, including state outlines |

Sources added on 22 December 2026:

- [Dynamic Ground Water Resources of India, 2025](https://cgwb.gov.in/GWRA/GWRA_2025.pdf), CGWB
- [Agricultural Statistics at a Glance 2024-25](https://nccd.gov.in/uploads/Agricultural_Statisitcs_at_a_Glance_2024_25_11da3cd37d.pdf), Agriculture Ministry, tables 2.4(b) and 4.4(c)
- [RBI Handbook rice figures on Dataful](https://dataful.in/datasets/21404/), for Haryana, Assam and Gujarat, 2025-26
- [BM AG04.002, carbon rule for rice](https://beeindia.gov.in/WriteReadData/RTF1984/RTF-PDF-6928edf26e7d04da_1783086710.pdf), BEE, 30 June 2026
- [Lok Sabha answer 312](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU312_bt0XD3.pdf), 21 July 2026
- [Paddy MSP 2026-27](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2260617&reg=3&lang=1), PIB
- [Punjab Budget 2026-27 analysis](https://prsindia.org/budgets/states/punjab-budget-analysis-2026-27), PRS

- [IPCC 2019 Refinement, rice defaults](https://www.ipcc-nggip.iges.or.jp/public/2019rf/pdf/4_Volume4/19R_V4_Ch05_Cropland.pdf), tables 5.11 and 5.11A. Read through search extracts, because the site blocks scripts
- [FBIL dollar rate](https://www.nseindia.in/report-detail/rbi-reference-rate-statistics), 21 December 2026: ₹92.3532

## Limits

- It is a snapshot from December 2026, not a live feed.
- 42 of the 122 schemes still have something to verify.
- Rice area was found for 13 states. For the rest, enter it by hand in the policy tab.
- Targets, payment, checking cost and power saving are choices. The ₹1,500 payment copies Punjab's direct seeding rate; the last two start at zero because no official figure was found.
- The US$6.34 credit price is a reported 2024 world average, taken from secondary market reports. India has no official rice credit price.
- Studies disagree on income. The planner starts from the one that gives a rupee loss for paddy, a survey of 600 farmers in two districts.
- Twelve of the 17 sources were read as abstracts only; `data/evidence.csv` says which.
- Methane uses default factors and assumes fields are flooded all season today. Real projects must measure.
- Whether a farmer can take two schemes together was not checked.
- State outlines are simplified, not for legal use, and their licence was not checked. Check it before reusing them.

## Rebuild

```bash
python3 src/build.py
```

This needs only Python 3. To load a new edition of the workbook, install `openpyxl` and run:

```bash
python3 src/build.py WORKBOOK.xlsx STATES.geojson
```

Check the figures after any change:

```bash
python3 tests/check.py
```

Mayank Majoka, IIFM Bhopal
