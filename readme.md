# SSA Conjunction Analysis — Pixxel Firefly Constellation & ISRO Cartosat-3

## Overview
A 7-day Space Situational Awareness (SSA) conjunction analysis of four active Indian satellites 
in Sun-Synchronous Orbit (SSO), performed using live TLE data, NASA GMAT, and Python.

## Satellites Analysed
| Satellite | NORAD ID | Operator | Altitude |
|-----------|----------|----------|----------|
| Firefly-1 | 62701 | Pixxel (India) | ~590 km |
| Firefly-2 | 62704 | Pixxel (India) | ~590 km |
| Firefly-3 | 62710 | Pixxel (India) | ~590 km |
| Cartosat-3 | 44804 | ISRO (India) | ~508 km |

## Tools Used
- NASA GMAT R2025a — orbit propagation
- Space-Track.org — live TLE data
- Python 3.13 — distance analysis and plotting
- Libraries: numpy, pandas, matplotlib, reportlab

## Key Findings
- No conjunction risk between Firefly constellation and Cartosat-3 (minimum separation ~106km)
- Firefly-2 vs Firefly-3 minimum separation: **3.65km** — consistent with formation flying
- 780 events below 10km recorded for Firefly-2/Firefly-3 pair over 7 days

## Files
- `conjunction_analysis.script` — GMAT mission script
- `conjunction_analysis.py` — distance calculation and plotting
- `generate_report.py` — PDF report generator
- `F1_vs_C3.txt` to `F2_vs_F3.txt` — GMAT output data
- `SSA_Conjunction_Analysis_Report.pdf` — full analysis report

## How to Reproduce
1. Download TLE data for NORAD IDs 62701, 62704, 62710, 44804 from Space-Track.org
2. Run `conjunction_analysis.script` in NASA GMAT R2025a
3. Run `conjunction_analysis.py` to generate plots
4. Run `generate_report.py` to generate PDF report

## Author
Clement Davis | [LinkedIn](https://www.linkedin.com/in/clement-davis-8690a12a2) | [GitHub](https://github.com/C-57)