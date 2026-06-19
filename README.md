# Fuel Efficiency Predictor

A machine learning web app that predicts a vehicle's fuel efficiency (MPG) based on its specifications. Built with Streamlit and scikit-learn, trained on the [UCI Auto MPG dataset](https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/).

---

## Live Demo

Deploy your own in minutes using the guide below, or run it locally.

---

## Features

- Predicts miles per gallon (MPG) using a Random Forest model
- Rates efficiency as Excellent / Good / Average / Below Average
- One-click example presets (Japanese economy car, American V8, European compact)
- Model trains automatically on first run — no manual setup needed

---

## Project Structure

```
├── app.py                  # Streamlit app
├── requirements.txt        # Python dependencies
├── fuel_efficiency_model.pkl  # Auto-generated on first run
└── README.md
```

---

## Local Setup

**Prerequisites:** Python 3.8+

```bash
# 1. Clone the repo
git clone https://github.com/your-username/fuel-efficiency-predictor.git
cd fuel-efficiency-predictor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`. The model trains automatically on the first launch (~5 seconds).

---

## Deploy to Streamlit Cloud

1. Push this repo to GitHub (must be public, or connected to Streamlit Cloud)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in
3. Click **New app**
4. Select your repository, branch, and set `app.py` as the main file
5. Click **Deploy** — done

No environment variables or secrets required.

---

## Model Details

| Property | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Trees | 100 |
| Training R² | ~0.98 |
| Dataset | UCI Auto MPG (398 records) |
| Features | Cylinders, Displacement, Horsepower, Weight, Acceleration, Model Year, Origin |

The model is trained on data from model years 1970–1982. Predictions outside this range may be less accurate.

---

## Input Features

| Feature | Range | Description |
|---|---|---|
| Cylinders | 3, 4, 5, 6, 8 | Number of engine cylinders |
| Displacement | 68 – 455 cu. in. | Engine displacement |
| Horsepower | 46 – 230 | Engine horsepower |
| Weight | 1613 – 5140 lbs | Vehicle curb weight |
| Acceleration | 8.0 – 24.8 sec | 0–60 mph time |
| Model Year | 70 – 82 | Last two digits of the year (70 = 1970) |
| Origin | USA / Europe / Japan | Manufacturing region |

---

## Requirements

```
streamlit
scikit-learn
pandas
numpy
```

---

## License

MIT — free to use, modify, and distribute.
