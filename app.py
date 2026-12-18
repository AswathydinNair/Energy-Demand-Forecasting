import numpy as np
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import urllib.request


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Energy Demand Forecasting",
    layout="wide"
)


# --------------------------------------------------
# PREMIUM GLASS UI STYLING
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Sora:wght@500;600;700&family=JetBrains+Mono:wght@500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle 460px at 0% 0%, rgba(220, 210, 236, 0.30) 0%, transparent 100%),
        radial-gradient(circle 400px at 100% 0%, rgba(229, 228, 226, 0.15) 0%, transparent 100%),
        radial-gradient(circle 480px at 100% 100%, rgba(191, 174, 219, 0.24) 0%, transparent 100%),
        radial-gradient(circle 420px at 0% 100%, rgba(112, 87, 73, 0.55) 0%, transparent 100%),
        linear-gradient(135deg, #3B2B22, #2D211C 55%, #261B17);
    background-attachment: fixed;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Sora', sans-serif !important;
    color: #F5F0EA !important;
    font-weight: 600 !important;
    letter-spacing: -0.4px;
}

h1 { font-size: 2.2rem !important; }
h2 { font-size: 1.65rem !important; }
h3 { font-size: 1.2rem !important; }

section[data-testid="stSidebar"] {
    background: linear-gradient(
        155deg,
        rgba(45, 33, 28, 0.98),
        rgba(73, 53, 43, 0.92)
    );
    border-right: 1px solid rgba(229, 228, 226, 0.22);
    box-shadow: 8px 0 35px rgba(0, 0, 0, 0.20);
}

section[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(229, 228, 226, 0.055);
    border: 1px solid rgba(229, 228, 226, 0.12);
    border-radius: 12px;
    padding: 10px 13px;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(220, 210, 236, 0.15);
    border-color: rgba(220, 210, 236, 0.55);
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(
        110deg,
        rgba(220, 210, 236, 0.25),
        rgba(229, 228, 226, 0.09)
    );
    border: 1px solid rgba(220, 210, 236, 0.65);
    box-shadow: 0 0 18px rgba(220, 210, 236, 0.12);
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(229, 228, 226, 0.12),
        rgba(220, 210, 236, 0.03)
    );
    border: 1px solid rgba(220, 210, 236, 0.30);
    border-radius: 16px;
    padding: 18px;
    box-shadow:
        0 0 22px rgba(220, 210, 236, 0.12),
        0 8px 25px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.28);
    backdrop-filter: blur(14px);
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    animation: cardFadeIn 0.6s ease both;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: rgba(220, 210, 236, 0.65);
    box-shadow:
        0 0 34px rgba(220, 210, 236, 0.30),
        0 12px 30px rgba(0, 0, 0, 0.30),
        inset 0 1px 0 rgba(255, 255, 255, 0.35);
}

@keyframes cardFadeIn {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

[data-testid="stMetricLabel"] {
    color: #DCD2EC !important;
    font-size: 0.78rem !important;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    opacity: 0.85;
}

[data-testid="stMetricValue"] {
    font-family: 'JetBrains Mono', monospace !important;
    color: #F5F0EA !important;
    font-weight: 700;
    font-size: 1.6rem !important;
    letter-spacing: -0.5px;
}

.stButton > button, .stDownloadButton > button {
    background: linear-gradient(135deg, #DCD2EC, #E5E4E2);
    color: #2D211C !important;
    border: 1px solid rgba(255, 255, 255, 0.45);
    border-radius: 12px;
    padding: 0.62rem 1.15rem;
    font-weight: 700;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.18);
    transition: all 0.2s ease;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(220, 210, 236, 0.22);
}


[data-testid="stDataFrame"] {
    border: 1px solid rgba(229, 228, 226, 0.2);
    border-radius: 14px;
    overflow: hidden;
}

hr {
    border-color: rgba(229, 228, 226, 0.2);
}

/* Premium Lavender Glass Alerts */
div[data-testid="stAlert"] {
    background: linear-gradient(
        135deg,
        rgba(220, 210, 236, 0.18),
        rgba(220, 210, 236, 0.045)
    ) !important;

    border: 1px solid rgba(220, 210, 236, 0.42) !important;
    border-radius: 15px !important;

    box-shadow:
        0 6px 22px rgba(0, 0, 0, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);

    backdrop-filter: blur(16px);
}

/* Lavender alert text and icons */
[data-testid="stAlert"] p,
[data-testid="stAlert"] svg {
    color: #DCD2EC !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------
BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "models" / "energy_demand_model_small.pkl"
DATA_PATH = BASE_DIR / "models" / "PJME_hourly.csv"
HISTORY_PATH = BASE_DIR / "models" / "energy_demand_history.csv"


# --------------------------------------------------
# CACHED DATA LOADERS
# These functions prevent the large CSV/model from
# being loaded again on every Streamlit interaction.
# --------------------------------------------------
@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        st.info("Downloading trained model...")
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

        model_url = (
            "https://huggingface.co/AswathydinNair/"
            "energy-demand-forecasting-model/resolve/main/"
            "energy_demand_model_small.pkl"
        )

        urllib.request.urlretrieve(model_url, MODEL_PATH)

    return joblib.load(MODEL_PATH)


@st.cache_data(show_spinner="Loading historical energy data...")
def load_analysis_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["Datetime"])
    df = df.dropna(subset=["Datetime", "PJME_MW"])
    df = df.sort_values("Datetime").reset_index(drop=True)

    daily = (
        df.set_index("Datetime")["PJME_MW"]
        .resample("D")
        .mean()
        .dropna()
        .reset_index()
    )

    hourly = df.groupby(df["Datetime"].dt.hour)["PJME_MW"].mean()
    monthly = df.groupby(df["Datetime"].dt.month)["PJME_MW"].mean()

    return df, daily, hourly, monthly


@st.cache_data
def load_forecast_history():
    return pd.read_csv(HISTORY_PATH)


# --------------------------------------------------
# REUSABLE PLOTLY LAYOUT
# --------------------------------------------------
def style_plotly_chart(fig, height=400):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E5E4E2", family="DM Sans"),
        title=dict(font=dict(size=18, family="Sora")),
        margin=dict(l=20, r=20, t=60, b=25),
        hoverlabel=dict(
            bgcolor="#2D211C",
            bordercolor="#DCD2EC",
            font=dict(color="#E5E4E2", family="JetBrains Mono")
        ),
        xaxis=dict(
            showgrid=False,
            color="#E5E4E2",
            zeroline=False
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(229,228,226,0.12)",
            color="#E5E4E2",
            zeroline=False
        )
    )
    return fig

def gradient_colors(start_hex, end_hex, n):
    """Create a smooth colour progression between two hex colours."""
    start = tuple(
        int(start_hex[i:i+2], 16) for i in (1, 3, 5)
    )
    end = tuple(
        int(end_hex[i:i+2], 16) for i in (1, 3, 5)
    )

    if n <= 1:
        return [start_hex]

    colors = []

    for i in range(n):
        ratio = i / (n - 1)

        rgb = tuple(
            round(start[j] + (end[j] - start[j]) * ratio)
            for j in range(3)
        )

        colors.append(
            f"rgb({rgb[0]}, {rgb[1]}, {rgb[2]})"
        )

    return colors

def gradient_bars(x, y, hover, title, bottom="#8F7AB8", top="#EFE8FA",
                  slices=40, horizontal=False):
    """Bar chart where every bar fades from `bottom` colour to `top` colour.
    Set horizontal=True for sideways bars (x = category names, y = values)."""
    y = np.array(y, dtype=float)
    colors = gradient_colors(bottom, top, slices)
    step = y.max() / slices

    fig = go.Figure()
    for i in range(slices):
        # the part of each bar that falls inside slice i
        part = np.clip(y - i * step, 0, step)

        if horizontal:
            fig.add_trace(go.Bar(
                x=part,
                y=x,
                orientation="h",
                marker=dict(color=colors[i], line=dict(width=0)),
                customdata=y,
                hovertemplate=hover,
                showlegend=False
            ))
        else:
            fig.add_trace(go.Bar(
                x=x,
                y=part,
                marker=dict(color=colors[i], line=dict(width=0)),
                customdata=y,
                hovertemplate=hover,
                showlegend=False
            ))

    fig.update_layout(barmode="stack", bargap=0.18, title=title)
    return fig

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------
st.title("Intelligent Energy Demand Forecasting")
st.write(
    "An ML-powered dashboard for analysing historical "
    "electricity demand and forecasting future demand."
)
st.divider()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------
st.sidebar.title("Energy Intelligence")
st.sidebar.caption("Demand Forecasting System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Energy Overview",
        "Historical Analysis",
        "Energy Demand Forecast",
        "Data Management",
        "Model Insights"
    ]
)


# --------------------------------------------------
# PAGE 1: ENERGY OVERVIEW
# --------------------------------------------------
if page == "Energy Overview":
    try:
        history_df, daily_trend, hourly_demand, monthly_demand = load_analysis_data()

        st.header("Energy Overview")
        st.subheader("Energy Demand Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Records", f"{len(history_df):,}")
        col2.metric("Average Demand", f"{history_df['PJME_MW'].mean():,.2f} MW")
        col3.metric("Maximum Demand", f"{history_df['PJME_MW'].max():,.2f} MW")
        col4.metric("Minimum Demand", f"{history_df['PJME_MW'].min():,.2f} MW")

        st.subheader("Historical Electricity Demand")

        overview_fig = px.area(
            daily_trend,
            x="Datetime",
            y="PJME_MW",
            title="Daily Average Electricity Demand"
        )
        
        overview_fig.update_traces(
        line=dict(
        color="#DCD2EC",
        width=2.5,
        shape="spline"
    ),
    fill="tozeroy",
    fillgradient=dict(
    type="vertical",
    colorscale=[
        [0, "rgba(112,87,73,0.10)"],
        [0.5, "rgba(191,174,219,0.35)"],
        [1, "rgba(235,225,255,0.75)"]
    ]
),

    hovertemplate=(
        "<b>%{x|%d %b %Y}</b><br>"
        "Demand: %{y:,.0f} MW<extra></extra>"
    )
)

        overview_fig = style_plotly_chart(overview_fig, 430)
        overview_fig.update_layout(hovermode="x unified")
        st.plotly_chart(
            overview_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.caption(
            "Dataset: PJM East hourly electricity demand, "
            "covering 2002–2018."
        )

    except Exception as e:
        st.error(f"Unable to load overview data: {e}")


# --------------------------------------------------
# PAGE 2: HISTORICAL ANALYSIS
# --------------------------------------------------
elif page == "Historical Analysis":
    try:
        history_df, daily_trend, hourly_demand, monthly_demand = load_analysis_data()

        st.header("Historical Analysis")
        st.write(
            "Explore daily, hourly and monthly electricity "
            "demand patterns across the historical dataset."
        )

        # Hourly demand pattern
        st.subheader("Average Hourly Demand")

        hourly_df = hourly_demand.rename_axis("Hour").reset_index(
            name="Average_Demand"
        )
        hourly_fig = gradient_bars(
            hourly_df["Hour"],
            hourly_df["Average_Demand"],
            hover="Hour: %{x}:00<br>Average: %{customdata:,.0f} MW<extra></extra>",
            title="Average Demand by Hour of Day"
        )
        
        hourly_fig = style_plotly_chart(hourly_fig, 340)
        hourly_fig.update_layout(
            xaxis=dict(
                title="Hour of Day",
                tickmode="linear",
                dtick=2,
                showgrid=False,
                color="#E5E4E2"
            ),
            yaxis_title="Average Demand (MW)"
        )
        st.plotly_chart(
            hourly_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        # Monthly demand pattern
        st.subheader("Average Monthly Demand")

        month_names = {
            1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
            5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
            9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
        }
        monthly_df = monthly_demand.rename_axis("Month").reset_index(
            name="Average_Demand"
        )
        monthly_df["Month_Name"] = monthly_df["Month"].map(month_names)

        monthly_fig = gradient_bars(
            monthly_df["Month_Name"],
            monthly_df["Average_Demand"],
            hover="%{x}<br>Average: %{customdata:,.0f} MW<extra></extra>",
            title="Average Demand by Month"
        )

        monthly_fig = style_plotly_chart(monthly_fig, 340)
        monthly_fig.update_layout(
            xaxis_title="Month",
            yaxis_title="Average Demand (MW)"
        )
        st.plotly_chart(
            monthly_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        # Peak and lowest demand hours
        peak_hour = hourly_demand.idxmax()
        lowest_hour = hourly_demand.idxmin()

        col1, col2 = st.columns(2)
        col1.metric("Peak Demand Hour", f"{peak_hour:02d}:00")
        col2.metric("Lowest Demand Hour", f"{lowest_hour:02d}:00")

        # Optimised historical trend: chart uses daily averages,
        # not all 145K hourly observations.
        st.subheader("Historical Electricity Demand")

        trend_fig = px.area(
            daily_trend,
            x="Datetime",
            y="PJME_MW",
            title="Historical Energy Demand Trend"
        )
        
        trend_fig.update_traces(
        line=dict(
        color="#DCD2EC",
        width=2.5,
        shape="spline"
    ),
    fill="tozeroy",
    fillgradient=dict(
        type="vertical",
        colorscale=[
            [0, "rgba(220,210,236,0.02)"],
            [0.5, "rgba(220,210,236,0.16)"],
            [1, "rgba(220,210,236,0.42)"]
        ]
    ),
    hovertemplate=(
        "<b>%{x|%d %b %Y}</b><br>"
        "Demand: %{y:,.0f} MW<extra></extra>"
    )
)

        trend_fig = style_plotly_chart(trend_fig, 430)
        trend_fig.update_layout(hovermode="x unified")
        st.plotly_chart(
            trend_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    except Exception as e:
        st.error(f"Unable to load historical analysis: {e}")


# --------------------------------------------------
# PAGE 3: ENERGY DEMAND FORECAST
# --------------------------------------------------

elif page == "Energy Demand Forecast":
    try:
        st.header("Energy Demand Forecast")
        st.write("Forecast electricity demand for the next 24 hours.")

        model = load_model()
        forecast_history = load_forecast_history()

        forecast_history["Datetime"] = pd.to_datetime(
            forecast_history["Datetime"],
            errors="coerce"
        )
        forecast_history["PJME_MW"] = pd.to_numeric(
            forecast_history["PJME_MW"],
            errors="coerce"
        )
        forecast_history = (
            forecast_history.dropna(subset=["Datetime", "PJME_MW"])
            .sort_values("Datetime")
            .reset_index(drop=True)
        )

        if len(forecast_history) < 168:
            st.error("At least 168 hours of historical data are required.")

        elif st.button("Generate 24-Hour Forecast"):

            with st.spinner("Generating predictions..."):

                values = forecast_history["PJME_MW"].tolist()
                last_datetime = forecast_history["Datetime"].iloc[-1]
                predictions = []

                for _ in range(24):
                    next_datetime = last_datetime + pd.Timedelta(hours=1)

                    features = pd.DataFrame([{
                        "Hour": next_datetime.hour,
                        "Day": next_datetime.day,
                        "DayOfWeek": next_datetime.dayofweek,
                        "Month": next_datetime.month,
                        "Year": next_datetime.year,
                        "Lag_1": values[-1],
                        "Lag_24": values[-24],
                        "Lag_168": values[-168],
                        "Rolling_24": np.mean(values[-24:]),
                        "Rolling_168": np.mean(values[-168:])
                    }])

                    predicted_demand = model.predict(features)[0]

                    predictions.append({
                        "Datetime": next_datetime,
                        "Predicted_Demand_MW": predicted_demand
                    })

                    values.append(predicted_demand)
                    last_datetime = next_datetime

                forecast_df = pd.DataFrame(predictions)

            st.success("24-hour forecast generated successfully!")

            # ---------------------------------
            # PEAK DEMAND DETECTION
            # ---------------------------------

            demand_column = "Predicted_Demand_MW"

            peak_index = forecast_df[demand_column].idxmax()
            lowest_index = forecast_df[demand_column].idxmin()

            peak_demand = forecast_df.loc[peak_index, demand_column]
            lowest_demand = forecast_df.loc[lowest_index, demand_column]

            peak_datetime = forecast_df.loc[peak_index, "Datetime"]
            lowest_datetime = forecast_df.loc[lowest_index, "Datetime"]

            average_demand = forecast_df[demand_column].mean()

            # Identify the upper 25% of predicted demand
            high_demand_threshold = forecast_df[demand_column].quantile(0.75)

            high_demand_df = forecast_df[
                forecast_df[demand_column] >= high_demand_threshold
            ].copy()

            st.subheader("Forecast Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Average Predicted Demand",
                f"{average_demand:,.2f} MW"
            )

            col2.metric(
                "Peak Predicted Demand",
                f"{peak_demand:,.2f} MW"
            )

            col3.metric(
                "Peak Demand Time",
                peak_datetime.strftime("%d %b, %H:%M")
            )

            col4.metric(
                "Lowest Predicted Demand",
                f"{lowest_demand:,.2f} MW"
            )

            # High-demand period analysis
            st.subheader("Peak Demand Analysis")

            st.write(
                f"The highest predicted demand is "
                f"**{peak_demand:,.2f} MW**, expected on "
                f"**{peak_datetime.strftime('%d %b %Y at %H:%M')}**."
            )

            st.caption(
                f"High-demand periods are identified using the "
                f"75th percentile of this forecast "
                f"({high_demand_threshold:,.2f} MW). "
                f"This is a relative threshold, not a grid-capacity limit."
            )

            st.write(
                f"**High-demand hours identified:** "
                f"{len(high_demand_df)} out of 24 hours."
            )

            st.dataframe(
                high_demand_df.rename(columns={
                    "Datetime": "Date & Time",
                    "Predicted_Demand_MW": "Predicted Demand (MW)"
                }).style.format({
                    "Predicted Demand (MW)": "{:,.2f}"
                }),
                use_container_width=True,
                hide_index=True
            )

            # ---------------------------------
            # ACTUAL VS PREDICTED GRAPH
            # ---------------------------------

            st.subheader("Actual vs Predicted Demand")

            actual_history = forecast_history.tail(24).copy()

            forecast_line = pd.concat([
                pd.DataFrame({
                    "Datetime": [forecast_history["Datetime"].iloc[-1]],
                    "Predicted_Demand_MW": [
                        forecast_history["PJME_MW"].iloc[-1]
                    ]
                }),
                forecast_df
            ], ignore_index=True)

            forecast_fig = go.Figure()

            # Historical actual demand
            forecast_fig.add_trace(go.Scatter(
                x=actual_history["Datetime"],
                y=actual_history["PJME_MW"],
                name="Actual Demand",
                mode="lines",
                line=dict(
                    color="#E5E4E2",
                    width=2.5
                ),
                hovertemplate=(
                    "<b>%{x|%d %b, %H:%M}</b><br>"
                    "Actual: %{y:,.0f} MW<extra></extra>"
                )
            ))

            # Future predicted demand
            forecast_fig.add_trace(go.Scatter(
                x=forecast_line["Datetime"],
                y=forecast_line["Predicted_Demand_MW"],
                name="Predicted Demand",
                mode="lines+markers",
                line=dict(
                    color="#DCD2EC",
                    width=3,
                    shape="spline"
                ),
                marker=dict(
                    size=6,
                    color="#E5E4E2",
                    line=dict(
                        color="#DCD2EC",
                        width=1.5
                    )
                ),
                fill="tozeroy",
                fillgradient=dict(
                    type="vertical",
                    colorscale=[
                        [0, "rgba(220,210,236,0.015)"],
                        [0.5, "rgba(220,210,236,0.13)"],
                        [1, "rgba(220,210,236,0.36)"]
                    ]
                ),
                hovertemplate=(
                    "<b>%{x|%d %b, %H:%M}</b><br>"
                    "Predicted: %{y:,.0f} MW<extra></extra>"
                )
            ))

            # Highlight the highest predicted demand
            forecast_fig.add_trace(go.Scatter(
                x=[peak_datetime],
                y=[peak_demand],
                name="Peak Demand",
                mode="markers",
                marker=dict(
                    size=13,
                    color="#BFAEDB",
                    symbol="diamond",
                    line=dict(
                        color="#E5E4E2",
                        width=2
                    )
                ),
                hovertemplate=(
                    "<b>Peak Demand</b><br>"
                    "%{x|%d %b, %H:%M}<br>"
                    "%{y:,.2f} MW<extra></extra>"
                )
            ))

            # Mark where forecasting begins
            forecast_fig.add_vline(
                x=forecast_history["Datetime"].iloc[-1],
                line_width=1.5,
                line_dash="dash",
                line_color="#DCD2EC",
                annotation_text="Forecast Begins",
                annotation_position="top"
            )

            forecast_fig.update_layout(
                title="Historical Demand & 24-Hour Forecast",
                hovermode="x unified",
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1
                ),
                yaxis_title="Electricity Demand (MW)",
                xaxis_title="Date & Time"
            )

            forecast_fig = style_plotly_chart(forecast_fig, 450)

            st.plotly_chart(
                forecast_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

            # ---------------------------------
            # FORECAST DETAILS AND DOWNLOAD
            # ---------------------------------

            st.subheader("Forecast Details")

            st.dataframe(
                forecast_df,
                use_container_width=True
            )

            csv_data = forecast_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Forecast CSV",
                data=csv_data,
                file_name="energy_demand_forecast.csv",
                mime="text/csv"
            )

            # ==========================================
            # DECISION-SUPPORT INSIGHTS
            # ==========================================

            st.subheader("Decision-Support Insights")

            # 1. Compare the beginning and ending demand
            first_period_avg = forecast_df["Predicted_Demand_MW"].head(6).mean()
            last_period_avg = forecast_df["Predicted_Demand_MW"].tail(6).mean()

            if first_period_avg != 0:
                demand_change = (
                    (last_period_avg - first_period_avg)
                    / first_period_avg
                ) * 100
            else:
                demand_change = 0

            # 2. Determine the overall demand trend
            if demand_change > 2:
                trend = "Increasing"
                trend_message = (
                    "Forecast demand is increasing towards the end "
                    "of the prediction period."
                )
                suggestion = (
                    "Pay closer attention to the later forecast hours "
                    "as demand is expected to rise."
                )

            elif demand_change < -2:
                trend = "Decreasing"
                trend_message = (
                    "Forecast demand is decreasing towards the end "
                    "of the prediction period."
                )
                suggestion = (
                    "Monitor the forecast as demand is expected to "
                    "ease during the later hours."
                )

            else:
                trend = "Relatively Stable"
                trend_message = (
                    "Forecast demand remains relatively stable "
                    "between the beginning and end of the period."
                )
                suggestion = (
                    "Continue routine monitoring while paying attention "
                    "to individual high-demand hours."
                )

            # 3. Calculate demand variation
            demand_range = (
                forecast_df["Predicted_Demand_MW"].max()
                - forecast_df["Predicted_Demand_MW"].min()
            )

            average_forecast = forecast_df["Predicted_Demand_MW"].mean()

            variation_percentage = (
                (demand_range / average_forecast) * 100
                if average_forecast != 0 else 0
            )

            # 4. Display decision-support metrics
            st.markdown("#### Demand Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric("Demand Trend", trend)
            col2.metric("Demand Change", f"{demand_change:+.2f}%")
            col3.metric("Demand Variation", f"{variation_percentage:.2f}%")

            # 5. Display forecast interpretation
            st.markdown("#### Forecast Interpretation")

            st.info(trend_message)

            st.write(
                f"**Peak demand:** {peak_demand:,.2f} MW, "
                f"expected at {peak_datetime.strftime('%d %b %Y, %H:%M')}."
            )

            st.write(
                f"**Lowest demand:** {lowest_demand:,.2f} MW, "
                f"expected at {lowest_datetime.strftime('%d %b %Y, %H:%M')}."
            )

            st.write(
                f"**High-demand hours identified:** {len(high_demand_df)} "
                f"out of 24 forecast hours."
            )

            # 6. Recommended monitoring
            st.markdown("#### Recommended Monitoring")

            st.success(suggestion)

            if not high_demand_df.empty:
                st.warning(
                    "Closer monitoring is suggested during the identified "
                    "high-demand hours. These hours are based on the upper "
                    "quartile of this forecast, not an official grid-capacity limit."
                )

            

    except Exception as e:
        st.error(f"Unable to generate forecast: {e}")


# --------------------------------------------------
# PAGE 4: DATA MANAGEMENT
# --------------------------------------------------

elif page == "Data Management":

    st.header("Data Management")
    st.write(
        "Upload, validate and forecast using your own "
        "hourly electricity demand dataset."
    )

    # ==========================================
    # 1. UPLOAD DATASET
    # ==========================================

    st.subheader("Upload Custom Dataset")

    uploaded_file = st.file_uploader(
        "Upload an hourly electricity demand CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            custom_df = pd.read_csv(uploaded_file)

            if custom_df.empty:
                st.error("The uploaded CSV is empty.")

            else:

                st.subheader("Dataset Preview")

                st.dataframe(
                    custom_df.head(10),
                    use_container_width=True
                )

                # ==========================================
                # 2. SELECT TIMESTAMP AND DEMAND COLUMNS
                # ==========================================

                st.subheader("Identify Dataset Columns")

                if len(custom_df.columns) < 2:
                    st.error(
                        "The CSV must contain at least two columns: "
                        "one timestamp column and one demand column."
                    )

                else:

                    col1, col2 = st.columns(2)

                    with col1:

                        datetime_candidates = [
                            c for c in custom_df.columns
                            if c.lower().strip() in [
                                "datetime",
                                "date",
                                "timestamp",
                                "time",
                                "date_time"
                            ]
                        ]

                        default_datetime = (
                            datetime_candidates[0]
                            if datetime_candidates
                            else custom_df.columns[0]
                        )

                        datetime_column = st.selectbox(
                            "Select timestamp column",
                            options=list(custom_df.columns),
                            index=list(custom_df.columns).index(
                                default_datetime
                            )
                        )

                    with col2:

                        demand_options = [
                            c for c in custom_df.columns
                            if c != datetime_column
                        ]

                        demand_candidates = [
                            c for c in demand_options
                            if any(word in c.lower() for word in [
                                "demand",
                                "mw",
                                "kw",
                                "gw",
                                "load",
                                "consumption",
                                "power"
                            ])
                        ]

                        default_demand = (
                            demand_candidates[0]
                            if demand_candidates
                            else demand_options[0]
                        )

                        demand_column = st.selectbox(
                            "Select electricity demand column",
                            options=demand_options,
                            index=demand_options.index(default_demand)
                        )

                    # ==========================================
                    # 3. SELECT DEMAND UNIT
                    # ==========================================

                    st.subheader("Electricity Demand Unit")

                    column_name = demand_column.lower().strip()

                    if (
                        column_name.endswith("_mw")
                        or column_name.endswith("(mw)")
                    ):
                        suggested_unit = "MW"

                    elif (
                        column_name.endswith("_kw")
                        or column_name.endswith("(kw)")
                    ):
                        suggested_unit = "kW"

                    elif (
                        column_name.endswith("_gw")
                        or column_name.endswith("(gw)")
                    ):
                        suggested_unit = "GW"

                    elif (
                        column_name.endswith("_w")
                        or column_name.endswith("(w)")
                    ):
                        suggested_unit = "W"

                    else:
                        suggested_unit = "MW"

                    unit_options = ["MW", "kW", "GW", "W"]

                    unit = st.selectbox(
                        "Select the unit used in your dataset",
                        options=unit_options,
                        index=unit_options.index(suggested_unit),
                        help=(
                            "The unit is suggested from your column name. "
                            "Please verify it against your dataset documentation."
                        )
                    )

                    st.caption(
                        f"Suggested unit based on column name: "
                        f"{suggested_unit}. Please confirm that this "
                        "matches your dataset."
                    )

                    unit_factors = {
                        "MW": 1,
                        "kW": 0.001,
                        "GW": 1000,
                        "W": 0.000001
                    }

                    conversion_factor = unit_factors[unit]

                    # ==========================================
                    # 4. DATA PREPROCESSING
                    # ==========================================

                    valid_df = pd.DataFrame()

                    valid_df["Datetime"] = pd.to_datetime(
                        custom_df[datetime_column],
                        errors="coerce"
                    )

                    original_demand = pd.to_numeric(
                        custom_df[demand_column],
                        errors="coerce"
                    )

                    # Convert uploaded values into MW
                    valid_df["PJME_MW"] = (
                        original_demand * conversion_factor
                    )

                    valid_mask = (
                        valid_df["Datetime"].notna()
                        & valid_df["PJME_MW"].notna()
                        & np.isfinite(valid_df["PJME_MW"])
                        & (valid_df["PJME_MW"] >= 0)
                    )

                    invalid_rows = int((~valid_mask).sum())

                    valid_df = (
                        valid_df.loc[valid_mask]
                        .copy()
                        .sort_values("Datetime")
                        .reset_index(drop=True)
                    )

                    # ==========================================
                    # 5. DATA QUALITY CHECKS
                    # ==========================================

                    st.subheader("Data Quality")

                    # ------------------------------------------
                    # 5.1 DUPLICATE TIMESTAMP INSPECTION
                    # ------------------------------------------

                    duplicate_rows = valid_df[
                        valid_df["Datetime"].duplicated(keep=False)
                    ].sort_values("Datetime")

                    duplicate_count = int(
                        valid_df["Datetime"].duplicated().sum()
                    )

                    if duplicate_count > 0:

                        st.warning(
                            f"{duplicate_count} duplicate timestamp "
                            "occurrences detected."
                        )

                        st.markdown("#### Duplicate Records")

                        st.dataframe(
                            duplicate_rows,
                            use_container_width=True
                        )

                        st.caption(
                            "Repeated timestamps may be caused by "
                            "Daylight Saving Time or accidental duplicates. "
                            "Repeated readings will be averaged for "
                            "forecasting. The uploaded file is not modified."
                        )

                        # Average readings for identical timestamps
                        valid_df = (
                            valid_df.groupby(
                                "Datetime",
                                as_index=False
                            )["PJME_MW"]
                            .mean()
                            .sort_values("Datetime")
                            .reset_index(drop=True)
                        )

                        st.success(
                            f"{duplicate_count} duplicate occurrences "
                            "handled by averaging repeated readings."
                        )

                    else:

                        st.success(
                            "No duplicate timestamps detected."
                        )

                    duplicate_count_after = int(
                        valid_df["Datetime"].duplicated().sum()
                    )

                    # ------------------------------------------
                    # 5.2 DATASET STATISTICS
                    # ------------------------------------------

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Valid Records",
                        f"{len(valid_df):,}"
                    )

                    col2.metric(
                        "Invalid Rows",
                        f"{invalid_rows:,}"
                    )

                    col3.metric(
                        "Duplicate Timestamps Handled",
                        f"{duplicate_count:,}"
                    )

                    if not valid_df.empty:

                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            f"Average Demand ({unit})",
                            f"{valid_df['PJME_MW'].mean() / conversion_factor:,.2f}"
                        )

                        col2.metric(
                            f"Maximum Demand ({unit})",
                            f"{valid_df['PJME_MW'].max() / conversion_factor:,.2f}"
                        )

                        col3.metric(
                            f"Minimum Demand ({unit})",
                            f"{valid_df['PJME_MW'].min() / conversion_factor:,.2f}"
                        )

                    # ------------------------------------------
                    # 5.3 HOURLY CONTINUITY VALIDATION
                    # ------------------------------------------

                    hourly_data = False

                    if len(valid_df) >= 168:

                        recent_history = valid_df.tail(168)

                        time_differences = (
                            recent_history["Datetime"].diff().dropna()
                        )

                        hourly_data = time_differences.eq(
                            pd.Timedelta(hours=1)
                        ).all()

                    st.subheader("Validation Results")

                    if invalid_rows == 0:

                        st.success(
                            "All timestamps and demand values are valid."
                        )

                    else:

                        st.error(
                            f"{invalid_rows} invalid rows detected. "
                            "Please correct the uploaded dataset."
                        )

                    if duplicate_count_after == 0:

                        st.success(
                            "No duplicate timestamps remain after preprocessing."
                        )

                    else:

                        st.error(
                            "Duplicate timestamps remain."
                        )

                    if hourly_data:

                        st.success(
                            "Latest 168 observations have continuous "
                            "hourly intervals."
                        )

                    else:

                        st.error(
                            "The latest 168 observations do not have "
                            "continuous hourly intervals, or there are "
                            "not enough observations."
                        )

                    # ==========================================
                    # 6. CUSTOM DATASET FORECASTING
                    # ==========================================

                    st.divider()

                    st.subheader("Custom Dataset Forecasting")

                    st.info(
                        "Uploaded demand values are converted into MW "
                        "internally before being passed to the existing model."
                    )

                    st.warning(
                        "Model limitation: The Random Forest was trained "
                        "on PJM East electricity-demand data. Predictions "
                        "for other regions or different consumption "
                        "patterns may have lower accuracy. Results are "
                        "estimates, not guaranteed predictions."
                    )

                    can_forecast = (
                        len(valid_df) >= 168
                        and invalid_rows == 0
                        and duplicate_count_after == 0
                        and hourly_data
                    )

                    if len(valid_df) < 168:

                        st.warning(
                            "At least 168 valid hourly observations "
                            "are required."
                        )

                    if can_forecast:

                        st.success(
                            "Dataset passed structural validation "
                            "and is ready for forecasting."
                        )

                        if st.button(
                            "Generate Custom Dataset Forecast"
                        ):

                            try:

                                with st.spinner(
                                    "Generating 24-hour forecast..."
                                ):

                                    model = load_model()

                                    # Use latest 168 continuous observations
                                    forecast_history = (
                                        valid_df.tail(168).copy()
                                    )

                                    values = (
                                        forecast_history[
                                            "PJME_MW"
                                        ].tolist()
                                    )

                                    last_datetime = (
                                        forecast_history[
                                            "Datetime"
                                        ].iloc[-1]
                                    )

                                    predictions = []

                                    # Generate next 24 hours
                                    for _ in range(24):

                                        next_datetime = (
                                            last_datetime
                                            + pd.Timedelta(hours=1)
                                        )

                                        features = pd.DataFrame([{
                                            "Hour": next_datetime.hour,
                                            "Day": next_datetime.day,
                                            "DayOfWeek": next_datetime.dayofweek,
                                            "Month": next_datetime.month,
                                            "Year": next_datetime.year,
                                            "Lag_1": values[-1],
                                            "Lag_24": values[-24],
                                            "Lag_168": values[-168],
                                            "Rolling_24": np.mean(
                                                values[-24:]
                                            ),
                                            "Rolling_168": np.mean(
                                                values[-168:]
                                            )
                                        }])

                                        predicted_mw = model.predict(
                                            features
                                        )[0]

                                        predictions.append({
                                            "Datetime": next_datetime,
                                            "Predicted_Demand_MW": predicted_mw
                                        })

                                        values.append(predicted_mw)

                                        last_datetime = next_datetime

                                    custom_forecast_df = pd.DataFrame(
                                        predictions
                                    )

                                    # Convert predictions into selected unit
                                    display_column = (
                                        f"Predicted_Demand_{unit}"
                                    )

                                    custom_forecast_df[
                                        display_column
                                    ] = (
                                        custom_forecast_df[
                                            "Predicted_Demand_MW"
                                        ] / conversion_factor
                                    )

                                # ==========================================
                                # 7. FORECAST OVERVIEW
                                # ==========================================

                                st.success(
                                    "Custom dataset forecast generated successfully!"
                                )

                                st.subheader("Forecast Overview")

                                peak_index = (
                                    custom_forecast_df[
                                        display_column
                                    ].idxmax()
                                )

                                col1, col2, col3 = st.columns(3)

                                col1.metric(
                                    f"Average Predicted Demand ({unit})",
                                    f"{custom_forecast_df[display_column].mean():,.2f}"
                                )

                                col2.metric(
                                    f"Peak Predicted Demand ({unit})",
                                    f"{custom_forecast_df[display_column].max():,.2f}"
                                )

                                col3.metric(
                                    "Peak Demand Time",
                                    custom_forecast_df.loc[
                                        peak_index,
                                        "Datetime"
                                    ].strftime("%d %b, %H:%M")
                                )

                                # ==========================================
                                # 8. FORECAST GRAPH
                                # ==========================================

                                st.subheader(
                                    "Historical Demand & Forecast"
                                )

                                custom_fig = go.Figure()

                                custom_fig.add_trace(go.Scatter(
                                    x=forecast_history["Datetime"],
                                    y=(
                                        forecast_history["PJME_MW"]
                                        / conversion_factor
                                    ),
                                    name="Historical Demand",
                                    mode="lines",
                                    line=dict(
                                        color="#E5E4E2",
                                        width=2
                                    )
                                ))

                                custom_fig.add_trace(go.Scatter(
                                    x=custom_forecast_df["Datetime"],
                                    y=custom_forecast_df[display_column],
                                    name="Predicted Demand",
                                    mode="lines+markers",
                                    line=dict(
                                        color="#DCD2EC",
                                        width=3
                                    ),
                                    marker=dict(size=5)
                                ))

                                custom_fig.add_vline(
                                    x=forecast_history[
                                        "Datetime"
                                    ].iloc[-1],
                                    line_width=1.5,
                                    line_dash="dash",
                                    line_color="#DCD2EC",
                                    annotation_text="Forecast Begins"
                                )

                                custom_fig.update_layout(
                                    title=(
                                        "Custom Dataset 24-Hour Forecast"
                                    ),
                                    xaxis_title="Date & Time",
                                    yaxis_title=(
                                        f"Electricity Demand ({unit})"
                                    ),
                                    hovermode="x unified"
                                )

                                custom_fig = style_plotly_chart(
                                    custom_fig,
                                    450
                                )

                                st.plotly_chart(
                                    custom_fig,
                                    use_container_width=True,
                                    config={
                                        "displayModeBar": False
                                    }
                                )

                                # ==========================================
                                # 9. FORECAST TABLE & DOWNLOAD
                                # ==========================================

                                st.subheader("Forecast Details")

                                download_df = custom_forecast_df[
                                    ["Datetime", display_column]
                                ].copy()

                                st.dataframe(
                                    download_df,
                                    use_container_width=True
                                )

                                csv_data = download_df.to_csv(
                                    index=False
                                ).encode("utf-8")

                                st.download_button(
                                    label="Download Custom Forecast CSV",
                                    data=csv_data,
                                    file_name=(
                                        "custom_energy_demand_forecast.csv"
                                    ),
                                    mime="text/csv"
                                )

                            except Exception as e:

                                st.error(
                                    f"Unable to generate custom forecast: {e}"
                                )

        except Exception as e:

            st.error(
                f"Unable to process uploaded dataset: {e}"
            )

    else:

        st.info(
            "Upload a CSV file to inspect, validate and forecast "
            "your dataset."
        )

        st.write(
            "Supported units: MW, kW, GW and W."
        )

        st.write(
            "At least 168 continuous hourly observations are required."
        )


# --------------------------------------------------
# PAGE 5: MODEL INSIGHTS
# --------------------------------------------------
elif page == "Model Insights":
    try:
        model = load_model()

        st.header("Model Insights")
        st.write(
            "Understand how our Random Forest model analyses "
            "historical electricity demand and generates predictions."
        )

        st.subheader("Model Information")

        col1, col2, col3 = st.columns(3)
        col1.metric("Algorithm", "Random Forest")
        col2.metric("Number of Trees", model.n_estimators)
        col3.metric("Input Features", model.n_features_in_)

        st.write("**Learning approach:** Supervised Machine Learning")
        st.write("**Prediction target:** Hourly electricity demand (MW)")
        st.write("**Dataset:** PJM East hourly electricity demand")

        st.divider()
        st.subheader("Feature Importance")

        feature_names = getattr(
            model,
            "feature_names_in_",
            [
                "Hour", "Day", "DayOfWeek", "Month", "Year",
                "Lag_1", "Lag_24", "Lag_168",
                "Rolling_24", "Rolling_168"
            ]
        )

        importance_df = pd.DataFrame({
            "Feature": feature_names,
            "Importance": model.feature_importances_
        }).sort_values("Importance", ascending=False)

        importance_fig = gradient_bars(
            importance_df["Feature"],
            importance_df["Importance"],
            hover="%{y}<br>Importance: %{customdata:.4f}<extra></extra>",
            title="Relative Importance of Model Features",
            horizontal=True
        )

        importance_fig.update_layout(
            yaxis=dict(
                categoryorder="total ascending",
                title="",
                color="#E5E4E2"
            ),
            xaxis_title="Importance"
        )
        importance_fig = style_plotly_chart(importance_fig, 400)
        st.plotly_chart(
            importance_fig,
            width="stretch",
            config={"displayModeBar": False}
        )

        st.dataframe(importance_df, use_container_width="stretch")

        st.subheader("How the Model Makes Predictions")
        st.markdown("""
        - **Time Features:** Capture hourly, daily and seasonal demand patterns.
        - **Lag Features:** Use demand from previous hours, previous day and previous week.
        - **Rolling Features:** Capture average demand over the previous 24 and 168 hours.
        """)

        st.divider()
        st.subheader("Forecasting Methodology")
        st.write("""
        Our system uses recursive forecasting to predict the next 24 hours.

        Each predicted hour is added to the historical sequence and used
        to generate the following prediction. This allows the model to
        forecast multiple hours into the future.
        """)

        st.info(
            "Feature importance indicates how much a feature contributes "
            "to the Random Forest's decisions. It does not establish causation."
        )

    except Exception as e:
        st.error(f"Unable to load model insights: {e}")
