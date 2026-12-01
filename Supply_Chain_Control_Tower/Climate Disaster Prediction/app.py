from pathlib import Path
import sys
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="MissAlpha Climate Intelligence", page_icon="🌍", layout="wide")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

try:
    from src.config import MODEL_DIR
    from src.data_utils import load_climate_data, FEATURES
    from src.predict import predict_flood, predict_extreme
except Exception as e:
    st.error("Could not load project modules. Put app.py in the project root beside src/ and data/.")
    st.exception(e)
    st.stop()

st.markdown("""
<style>
/* Layout and header */
.block-container {padding-top:1.4rem; padding-bottom:2.5rem;}
.hero {
    background:linear-gradient(115deg,#102a43,#176b87);
    padding:25px 28px; border-radius:16px; color:#ffffff;
}
.hero h1 {color:#ffffff !important; margin:0;}
.hero p {color:#e2f3f7 !important; margin:8px 0 0;}

/* High-contrast KPI cards: dark card + white text works in either app theme */
div[data-testid="stMetric"] {
    background:#17324d !important;
    border:1px solid #315675 !important;
    padding:16px 16px 14px !important;
    border-radius:12px !important;
    min-height:112px;
}
div[data-testid="stMetric"] * {
    color:#ffffff !important;
    opacity:1 !important;
}
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] > div,
div[data-testid="stMetricDelta"] {
    color:#ffffff !important;
}
div[data-testid="stMetricLabel"] p {font-size:0.92rem !important; font-weight:600 !important;}
div[data-testid="stMetricValue"] {font-size:1.9rem !important; font-weight:750 !important;}

/* Improve readability of common Streamlit text and table surfaces */
[data-testid="stDataFrame"] {border:1px solid rgba(128,145,165,.35); border-radius:10px;}
[data-testid="stCaptionContainer"] {opacity:1 !important;}
.stCaption, small {opacity:1;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def get_data():
    return load_climate_data()

def intro(heading, body):
    st.info(f"**{heading}**  \n{body}")

def category(score):
    if score < .34: return "Low"
    if score < .67: return "Medium"
    return "High"

def show_result(result):
    label = result["risk"]
    score = float(result["probability"])
    a, b = st.columns(2)
    a.metric("Illustrative risk category", label)
    b.metric("Model score", f"{score*100:.1f}%")
    st.progress(max(0, min(1, score)))
    messages = {
        "Low": "The score falls in the lowest illustrative band. It does not mean a hazard is impossible.",
        "Medium": "The score falls in the middle illustrative band. Review the inputs and data quality.",
        "High": "The score falls in the highest illustrative band. This is not an official warning."
    }
    st.write(messages.get(label, ""))
    st.caption("The bundled model uses synthetic demonstration data. Its score is not a calibrated real-world probability.")

try:
    df = get_data()
except Exception as e:
    st.error("Dataset could not be loaded. Check data/demo_climate.csv.")
    st.exception(e)
    st.stop()

st.markdown("""
<div class="hero">
<h1>🌍 MissAlpha™ Climate Disaster Prediction</h1>
<p>Understand climate data, explore model predictions and learn how the AI workflow operates.</p>
</div>
""", unsafe_allow_html=True)
st.warning("RESEARCH DEMONSTRATION ONLY — Not an official warning service. Never use these outputs for emergency or life-safety decisions.")

with st.sidebar:
    st.title("🌍 MissAlpha™")
    st.caption("Climate Intelligence Lab")
    page = st.radio("NAVIGATION", [
        "🏠 Overview", "🌧️ Flood prediction", "🌪️ Extreme weather",
        "🗺️ Risk map", "🧠 Understand the AI", "📚 Dataset guide"
    ])
    st.divider()
    st.warning("Synthetic demo dataset")
    st.caption(f"{len(df):,} records loaded")

if page == "🏠 Overview":
    intro("Welcome", "This page gives you a quick understanding of the data and the complete project workflow.")
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("Observations", f"{len(df):,}")
    k2.metric("Locations", df.location.nunique())
    k3.metric("Average rainfall", f"{df.rainfall_mm.mean():.1f} mm")
    k4.metric("Average temperature", f"{df.temperature_c.mean():.1f} °C")

    st.subheader("How the project works")
    stages = [
        ("1. Collect data","Climate observations and satellite imagery"),
        ("2. Preprocess","Clean missing values and align dates"),
        ("3. Explore","Find patterns with charts and statistics"),
        ("4. Train AI","Learn patterns from historical examples"),
        ("5. Evaluate","Check precision, recall and model errors"),
        ("6. Visualize","Explain scores and geographical summaries")
    ]
    cols = st.columns(3)
    for i,(title,desc) in enumerate(stages):
        with cols[i%3]:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.write(desc)

    st.subheader("Climate trends")
    monthly = df.assign(month=df.date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(
        rainfall_mm=("rainfall_mm","mean"),
        temperature_c=("temperature_c","mean"),
        humidity_pct=("humidity_pct","mean"))
    t1,t2,t3 = st.tabs(["Rainfall","Temperature","Humidity"])
    with t1:
        st.plotly_chart(px.line(monthly,x="month",y="rainfall_mm",markers=True,title="Average rainfall by month"),use_container_width=True)
        st.caption("Look for months with relatively high or low average rainfall.")
    with t2:
        st.plotly_chart(px.line(monthly,x="month",y="temperature_c",markers=True,title="Average temperature by month"),use_container_width=True)
        st.caption("Seasonal patterns provide context; this chart is not a forecast.")
    with t3:
        st.plotly_chart(px.line(monthly,x="month",y="humidity_pct",markers=True,title="Average humidity by month"),use_container_width=True)

    st.subheader("Three project modules")
    a,b,c = st.columns(3)
    a.markdown("### 🌧️ Flood")
    a.write("Tabular weather and environmental measurements.")
    a.caption("Random Forest baseline")
    b.markdown("### 🔥 Wildfire")
    b.write("Labeled satellite image tiles.")
    b.caption("CNN training pipeline; images required")
    c.markdown("### 🌪️ Extreme weather")
    c.write("Weather observations and temporal patterns.")
    c.caption("Random Forest baseline; LSTM extension")

    with st.expander("View sample dataset"):
        st.dataframe(df.head(20),use_container_width=True)
    with st.expander("View summary statistics"):
        st.dataframe(df[FEATURES].describe().T,use_container_width=True)

elif page == "🌧️ Flood prediction":
    intro("Flood prediction lab","Enter environmental measurements, run the trained model and understand what its output means.")
    st.subheader("1. What do the inputs mean?")
    meanings = {
        "rainfall_mm":"Amount of rain, measured in millimetres.",
        "temperature_c":"Air temperature in degrees Celsius.",
        "humidity_pct":"Relative humidity in the air, as a percentage.",
        "wind_speed_kmh":"Wind speed in kilometres per hour.",
        "pressure_hpa":"Atmospheric pressure in hectopascals.",
        "soil_moisture_pct":"Soil moisture proxy, as a percentage.",
        "elevation_m":"Height above sea level in metres."
    }
    with st.expander("Explain all seven model inputs",expanded=True):
        for key in FEATURES:
            st.write(f"**{key}:** {meanings.get(key,'Environmental input feature.')}")

    if not (MODEL_DIR/"flood_rf_demo.joblib").exists():
        st.error("Flood model not found. Run: python -m src.train_flood")
        st.stop()

    st.subheader("2. Enter example weather conditions")
    st.caption("Change the starting values to explore the model. These values are not live measurements.")
    with st.form("flood_form"):
        left,right = st.columns(2)
        specs = [
            ("rainfall_mm","Rainfall (mm)",0.,300.,50.),
            ("temperature_c","Temperature (°C)",-10.,55.,30.),
            ("humidity_pct","Humidity (%)",0.,100.,75.),
            ("wind_speed_kmh","Wind speed (km/h)",0.,200.,15.),
            ("pressure_hpa","Pressure (hPa)",850.,1100.,1005.),
            ("soil_moisture_pct","Soil moisture (%)",0.,100.,45.),
            ("elevation_m","Elevation (m)",0.,5000.,100.)
        ]
        values={}
        for i,(key,label,lo,hi,default) in enumerate(specs):
            with (left if i%2==0 else right):
                values[key]=st.number_input(label,min_value=lo,max_value=hi,value=default)
        submitted=st.form_submit_button("🔍 Estimate illustrative flood risk",use_container_width=True)

    if submitted:
        try:
            st.session_state.flood_result=predict_flood(values)
            st.session_state.flood_values=values
        except Exception as e:
            st.error("Prediction failed.")
            st.exception(e)

    if "flood_result" in st.session_state:
        st.divider()
        st.subheader("3. Understand the model output")
        show_result(st.session_state.flood_result)
        with st.expander("Show submitted input values"):
            st.dataframe(pd.DataFrame([st.session_state.flood_values]).T.rename(columns={0:"Input"}))
        st.markdown("**How the model works:**")
        st.write("The seven values are passed to a trained Random Forest. Its trees combine their learned decisions to produce a class score. The dashboard converts that score into illustrative Low, Medium or High bands.")
        st.warning("The model was trained on synthetic data. Its score is for software demonstration only, not an actual flood probability.")

elif page == "🌪️ Extreme weather":
    intro("Extreme-weather analysis","Explore the current baseline and learn why classification is different from forecasting.")
    st.write("Extreme-weather research can study heatwaves, heavy rainfall, strong winds and severe storms. Each event type needs a clear label and prediction horizon.")
    if not (MODEL_DIR/"extreme_rf_demo.joblib").exists():
        st.error("Model not found. Run: python -m src.train_extreme")
    else:
        st.subheader("Run a demonstration example")
        st.caption("This uses median values from the demonstration dataset.")
        if st.button("Analyze example conditions",use_container_width=True):
            try:
                st.session_state.extreme_result=predict_extreme(df[FEATURES].median().to_dict())
            except Exception as e:
                st.error("Analysis failed.")
                st.exception(e)
        if "extreme_result" in st.session_state:
            show_result(st.session_state.extreme_result)

    a,b=st.columns(2)
    with a:
        with st.container(border=True):
            st.markdown("### Classification")
            st.write("Does this input record resemble the positive class learned during training?")
            st.caption("This is what the current baseline demonstrates.")
    with b:
        with st.container(border=True):
            st.markdown("### Forecasting")
            st.write("What may happen in a future time window, based on past sequences?")
            st.caption("Requires chronological data, a defined horizon and walk-forward validation.")

elif page == "🗺️ Risk map":
    intro("Geographic risk map","Explore locations represented in the sample dataset. These are illustrative points, not live hazard alerts.")
    try:
        import folium
        from streamlit_folium import st_folium
        map_df=df.groupby("location",as_index=False).agg(
            latitude=("latitude","first"),longitude=("longitude","first"),
            flood_share=("flood_risk","mean"),records=("location","size"))
        map_df["risk"]=pd.cut(map_df.flood_share,[-.01,.34,.67,1.01],labels=["Low","Medium","High"]).astype(str)
        selected=st.selectbox("Choose location",["All locations"]+sorted(map_df.location.tolist()))
        shown=map_df if selected=="All locations" else map_df[map_df.location==selected]
        colors={"Low":"green","Medium":"orange","High":"red"}
        fmap=folium.Map(location=[20.5,78.9],zoom_start=5,tiles="CartoDB positron")
        for _,r in shown.iterrows():
            folium.CircleMarker([r.latitude,r.longitude],radius=9,color=colors[r.risk],
                fill=True,fill_opacity=.75,
                popup=f"{r.location}: illustrative {r.risk} group; {r.records} records").add_to(fmap)
        st_folium(fmap,use_container_width=True,height=520)
        st.caption("Green / orange / red represent illustrative groups calculated from synthetic labels.")
        st.dataframe(shown,use_container_width=True)
    except ImportError:
        st.error("Install map packages: pip install folium streamlit-folium")

elif page == "🧠 Understand the AI":
    intro("Understand the AI models","This page explains what each model receives, learns and returns.")
    with st.expander("🌳 Random Forest — flood and extreme-weather baseline",expanded=True):
        st.write("Random Forest builds many decision trees from training examples. Their outputs are combined to make a prediction.")
        st.markdown("**Input:** numerical climate measurements.")
        st.markdown("**Learning:** finds patterns between input variables and historical labels.")
        st.markdown("**Output:** predicted class and model score.")
        st.code("Climate features → Decision trees → Combined prediction")
    with st.expander("🖼️ CNN — wildfire satellite imagery"):
        st.write("A Convolutional Neural Network learns spatial patterns from labeled satellite image tiles.")
        st.markdown("**Input:** labeled satellite image tiles.")
        st.markdown("**Learning:** convolution and pooling layers learn image features.")
        st.markdown("**Output:** image class score, such as fire-like or no-fire-like.")
        st.warning("CNN training is not complete until real, labeled image tiles are provided and the model is trained.")
    with st.expander("⏳ LSTM — time-series analysis"):
        st.write("Long Short-Term Memory networks learn patterns across ordered observations, such as rainfall and temperature over time.")
        st.markdown("**Input:** historical sequences.")
        st.markdown("**Learning:** temporal relationships.")
        st.markdown("**Output:** a future value or event score, depending on the task definition.")
        st.warning("A genuine LSTM forecast requires chronological data and walk-forward validation.")
    st.subheader("Evaluation metrics")
    metrics={
        "Accuracy":"Share of all predictions that are correct.",
        "Precision":"Among predicted positive cases, how many are truly positive.",
        "Recall":"Among actual positive cases, how many the model detects.",
        "F1-score":"Balance between precision and recall.",
        "ROC-AUC":"How well scores rank positive cases above negative cases across thresholds."
    }
    for name,desc in metrics.items():
        st.markdown(f"**{name}:** {desc}")
    st.info("For rare hazards, also inspect PR-AUC, calibration, false negatives and performance on unseen locations and dates.")

elif page == "📚 Dataset guide":
    intro("Dataset and project guide","Understand the columns, data limitations and what must be documented before using real climate data.")
    st.error("Current dataset status: synthetic demonstration data. It is not downloaded from NASA, NOAA or Copernicus.")
    dictionary=pd.DataFrame([
        ("date","Observation date","Date"),("location","Illustrative location name","Text"),
        ("latitude / longitude","Illustrative coordinates","Degrees"),
        ("rainfall_mm","Rainfall amount","mm"),("temperature_c","Air temperature","°C"),
        ("humidity_pct","Relative humidity","%"),("wind_speed_kmh","Wind speed","km/h"),
        ("pressure_hpa","Atmospheric pressure","hPa"),("soil_moisture_pct","Soil moisture proxy","%"),
        ("elevation_m","Elevation","m"),("flood_risk","Synthetic flood target","0/1"),
        ("extreme_weather","Synthetic extreme-weather target","0/1")
    ],columns=["Column","Meaning","Unit"])
    st.dataframe(dictionary,use_container_width=True,hide_index=True)

    st.subheader("Real-world dataset sources")
    sources=[
        ("NASA GPM IMERG","Satellite precipitation","https://gpm.nasa.gov/data/imerg"),
        ("NASA FIRMS","Satellite active-fire detections","https://firms.modaps.eosdis.nasa.gov/"),
        ("Copernicus ERA5","Historical weather and climate reanalysis","https://cds.climate.copernicus.eu/"),
        ("NOAA Climate Data Online","Station-based climate observations","https://www.ncei.noaa.gov/cdo-web/"),
        ("Google Earth Engine","Satellite imagery and geospatial analysis","https://developers.google.com/earth-engine/")
    ]
    for name,purpose,url in sources:
        st.markdown(f"**{name}** — {purpose}  \n{url}")
    st.subheader("Before replacing demo data")
    st.markdown("""
    - Record provider, dataset name, download date and licence.
    - Record geographic coverage, date range, resolution and units.
    - Preserve quality flags and missing-value codes.
    - Define how hazard labels were created.
    - Use time-based and location-based train/test splits.
    - Keep observed events separate from model predictions.
    """)
    st.subheader("Recommended development order")
    st.markdown("""
    1. Run and understand the demonstration workflow.
    2. Select one study region and define the prediction horizon.
    3. Collect and document authoritative observations.
    4. Validate the flood model independently.
    5. Prepare labeled satellite tiles and train the wildfire CNN.
    6. Build a time-series dataset and evaluate LSTM against simple baselines.
    7. Complete mapping, dashboard, error analysis and final report.
    """)

st.divider()
st.caption("MissAlpha™ AI Labs | Educational research prototype | Consult authorized agencies for official warnings.")
