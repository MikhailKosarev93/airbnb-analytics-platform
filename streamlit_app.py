import streamlit as st
import duckdb
import pandas as pd

st.set_page_config(page_title="Airbnb Analytics Platform", layout="wide")

DB_PATH = "dbt_airbnb/airbnb_dbt/airbnb.duckdb"
conn = duckdb.connect(DB_PATH, read_only=True)

st.title("Airbnb Analytics Platform")
st.markdown("Dashboard analytique construit avec DuckDB, dbt et Streamlit.")

# KPI
nb_listings = conn.execute("select count(*) from silver_listings").fetchone()[0]
nb_hosts = conn.execute("select count(*) from silver_hosts").fetchone()[0]
nb_reviews = conn.execute("select count(*) from silver_reviews").fetchone()[0]
pct_superhosts = conn.execute("""
    select round(
        100.0 * avg(case when host_is_superhost then 1 else 0 end),
        2
    )
    from silver_hosts
""").fetchone()[0]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total listings", nb_listings)
col2.metric("Total hosts", nb_hosts)
col3.metric("Total reviews", nb_reviews)
col4.metric("% superhosts", pct_superhosts)

st.divider()

# Filter
room_types_df = conn.execute("""
    select distinct room_type
    from silver_listings
    where room_type is not null
    order by room_type
""").fetchdf()

room_types = room_types_df["room_type"].tolist()
selected_room_type = st.selectbox("Filter by room type", ["All"] + room_types)

# 1. Listings / average price
st.subheader("Average price by room type")

query_listings = """
    select room_type, nb_listings, avg_price, avg_minimum_nights
    from gold_kpi_listings
"""

if selected_room_type != "All":
    query_listings += f" where room_type = '{selected_room_type}'"

df_listings = conn.execute(query_listings).fetchdf()

if not df_listings.empty:
    st.bar_chart(df_listings.set_index("room_type")["avg_price"])
    st.dataframe(df_listings, use_container_width=True)
else:
    st.info("No data available for the selected room type.")

st.divider()

# 2. Reviews sentiment
st.subheader("Reviews by sentiment")

df_reviews = conn.execute("""
    select sentiment, nb_reviews
    from gold_kpi_reviews
    order by nb_reviews desc
""").fetchdf()

st.bar_chart(df_reviews.set_index("sentiment")["nb_reviews"])
st.dataframe(df_reviews, use_container_width=True)

st.divider()

# 3. Hosts
st.subheader("Hosts by superhost status")

df_hosts = conn.execute("""
    select
        case
            when host_is_superhost then 'Superhost'
            else 'Standard host'
        end as host_status,
        nb_hosts
    from gold_kpi_hosts
""").fetchdf()

st.bar_chart(df_hosts.set_index("host_status")["nb_hosts"])
st.dataframe(df_hosts, use_container_width=True)

st.divider()

# 4. Full moon impact
st.subheader("Impact of full moon on reviews")

df_moon = conn.execute("""
    select
        case
            when is_full_moon = 1 then 'Full moon'
            else 'Normal night'
        end as moon_period,
        sentiment,
        nb_reviews
    from gold_full_moon_impact
    order by moon_period, sentiment
""").fetchdf()

st.dataframe(df_moon, use_container_width=True)

pivot_moon = df_moon.pivot(index="moon_period", columns="sentiment", values="nb_reviews").fillna(0)
st.bar_chart(pivot_moon)

st.divider()

st.subheader("Preview of enriched reviews data")
df_preview = conn.execute("""
    select *
    from silver_reviews_enriched
    limit 20
""").fetchdf()

st.dataframe(df_preview, use_container_width=True)
