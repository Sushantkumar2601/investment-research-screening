import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Investment Research Screener", page_icon="🔎", layout="wide")
st.title("🔎 Investment Research & Company Screening")
st.caption("A decision-support prototype that scores sample companies using transparent, user-editable criteria.")

SAMPLE = pd.DataFrame([
    {"Company":"Northstar Components","Sector":"Manufacturing","Revenue Growth %":18,"EBITDA Margin %":22,"Debt / EBITDA":1.4,"Market Growth %":9},
    {"Company":"BluePeak Software","Sector":"Software","Revenue Growth %":31,"EBITDA Margin %":19,"Debt / EBITDA":0.6,"Market Growth %":14},
    {"Company":"Evergreen Retail","Sector":"Retail","Revenue Growth %":8,"EBITDA Margin %":11,"Debt / EBITDA":3.2,"Market Growth %":5},
    {"Company":"Summit Healthcare","Sector":"Healthcare","Revenue Growth %":15,"EBITDA Margin %":17,"Debt / EBITDA":2.1,"Market Growth %":10},
    {"Company":"Cedar Logistics","Sector":"Logistics","Revenue Growth %":12,"EBITDA Margin %":14,"Debt / EBITDA":1.0,"Market Growth %":7},
])
st.info("The included companies and metrics are fictional sample data. Replace them with verified research before drawing conclusions.")

with st.sidebar:
    st.header("Screening thresholds")
    min_growth = st.slider("Minimum revenue growth (%)", 0, 40, 12)
    min_margin = st.slider("Minimum EBITDA margin (%)", 0, 40, 15)
    max_debt = st.slider("Maximum Debt / EBITDA", 0.0, 5.0, 2.5, 0.1)
    min_market = st.slider("Minimum market growth (%)", 0, 25, 7)

st.subheader("Company universe")
uploaded = st.file_uploader("Upload company data CSV (optional)", type=["csv"])
if uploaded:
    try:
        data = pd.read_csv(uploaded)
        required = set(SAMPLE.columns)
        if not required.issubset(data.columns):
            st.error("CSV must contain: " + ", ".join(SAMPLE.columns))
            st.stop()
    except Exception as e:
        st.error(f"Unable to read CSV: {e}")
        st.stop()
else:
    data = SAMPLE.copy()

edited = st.data_editor(data, use_container_width=True, num_rows="dynamic")
for col in ["Revenue Growth %","EBITDA Margin %","Debt / EBITDA","Market Growth %"]:
    edited[col] = pd.to_numeric(edited[col], errors="coerce")

def score(row):
    points = 0
    points += 30 if row["Revenue Growth %"] >= min_growth else 0
    points += 25 if row["EBITDA Margin %"] >= min_margin else 0
    points += 25 if row["Debt / EBITDA"] <= max_debt else 0
    points += 20 if row["Market Growth %"] >= min_market else 0
    return points

edited["Screening Score"] = edited.apply(score, axis=1)
def decision(row):
    if row["Screening Score"] >= 80: return "Shortlist"
    if row["Screening Score"] >= 50: return "Further review"
    return "Does not meet screen"
edited["Screening Outcome"] = edited.apply(decision, axis=1)

def risks(row):
    flags = []
    if row["Revenue Growth %"] < min_growth: flags.append("Growth below threshold")
    if row["EBITDA Margin %"] < min_margin: flags.append("Margin below threshold")
    if row["Debt / EBITDA"] > max_debt: flags.append("Leverage above threshold")
    if row["Market Growth %"] < min_market: flags.append("Market growth below threshold")
    return ", ".join(flags) if flags else "No threshold flags"

edited["Risk Flags"] = edited.apply(risks, axis=1)
c1,c2,c3 = st.columns(3)
c1.metric("Companies screened", len(edited))
c2.metric("Shortlisted", int((edited["Screening Outcome"]=="Shortlist").sum()))
c3.metric("Average score", f"{edited['Screening Score'].mean():.0f}/100" if len(edited) else "—")

st.subheader("Screening results")
st.dataframe(edited.sort_values("Screening Score", ascending=False), use_container_width=True)
if len(edited):
    st.plotly_chart(px.bar(edited.sort_values("Screening Score", ascending=False), x="Company", y="Screening Score", color="Screening Outcome", title="Company screening scores"), use_container_width=True)

st.subheader("How the score works")
st.write("Revenue growth: 30 points · EBITDA margin: 25 points · Leverage: 25 points · Market growth: 20 points.")
st.warning("This is a transparent illustrative scoring model, not an investment recommendation. Thresholds and weights should be validated with domain experts.")
st.download_button("Download screening results (CSV)", edited.to_csv(index=False).encode("utf-8"), "screening_results.csv", "text/csv")
