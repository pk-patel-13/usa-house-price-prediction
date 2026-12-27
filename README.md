# House Price Prediction

Predicts the asking price of homes in 19 US ZIP codes from size, location and features, using listings from November 2026.

> **Status: in progress.** The data cleaning and charts are here. The model notebook (`model.ipynb`), the trained model and the listing data are not uploaded yet, so the results below cannot be reproduced from this repo, and the app will not start without those files.

## Results (646 unseen homes)
- Typical (median) error: 13.0%
- Within 20% of actual price: 67.3% of homes
- Log RMSE: 0.237 (predicting the average scored 1.115 in cross-validation)

## Data
3,462 listings, of which 3,230 remain after cleaning. Land, listings without a price, and homes with no size or under 100 sqft are removed. Condos and co-ops are the largest group.

## Steps
Cleaning, visual analysis, train/test split, encoding,
4 models compared, gradient boosting tuned, one final test.

## What the model relies on
Size most, then location, then rooms.

## Limitations
- Covers 19 ZIP codes, not the whole US.
- Predicts asking prices, not sale prices.
- Random split: similar homes can be in both train and test.
- Weaker at the cheapest and most expensive homes.

## Files
| File | Contents |
|---|---|
| `initial_analysis.ipynb` | Data cleaning |
| `visual_look.ipynb` | Charts |
| `model.ipynb` | Model training (not uploaded yet) |
| `app.py` | Streamlit app; needs `house_price_model.joblib` and `data/processed/homes_clean.csv` |

## Run it
With the data and model files in place:

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```
