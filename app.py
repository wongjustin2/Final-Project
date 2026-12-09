import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Boston Airbnb Nightly Price", layout="wide")
st.title("Boston Airbnb Nightly Price")
st.markdown("This predicts the nightly price of an entire home in Dorchester from its minimum stay, "
            "reviews and availability for a Boston Airbnb host deciding what price to list.")

@st.cache_resource
def load():
    return joblib.load("model.pkl"), json.load(open("app_numbers.json"))

model, nums = load()

# Inputs: one control per feature you want the user to change
st.sidebar.header("Scenario")
minimum_nights = st.sidebar.slider("Minimum nights", 1, 400, 2)
number_of_reviews = st.sidebar.slider("Number of reviews", 0, 1027, 16)
reviews_per_month = st.sidebar.slider("Reviews per month", 0.0, 28.3, 1.23)
availability_365 = st.sidebar.slider("Days available in the next year", 0, 365, 243)
inputs = {"minimum_nights": minimum_nights, "number_of_reviews": number_of_reviews,
          "reviews_per_month": reviews_per_month, "availability_365": availability_365,
          "neighbourhood_Dorchester": 1}
X = pd.DataFrame([{c: inputs.get(c, 0) for c in nums["columns"]}])

pred = model.predict(X)[0]
lo, hi = np.exp(pred + nums["err_lo"]), np.exp(pred + nums["err_hi"])
c1, c2 = st.columns(2)
c1.metric("Prediction", f"{np.exp(pred):,.2f}")
c2.metric(f"{nums['level']:.0%} interval", f"{lo:,.2f} to {hi:,.2f}")
st.caption(f"The interval is the middle 90% of the errors the model made on held-out data; on other "
           f"held-out rows it covered {nums['measured_coverage']:.0%}. It shows typical error, not "
           "uncertainty in the model itself.")

# A chart that moves with the inputs: the prediction across minimum nights, with the band
grid = np.linspace(1, 400, 60)
grid_inputs = {"minimum_nights": grid, "number_of_reviews": number_of_reviews,
               "reviews_per_month": reviews_per_month, "availability_365": availability_365,
               "neighbourhood_Dorchester": 1}
Xg = pd.DataFrame({c: grid_inputs.get(c, 0) for c in nums["columns"]})
pg = model.predict(Xg)
fig, ax = plt.subplots(figsize=(7, 4))
ax.fill_between(grid, np.exp(pg + nums["err_lo"]), np.exp(pg + nums["err_hi"]), alpha=0.2)
ax.plot(grid, np.exp(pg))
ax.axvline(minimum_nights, ls="--", color="red")
ax.set_xlabel("Minimum nights")
ax.set_ylabel("Prediction")
st.pyplot(fig)
