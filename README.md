# House Price Prediction

Predicts the asking price of US homes from size, location and features.

## Results (646 unseen homes)
- Typical (median) error: 13.0%
- Within 20% of actual price: 67.3% of homes
- Log RMSE: 0.237 (predicting the average scored 1.115 in cross-validation)

## Steps
Cleaning, visual analysis, train/test split, encoding,
4 models compared, gradient boosting tuned, one final test.

## What the model relies on
Size most, then location, then rooms.

## Limitations
- Predicts asking prices, not sale prices.
- Random split: similar homes can be in both train and test.
- Weaker at the cheapest and most expensive homes.

## Run it
pip install -r requirements.txt, then run model.ipynb.