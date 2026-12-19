# Predicting Boston Airbnb Nightly Prices

How well can we predict a Boston Airbnb listing's nightly price from its neighborhood, room type, minimum stay, reviews and availability, and is that good enough for a host to act on?

This is a prediction project, not a causal one. The model estimates what similar listings charge, and it cannot say that changing something about a listing (like its room type) would cause its price to change.

**Live dashboard:** https://final-project-mh2fvofmkwkfusxrxpgnux.streamlit.app/

## Video

[Watch the 3-minute brief](https://youtu.be/mh7VqLkk_nQ)

## Q&A

Questions and answers are in the [Issues tab](https://github.com/wongjustin2/Final-Project/issues).

## Headline result

A random forest beats a linear regression baseline on 690 held-out test listings.

| Model | 5-fold CV RMSE (training rows) | Test RMSE | 95% interval for test RMSE |
|---|---|---|---|
| Linear regression (baseline) | 0.5289 | 0.5248 | 0.4875 to 0.5602 |
| Random forest | 0.4501 | **0.4350** | 0.4039 to 0.4654 |

RMSE is measured on log price, so a typical miss of 0.4350 means a prediction is roughly a third too low to half too high. Each 95% interval comes from 2,000 bootstrap resamples of the test set. The two intervals do not overlap, so the random forest's lead is not just noise in the test set.

For each prediction, the dashboard shows a 90% range built from the middle 90% of the random forest's errors on one half of the test listings (-0.685 to +0.775 in log price, roughly half to 2.2 times the prediction). On the other 345 test listings, this range contained the real price 90.7% of the time.

## Recommendation

For a Boston host deciding what nightly price to list, treat the prediction as a starting point. If your price is inside your listing's 90% range, keep it. If it is outside, move it inside, because only about 1 in 10 held-out test listings fell outside their range. The exception is a place much bigger than most, because the data has no bedroom or guest counts.

**When this would fail:** prices can shift after the September 2026 snapshot, for example in a new season or after a new short-term rental rule. To catch that, check each new snapshot for how often new listings land inside their 90% range, and retrain on newer listings if that share drops well below 90%.

## Data

- **Source:** [Inside Airbnb](https://insideairbnb.com/get-the-data/), Boston, the summary `listings.csv` from the 19 September 2026 scrape. Licensed CC BY 4.0, with credit to Inside Airbnb.
- **File in this repo:** `data/listings.csv`. It is saved here because Inside Airbnb only keeps about the last 12 months available to download, so this exact file is needed to rebuild the numbers later.
- **Rows:** 4,368 listings. 20.2% have no price, and dropping rows missing a price or minimum nights leaves 3,450. Reviews per month is
