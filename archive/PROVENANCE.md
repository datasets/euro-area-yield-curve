# Provenance

`ecb-yield-curve.csv.gz` (sha256 89ec0c7c38bf99ab37dca4cbbe7de8ccdddd4cb53091b655acd0b43129ae682d): one download from the European Central Bank's data API on 26 December 2026, User-Agent `DataHub (+https://datahub.io)`. The URL is in `scripts/build.py`. Dataset YC, series `B.U2.EUR.4F.G_N_A.SV_C_YM.SR_*` (AAA-rated governments) and `B.U2.EUR.4F.G_N_C.SV_C_YM.SR_*` (all governments), spot rates.

Method, from the ECB's technical notes (https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/shared/pdf/technical_notes.pdf): curves fitted with the Svensson model, continuously compounded; bonds with 3 months to 30 years left; bonds whose yield is an outlier removed; ratings from Fitch.

Terms (https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html): "All publicly available ESCB statistics may be reused free of charge on the condition that the source is quoted (e.g. “Source: ECB statistics.”) and that the statistics (including metadata) are not modified." They are free "irrespective of any subsequent commercial or non-commercial use".

Changes made: ten maturities chosen and laid out as columns. No figure altered or rounded.
