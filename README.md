# Intelligent Energy Demand Forecasting and Decision Support System

## About the Project

This project focuses on forecasting electricity demand using machine learning and historical hourly consumption data.

The idea was to build a system that not only predicts future energy demand but also helps users understand consumption patterns, identify peak-demand periods and interpret the generated forecasts.

The application uses a Random Forest Regression model and provides an interactive dashboard built with Streamlit.

## Features

- **Energy Demand Overview:** Displays key statistics such as average, maximum and minimum electricity demand.
- **Historical Analysis:** Allows users to explore hourly, monthly and long-term consumption patterns.
- **Energy Demand Forecasting:** Predicts electricity demand for the next 24 hours using the latest 168 hours of historical data.
- **Peak Demand Analysis:** Identifies peak-demand hours and periods with relatively high consumption.
- **Decision-Support Insights:** Provides observations about forecast trends, demand variations and potential high-demand periods.
- **Model Insights:** Displays feature importance and explains the features used by the forecasting model.
- **Custom Dataset Upload:** Allows users to upload their own hourly demand data and generate forecasts using the trained model.

## Machine Learning Approach

The project uses **Random Forest Regression** to predict future electricity demand.

The model is trained using historical demand values along with time-based and consumption-based features.

The features include:

- Hour, day, day of the week, month and year.
- Previous demand values (1-hour, 24-hour and 168-hour lags).
- Rolling averages over 24-hour and 168-hour windows.

For forecasting, the application uses the latest 168 hours of demand history to generate predictions for the next 24 hours. Each prediction is used as an input when generating the subsequent prediction.

## Dataset

The model uses the PJM East hourly energy consumption dataset, obtained from Kaggle.

- Dataset: PJM Hourly Energy Consumption
- Target variable: `PJME_MW`
- Data frequency: Hourly
- Time period: 2002–2018

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Plotly
- Streamlit
- Joblib

## Project Structure

```text
Energy-Demand-Forecasting/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
└── models/
    ├── PJME_hourly.csv
    └── energy_demand_history.csv
```

The trained model file (`energy_demand_model_small.pkl`) is hosted separately because it exceeds GitHub's standard 100 MB file limit. It needs to be placed inside the `models` folder before running the application.

## Running the Project Locally

1. Clone the repository:

```bash
git clone https://github.com/AswathydinNair/Energy-Demand-Forecasting.git
```

2. Open the project directory:

```bash
cd Energy-Demand-Forecasting
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Install the required packages:

```bash
pip install -r requirements.txt
```

5. Download the trained model and place it in the `models` folder.

6. Run the application:

```bash
streamlit run app.py
```

## Note on Custom Datasets

The forecasting model was trained using PJM East electricity demand data. Although the application supports custom dataset uploads, the model has not been independently trained or validated for every region or dataset. Predictions on data with different characteristics may therefore be less reliable.

## Author

AswathydinNair