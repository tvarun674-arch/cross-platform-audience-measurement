# Cross-platform audience measurement

A research prototype for deduplicating synthetic TV and digital audiences using statistical distance and one-to-one record linkage.

## Run
Python 3.11 recommended.
```bash
pip install -r requirements.txt
streamlit run app.py
pytest -q
```
Click Run analysis to calculate metrics, inspect matched records and export CSV.

## Methodology
Generate 500 synthetic TV audience feature vectors with eight dimensions. Sample 70% of these identities for digital records and perturb their features with Gaussian noise. Calculate Euclidean and cosine distances, use the Hungarian algorithm to minimize total Euclidean matching cost, and accept matches below 1.2. Ground truth IDs are used only for evaluation.

Precision is correct accepted matches divided by accepted matches; recall is correct accepted matches divided by true overlapping identities. F1 is their harmonic mean. Estimated reach is TV count plus digital count minus accepted matches.

## Architecture
Synthetic data → feature distance matrix → assignment → threshold → metrics and dashboard.

## Limitations
All digital identities overlap the TV population in this simplified experiment. No real audience data, calibrated match probabilities, survey weights, Spark or cloud deployment are included. Results cannot be generalized to actual media panels. Dense distance matrices have quadratic memory requirements. Threshold selection should be validated on independent real-world data before deployment.

## Reproducibility
Default seed 42. Tests check deterministic output, matching uniqueness and reach arithmetic. Dependency ranges are supplied; exact environment locking is future work.
