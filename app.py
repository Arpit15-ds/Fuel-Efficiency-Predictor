import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

st.set_page_config(page_title="Fuel Efficiency Predictor", page_icon="⛽", layout="centered")

st.title("⛽ Fuel Efficiency Predictor")
st.markdown("Predict MPG for a vehicle using its specifications. Based on the [UCI Auto MPG dataset](https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data).")

@st.cache_resource
def load_or_train_model():
    if os.path.exists("fuel_efficiency_model.pkl"):
        with open("fuel_efficiency_model.pkl", "rb") as f:
            return pickle.load(f)

    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data"
    cols = ['mpg','cylinders','displacement','horsepower','weight',
            'acceleration','model_year','origin','car_name']
    df = pd.read_csv(url, sep=r'\s+', names=cols, na_values='?')

    df['horsepower'] = pd.to_numeric(df['horsepower'], errors='coerce')
    df['horsepower'] = df['horsepower'].fillna(df['horsepower'].median())
    df = df.drop_duplicates().dropna()

    features = ['cylinders','displacement','horsepower','weight',
                'acceleration','model_year','origin']
    X, y = df[features], df['mpg']

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    with open("fuel_efficiency_model.pkl", "wb") as f:
        pickle.dump(model, f)

    return model

with st.spinner("Loading model..."):
    model = load_or_train_model()

st.subheader("Vehicle Specifications")

col1, col2 = st.columns(2)

with col1:
    cylinders = st.selectbox("Cylinders", options=[3, 4, 5, 6, 8], index=1)
    displacement = st.slider("Displacement (cu. in.)", min_value=68, max_value=455, value=200, step=1)
    horsepower = st.slider("Horsepower", min_value=46, max_value=230, value=100, step=1)
    weight = st.slider("Weight (lbs)", min_value=1613, max_value=5140, value=2800, step=10)

with col2:
    acceleration = st.slider("Acceleration (0–60 mph, sec)", min_value=8.0, max_value=24.8, value=15.0, step=0.1)
    model_year = st.slider("Model Year (70 = 1970, 82 = 1982)", min_value=70, max_value=82, value=76, step=1)
    origin = st.radio("Origin", options=["USA", "Europe", "Japan"], horizontal=True)

st.markdown("---")

# Example presets
st.markdown("**Try an example:**")
ex_col1, ex_col2, ex_col3 = st.columns(3)

examples = {
    "🇯🇵 Efficient Japanese": dict(cylinders=4, displacement=122, horsepower=86, weight=2395, acceleration=16.0, model_year=78, origin="Japan"),
    "🇺🇸 Big American V8": dict(cylinders=8, displacement=400, horsepower=175, weight=4464, acceleration=11.5, model_year=71, origin="USA"),
    "🇪🇺 Light European": dict(cylinders=4, displacement=97, horsepower=46, weight=1835, acceleration=20.5, model_year=74, origin="Europe"),
}

for col, (label, vals) in zip([ex_col1, ex_col2, ex_col3], examples.items()):
    if col.button(label, use_container_width=True):
        st.session_state.update(vals)
        st.rerun()

# Apply session state overrides if an example was clicked
for key in ["cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year", "origin"]:
    if key in st.session_state:
        locals()[key] = st.session_state[key]

if st.button("Predict Fuel Efficiency", type="primary", use_container_width=True):
    origin_map = {"USA": 1, "Europe": 2, "Japan": 3}
    features_input = np.array([[
        int(cylinders), displacement, horsepower,
        weight, acceleration, int(model_year), origin_map[origin]
    ]])
    prediction = model.predict(features_input)[0]

    if prediction >= 35:
        rating, color = "Excellent", "green"
        emoji = "🟢"
    elif prediction >= 25:
        rating, color = "Good", "orange"
        emoji = "🟡"
    elif prediction >= 18:
        rating, color = "Average", "orange"
        emoji = "🟠"
    else:
        rating, color = "Below Average", "red"
        emoji = "🔴"

    st.success(f"### {prediction:.1f} MPG  —  {emoji} {rating}")
    st.caption(f"Cylinders: {cylinders} | Displacement: {displacement} | HP: {horsepower} | Weight: {weight} lbs | Accel: {acceleration}s | Year: 19{model_year} | Origin: {origin}")
