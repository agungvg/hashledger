# HashLedger
Miner reward proofs for the Parano1d BEYONDQUANTUM hackathon (Mining & Infrastructure).
Each reward entry is hash-chained to the previous one; tampering with any amount breaks verification. Anyone can recompute the chain and totals.
Run: `python3 hashledger.py` · Test: `python3 -m pytest -q` · Demo: open `index.html`.
Status: prototype built Dec 2026, final build/submit Jan 1-14 2027. Live miner/Parano1d data feed is roadmap; demo data is labelled sample.
