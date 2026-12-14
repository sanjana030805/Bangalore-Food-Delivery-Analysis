
import streamlit as st, pandas as pd, plotly.express as px
st.set_page_config(page_title="Bangalore Food Delivery Analysis", layout="wide")
st.title("🍔 Bangalore Food Delivery Analysis")
st.caption("Micro Project | 500 records | Sep-Nov 2026 | Python • Pandas • Plotly • Streamlit")
@st.cache_data
def load():
    import pathlib
    p = pathlib.Path(__file__).resolve().parent.parent / "data" / "food_delivery_orders.csv"
    return pd.read_csv(p, parse_dates=["date"])
df=load()
c1,c2,c3,c4=st.columns(4)
c1.metric("Total Revenue", f"Rs.{df.revenue.sum():,.0f}")
c2.metric("Total Orders", f"{df.orders.sum():,}")
c3.metric("Avg Order Value", f"Rs.{df.avg_order_value.mean():.0f}")
c4.metric("Avg Rating", f"{df.rating.mean():.2f} ⭐")
area=st.multiselect("Filter by Area", df.area.unique(), default=list(df.area.unique()))
cuisine=st.multiselect("Filter by Cuisine", df.cuisine.unique(), default=list(df.cuisine.unique()))
f=df[df.area.isin(area) & df.cuisine.isin(cuisine)]
col1,col2=st.columns(2)
with col1: st.plotly_chart(px.bar(f.groupby("cuisine",as_index=False).revenue.sum().sort_values("revenue"), x="cuisine", y="revenue", title="Revenue by Cuisine", color="revenue"), use_container_width=True)
with col2: st.plotly_chart(px.bar(f.groupby("area",as_index=False).revenue.sum().sort_values("revenue"), x="area", y="revenue", title="Revenue by Area", color="revenue"), use_container_width=True)
col3,col4=st.columns(2)
with col3: st.plotly_chart(px.scatter(f, x="discount_pct", y="orders", color="cuisine", title="Discount % vs Orders"), use_container_width=True)
with col4: st.plotly_chart(px.line(f.groupby("date",as_index=False).revenue.sum(), x="date", y="revenue", title="Revenue Trend"), use_container_width=True)
st.subheader("Insights")
st.write("1. Biryani & North Indian drive highest revenue. 2. Koramangala & HSR Layout are top areas. 3. 20-30% discount gives best order lift without killing revenue. 4. Delivery under 30 mins correlates with rating above 4.3.")
st.dataframe(f.head(20), use_container_width=True)
