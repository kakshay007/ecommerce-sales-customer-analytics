
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Olist | E-commerce Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    h1 {
        font-weight: 750;
        letter-spacing: -1px;
    }

    h2, h3 {
        font-weight: 650;
        letter-spacing: -0.3px;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.07);
        border: 1px solid rgba(128, 128, 128, 0.18);
        padding: 18px 18px 14px 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.88rem;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        font-size: 1.65rem;
        font-weight: 700;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.15);
    }

    div[data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
    }

    .section-description {
        color: #808080;
        font-size: 0.92rem;
        margin-top: -10px;
        margin-bottom: 18px;
    }
</style>
""", unsafe_allow_html=True)


# ==================================================
# DATABASE CONNECTION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "olist_analytics.db"


@st.cache_data
def load_data(query):
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql_query(query, connection)


if not DB_PATH.exists():
    st.error(f"Database not found: {DB_PATH}")
    st.stop()


# ==================================================
# CHART FORMATTING
# ==================================================

def style_chart(fig, height=420):
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(
            family="Arial",
            size=12,
            color="#475569"
        ),
        title=dict(
            x=0.02,
            xanchor="left",
            font=dict(size=17)
        ),
        margin=dict(l=20, r=20, t=65, b=25),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend_title_text="",
        hoverlabel=dict(
            bgcolor="white",
            font_size=12
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E9EEF5",
        zeroline=False
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E9EEF5",
        zeroline=False
    )

    return fig


def display_chart(fig):
    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False}
    )


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.title("📊 Olist Analytics")
    st.caption("E-commerce Business Intelligence")

    st.divider()

    st.markdown("**PROJECT**")
    st.write("E-commerce Sales & Customer Analytics")

    st.markdown("**DATA SOURCE**")
    st.write("Brazilian Olist E-commerce Dataset")

    st.markdown("**DATA PERIOD**")
    st.write("2016–2018")

    st.divider()

    st.markdown("**PURCHASE DATE FILTER**")

    date_range = st.date_input(
        "Select date range",
        value=(
            pd.to_datetime("2016-09-04").date(),
            pd.to_datetime("2018-10-17").date()
        ),
        min_value=pd.to_datetime("2016-09-04").date(),
        max_value=pd.to_datetime("2018-10-17").date()
    )

    if len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date = date_range[0]
        end_date = date_range[0]

    st.divider()

    st.markdown("**DASHBOARD CONTENTS**")
    st.markdown("""
    - Executive Overview
    - Monthly Sales
    - Product Categories
    - Customer Analytics
    - Geographic Distribution
    - Payment Behaviour
    - Delivery Performance
    - Business Insights
    """)

    st.divider()

    st.caption("Developed using Python, SQL, SQLite, Streamlit and Plotly.")


# Reusable purchase-date condition
date_filter = (
    f"DATE(o.order_purchase_timestamp) "
    f"BETWEEN '{start_date}' AND '{end_date}'"
)


# ==================================================
# MAIN HEADER
# ==================================================

st.title("E-commerce Sales & Customer Analytics")

st.markdown(
    "An interactive business intelligence dashboard analysing "
    "sales performance, product categories, customer purchasing "
    "behaviour, payment preferences and delivery satisfaction."
)

st.caption(
    f"Selected analysis period: "
    f"{start_date:%d %b %Y} — {end_date:%d %b %Y}"
)

st.divider()


# ==================================================
# EXECUTIVE METRICS
# ==================================================

metrics_query = f"""
SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,

    COUNT(DISTINCT CASE
        WHEN o.order_status = 'delivered'
        THEN o.order_id
    END) AS delivered_orders,

    ROUND(SUM(p.payment_value), 2) AS total_payment_value,

    ROUND(
        SUM(p.payment_value) /
        NULLIF(COUNT(DISTINCT p.order_id), 0),
        2
    ) AS average_order_value

FROM orders o

LEFT JOIN order_payments p
    ON o.order_id = p.order_id

WHERE {date_filter};
"""

metrics = load_data(metrics_query).iloc[0]

delivery_rate = (
    metrics["delivered_orders"] / metrics["total_orders"] * 100
    if metrics["total_orders"] else 0
)

st.subheader("Executive Overview")

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

kpi1.metric(
    "Total Orders",
    f"{metrics['total_orders']:,.0f}"
)

kpi2.metric(
    "Delivered Orders",
    f"{metrics['delivered_orders']:,.0f}"
)

kpi3.metric(
    "Payment Value",
    f"R$ {metrics['total_payment_value']:,.0f}"
)

kpi4.metric(
    "Average Order Value",
    f"R$ {metrics['average_order_value']:,.2f}"
)

kpi5.metric(
    "Delivery Rate",
    f"{delivery_rate:.2f}%"
)

st.divider()


# ==================================================
# MONTHLY SALES PERFORMANCE
# ==================================================

st.subheader("Monthly Sales Performance")

st.markdown(
    '<p class="section-description">'
    'Monthly payment value and order activity.'
    '</p>',
    unsafe_allow_html=True
)

monthly_query = f"""
SELECT
    SUBSTR(o.order_purchase_timestamp, 1, 7) AS order_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS payment_value

FROM orders o

JOIN order_payments p
    ON o.order_id = p.order_id

WHERE {date_filter}

GROUP BY order_month
ORDER BY order_month;
"""

monthly = load_data(monthly_query)

if not monthly.empty:
    col1, col2 = st.columns(2)

    with col1:
        sales_fig = px.line(
            monthly,
            x="order_month",
            y="payment_value",
            markers=True,
            title="Monthly Payment Value",
            labels={
                "order_month": "Month",
                "payment_value": "Payment Value (R$)"
            }
        )

        sales_fig.update_traces(
            line=dict(width=3),
            marker=dict(size=7),
            hovertemplate="Month: %{x}<br>Payment: R$ %{y:,.2f}<extra></extra>"
        )

        style_chart(sales_fig)
        display_chart(sales_fig)

    with col2:
        orders_fig = px.bar(
            monthly,
            x="order_month",
            y="total_orders",
            title="Monthly Order Volume",
            labels={
                "order_month": "Month",
                "total_orders": "Number of Orders"
            },
            text_auto=True
        )

        style_chart(orders_fig)
        display_chart(orders_fig)

else:
    st.info("No monthly sales data is available for this period.")

st.caption(
    "Monthly comparisons should account for partial months at the "
    "beginning or end of the selected date range."
)


# ==================================================
# PRODUCT CATEGORY PERFORMANCE
# ==================================================

st.divider()
st.subheader("Product Category Performance")

st.markdown(
    '<p class="section-description">'
    'Identify the product categories generating the highest revenue '
    'and order-item volume.'
    '</p>',
    unsafe_allow_html=True
)

category_query = f"""
SELECT
    COALESCE(
        p.product_category_name_english,
        'unknown'
    ) AS category,

    COUNT(*) AS order_items,

    COUNT(DISTINCT oi.order_id) AS unique_orders,

    ROUND(SUM(oi.price), 2) AS item_revenue

FROM order_items oi

JOIN products p
    ON oi.product_id = p.product_id

JOIN orders o
    ON oi.order_id = o.order_id

WHERE {date_filter}

GROUP BY category
ORDER BY item_revenue DESC;
"""

category_data = load_data(category_query)
top_categories = category_data.head(10)

if not category_data.empty:
    col1, col2 = st.columns(2)

    with col1:
        revenue_fig = px.bar(
            top_categories.sort_values("item_revenue"),
            x="item_revenue",
            y="category",
            orientation="h",
            title="Top 10 Categories by Item Revenue",
            labels={
                "item_revenue": "Item Revenue (R$)",
                "category": "Product Category"
            },
            text_auto=".2s"
        )

        style_chart(revenue_fig, height=450)
        display_chart(revenue_fig)

    with col2:
        volume_fig = px.bar(
            top_categories.sort_values("order_items"),
            x="order_items",
            y="category",
            orientation="h",
            title="Top 10 Categories by Order-Item Volume",
            labels={
                "order_items": "Order-Item Records",
                "category": "Product Category"
            },
            text_auto=True
        )

        style_chart(volume_fig, height=450)
        display_chart(volume_fig)

    st.markdown("**Category Revenue Details**")

    st.dataframe(
        category_data[
            ["category", "order_items", "unique_orders", "item_revenue"]
        ].head(15),
        width="stretch",
        hide_index=True,
        column_config={
            "category": "Product Category",
            "order_items": "Order-Item Records",
            "unique_orders": "Unique Orders",
            "item_revenue": st.column_config.NumberColumn(
                "Item Revenue (R$)",
                format="R$ %.2f"
            )
        }
    )

else:
    st.info("No product category data is available for this period.")

st.caption(
    "Revenue represents the sum of order-item prices, excluding freight. "
    "Order-item records are not necessarily physical unit quantities."
)


# ==================================================
# CUSTOMER PURCHASING BEHAVIOUR
# ==================================================

st.divider()
st.subheader("Customer Purchasing Behaviour")

st.markdown(
    '<p class="section-description">'
    'Understand customer activity and the balance between '
    'one-time and repeat purchasing.'
    '</p>',
    unsafe_allow_html=True
)

customer_query = f"""
WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS order_count

    FROM customers c

    JOIN orders o
        ON c.customer_id = o.customer_id

    WHERE {date_filter}

    GROUP BY c.customer_unique_id
)

SELECT
    COUNT(*) AS unique_customers,

    SUM(CASE
        WHEN order_count = 1 THEN 1
        ELSE 0
    END) AS one_time_customers,

    SUM(CASE
        WHEN order_count > 1 THEN 1
        ELSE 0
    END) AS repeat_customers,

    ROUND(AVG(order_count), 2) AS average_orders_per_customer

FROM customer_orders;
"""

customer_metrics = load_data(customer_query).iloc[0]

unique_customers = customer_metrics["unique_customers"]
one_time_customers = customer_metrics["one_time_customers"]
repeat_customers = customer_metrics["repeat_customers"]

repeat_percentage = (
    repeat_customers / unique_customers * 100
    if unique_customers else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Unique Customers",
    f"{unique_customers:,.0f}"
)

col2.metric(
    "One-Time Customers",
    f"{one_time_customers:,.0f}"
)

col3.metric(
    "Repeat Customers",
    f"{repeat_customers:,.0f}"
)

col4.metric(
    "Repeat Customer Rate",
    f"{repeat_percentage:.2f}%"
)

customer_segments = pd.DataFrame({
    "Customer Type": ["One-Time", "Repeat"],
    "Customers": [
        one_time_customers,
        repeat_customers
    ]
})

if unique_customers > 0:
    customer_fig = px.pie(
        customer_segments,
        names="Customer Type",
        values="Customers",
        title="One-Time vs Repeat Customers",
        hole=0.5
    )

    customer_fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    style_chart(customer_fig, height=390)
    display_chart(customer_fig)

else:
    st.info("No customer data is available for this period.")

st.caption(
    "Repeat purchasing is measured within the selected purchase-date "
    "period. It does not represent long-term customer retention."
)


# ==================================================
# CUSTOMER GEOGRAPHIC DISTRIBUTION
# ==================================================

st.divider()
st.subheader("Customer Geographic Distribution")

st.markdown(
    '<p class="section-description">'
    'Explore customer concentration and recorded payment value '
    'across Brazilian states.'
    '</p>',
    unsafe_allow_html=True
)

state_query = f"""
SELECT
    c.customer_state AS state,

    COUNT(DISTINCT c.customer_unique_id) AS unique_customers,

    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(p.payment_value), 2) AS payment_value

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

LEFT JOIN (
    SELECT
        order_id,
        SUM(payment_value) AS payment_value

    FROM order_payments

    GROUP BY order_id
) p
    ON o.order_id = p.order_id

WHERE {date_filter}

GROUP BY c.customer_state
ORDER BY payment_value DESC;
"""

state_data = load_data(state_query)
top_states = state_data.head(10)

if not state_data.empty:
    col1, col2 = st.columns(2)

    with col1:
        state_fig = px.bar(
            top_states.sort_values("payment_value"),
            x="payment_value",
            y="state",
            orientation="h",
            title="Top 10 States by Payment Value",
            labels={
                "payment_value": "Payment Value (R$)",
                "state": "Customer State"
            },
            text_auto=".2s"
        )

        style_chart(state_fig, height=450)
        display_chart(state_fig)

    with col2:
        customer_state_fig = px.bar(
            top_states.sort_values("unique_customers"),
            x="unique_customers",
            y="state",
            orientation="h",
            title="Top 10 States by Unique Customers",
            labels={
                "unique_customers": "Unique Customers",
                "state": "Customer State"
            },
            text_auto=True
        )

        style_chart(customer_state_fig, height=450)
        display_chart(customer_state_fig)

    st.markdown("**State-Level Customer Details**")

    st.dataframe(
        state_data,
        width="stretch",
        hide_index=True,
        column_config={
            "state": "State",
            "unique_customers": "Unique Customers",
            "total_orders": "Total Orders",
            "payment_value": st.column_config.NumberColumn(
                "Payment Value (R$)",
                format="R$ %.2f"
            )
        }
    )

else:
    st.info("No geographic data is available for this period.")

st.caption(
    "Payment value is attributed to the state of the customer "
    "who placed the order."
)


# ==================================================
# PAYMENT BEHAVIOUR
# ==================================================

st.divider()
st.subheader("Payment Behaviour")

st.markdown(
    '<p class="section-description">'
    'Analyse payment preferences, transaction volume and '
    'the contribution of different payment methods.'
    '</p>',
    unsafe_allow_html=True
)

payment_query = f"""
SELECT
    p.payment_type,

    COUNT(*) AS transaction_count,

    COUNT(DISTINCT p.order_id) AS unique_orders,

    ROUND(SUM(p.payment_value), 2) AS total_payment,

    ROUND(AVG(p.payment_value), 2) AS average_payment,

    ROUND(AVG(p.payment_installments), 2) AS average_installments

FROM order_payments p

JOIN orders o
    ON p.order_id = o.order_id

WHERE {date_filter}

GROUP BY p.payment_type
ORDER BY total_payment DESC;
"""

payment_data = load_data(payment_query)

if not payment_data.empty:
    col1, col2 = st.columns(2)

    with col1:
        payment_fig = px.pie(
            payment_data,
            names="payment_type",
            values="total_payment",
            title="Payment Value Distribution",
            hole=0.5
        )

        payment_fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        style_chart(payment_fig, height=420)
        display_chart(payment_fig)

    with col2:
        payment_bar = px.bar(
            payment_data,
            x="payment_type",
            y="total_payment",
            title="Payment Value by Method",
            labels={
                "payment_type": "Payment Method",
                "total_payment": "Payment Value (R$)"
            },
            text_auto=".2s"
        )

        style_chart(payment_bar, height=420)
        display_chart(payment_bar)

    st.markdown("**Payment Method Details**")

    st.dataframe(
        payment_data,
        width="stretch",
        hide_index=True,
        column_config={
            "payment_type": "Payment Method",
            "transaction_count": "Transactions",
            "unique_orders": "Unique Orders",
            "total_payment": st.column_config.NumberColumn(
                "Total Payment (R$)",
                format="R$ %.2f"
            ),
            "average_payment": st.column_config.NumberColumn(
                "Average Payment (R$)",
                format="R$ %.2f"
            ),
            "average_installments": st.column_config.NumberColumn(
                "Average Installments",
                format="%.2f"
            )
        }
    )

else:
    st.info("No payment data is available for this period.")

st.caption(
    "Transaction count represents payment records, not unique orders. "
    "An order may contain multiple payment records."
)


# ==================================================
# DELIVERY PERFORMANCE & CUSTOMER SATISFACTION
# ==================================================

st.divider()
st.subheader("Delivery Performance & Customer Satisfaction")

st.markdown(
    '<p class="section-description">'
    'Examine the relationship between delivery timing '
    'and customer review scores.'
    '</p>',
    unsafe_allow_html=True
)

delivery_query = f"""
WITH delivery_data AS (
    SELECT
        r.review_id,
        r.review_score,

        CAST(
            julianday(date(o.order_delivered_customer_date)) -
            julianday(date(o.order_estimated_delivery_date))
            AS INTEGER
        ) AS delay_days

    FROM orders o

    JOIN order_reviews r
        ON o.order_id = r.order_id

    WHERE o.order_status = 'delivered'
      AND o.flag_timestamp_chronology = 0
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
      AND {date_filter}
),

classified AS (
    SELECT
        review_id,
        review_score,

        CASE
            WHEN delay_days < 0 THEN 'Early'
            WHEN delay_days = 0 THEN 'On Time'
            ELSE 'Late'
        END AS delivery_performance

    FROM delivery_data
)

SELECT
    delivery_performance,

    COUNT(*) AS review_count,

    ROUND(AVG(review_score), 2) AS average_review_score,

    SUM(CASE
        WHEN review_score <= 2 THEN 1
        ELSE 0
    END) AS low_rating_count,

    ROUND(
        100.0 * SUM(CASE
            WHEN review_score <= 2 THEN 1
            ELSE 0
        END) / COUNT(*),
        2
    ) AS low_rating_percentage

FROM classified

GROUP BY delivery_performance

ORDER BY
    CASE delivery_performance
        WHEN 'Early' THEN 1
        WHEN 'On Time' THEN 2
        WHEN 'Late' THEN 3
    END;
"""

delivery_data = load_data(delivery_query)

if not delivery_data.empty:
    col1, col2 = st.columns(2)

    with col1:
        score_fig = px.bar(
            delivery_data,
            x="delivery_performance",
            y="average_review_score",
            color="delivery_performance",
            title="Average Review Score",
            labels={
                "delivery_performance": "Delivery Performance",
                "average_review_score": "Average Review Score"
            },
            text_auto=True
        )

        score_fig.update_layout(showlegend=False)
        score_fig.update_yaxes(range=[0, 5])

        style_chart(score_fig, height=420)
        display_chart(score_fig)

    with col2:
        low_rating_fig = px.bar(
            delivery_data,
            x="delivery_performance",
            y="low_rating_percentage",
            color="delivery_performance",
            title="Percentage of Low Ratings",
            labels={
                "delivery_performance": "Delivery Performance",
                "low_rating_percentage": "Low Ratings (%)"
            },
            text_auto=".2f"
        )

        low_rating_fig.update_layout(showlegend=False)
        low_rating_fig.update_yaxes(ticksuffix="%")

        style_chart(low_rating_fig, height=420)
        display_chart(low_rating_fig)

    st.markdown("**Delivery & Review Details**")

    st.dataframe(
        delivery_data,
        width="stretch",
        hide_index=True,
        column_config={
            "delivery_performance": "Delivery Performance",
            "review_count": "Review Count",
            "average_review_score": st.column_config.NumberColumn(
                "Average Review Score",
                format="%.2f"
            ),
            "low_rating_count": "Low Rating Count",
            "low_rating_percentage": st.column_config.NumberColumn(
                "Low Ratings (%)",
                format="%.2f%%"
            )
        }
    )

else:
    st.info("No delivery and review data is available for this period.")

st.caption(
    "Low ratings are reviews with scores of 1 or 2. "
    "The results show an association between delivery performance "
    "and customer satisfaction, not proof of causation."
)


# ==================================================
# BUSINESS INSIGHTS & RECOMMENDATIONS
# ==================================================

st.divider()
st.header("Business Insights & Recommendations")

st.markdown(
    '<p class="section-description">'
    'Key findings from the selected analysis period, '
    'along with potential business actions.'
    '</p>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# 1. PRODUCT CATEGORY INSIGHT
# --------------------------------------------------

st.subheader("1. Product Category Performance")

if not category_data.empty:
    top_category = category_data.iloc[0]
    total_category_revenue = category_data["item_revenue"].sum()

    category_share = (
        top_category["item_revenue"] / total_category_revenue * 100
        if total_category_revenue > 0 else 0
    )

    st.markdown(
        f"**Finding:** {top_category['category'].replace('_', ' ').title()} "
        f"is the highest-revenue category, generating "
        f"R$ {top_category['item_revenue']:,.2f} in item revenue "
        f"({category_share:.2f}% of the category revenue)."
    )

    st.markdown(
        "**Recommendation:** Monitor leading categories and evaluate "
        "opportunities to improve product availability, pricing "
        "and cross-selling."
    )

else:
    st.write("No product category data is available for this period.")


st.divider()


# --------------------------------------------------
# 2. PAYMENT BEHAVIOUR INSIGHT
# --------------------------------------------------

st.subheader("2. Customer Payment Preferences")

if not payment_data.empty:
    top_payment = payment_data.iloc[0]
    total_payment_value = payment_data["total_payment"].sum()

    payment_share = (
        top_payment["total_payment"] / total_payment_value * 100
        if total_payment_value > 0 else 0
    )

    st.markdown(
        f"**Finding:** {top_payment['payment_type'].replace('_', ' ').title()} "
        f"is the leading payment method, accounting for "
        f"{payment_share:.2f}% of recorded payment value."
    )

    st.markdown(
        "**Recommendation:** Maintain a smooth checkout experience "
        "for the most-used payment methods while monitoring "
        "alternative payment options."
    )

else:
    st.write("No payment data is available for this period.")


st.divider()


# --------------------------------------------------
# 3. GEOGRAPHIC PERFORMANCE INSIGHT
# --------------------------------------------------

st.subheader("3. Geographic Revenue Concentration")

if not state_data.empty:
    top_state = state_data.iloc[0]
    total_state_payment = state_data["payment_value"].sum()

    state_share = (
        top_state["payment_value"] / total_state_payment * 100
        if total_state_payment > 0 else 0
    )

    st.markdown(
        f"**Finding:** {top_state['state']} is the highest-payment "
        f"customer state, contributing R$ "
        f"{top_state['payment_value']:,.2f}, or "
        f"{state_share:.2f}% of recorded payment value."
    )

    st.markdown(
        "**Recommendation:** Prioritise delivery reliability and "
        "customer experience in high-revenue states while exploring "
        "growth opportunities in less-represented regions."
    )

else:
    st.write("No geographic data is available for this period.")


st.divider()


# --------------------------------------------------
# 4. CUSTOMER PURCHASING INSIGHT
# --------------------------------------------------

st.subheader("4. Customer Purchasing Behaviour")

st.markdown(
    f"**Finding:** {repeat_percentage:.2f}% of customers made more "
    f"than one purchase within the selected period. "
    f"There were {repeat_customers:,.0f} repeat customers out of "
    f"{unique_customers:,.0f} unique customers."
)

st.markdown(
    "**Recommendation:** Evaluate customer retention initiatives "
    "such as personalised offers, relevant product recommendations "
    "and post-purchase engagement."
)


st.divider()


# --------------------------------------------------
# 5. DELIVERY AND CUSTOMER SATISFACTION INSIGHT
# --------------------------------------------------

st.subheader("5. Delivery Performance & Customer Satisfaction")

if not delivery_data.empty:
    late_data = delivery_data[
        delivery_data["delivery_performance"] == "Late"
    ]

    early_data = delivery_data[
        delivery_data["delivery_performance"] == "Early"
    ]

    if not late_data.empty and not early_data.empty:
        late_score = late_data.iloc[0]["average_review_score"]
        early_score = early_data.iloc[0]["average_review_score"]

        late_low_rating = late_data.iloc[0]["low_rating_percentage"]
        early_low_rating = early_data.iloc[0]["low_rating_percentage"]

        st.markdown(
            f"**Finding:** Late deliveries received an average review "
            f"score of {late_score:.2f}/5, compared with "
            f"{early_score:.2f}/5 for early deliveries."
        )

        st.markdown(
            f"Low ratings accounted for {late_low_rating:.2f}% "
            f"of late-delivery reviews, compared with "
            f"{early_low_rating:.2f}% of early-delivery reviews."
        )

        st.markdown(
            "**Recommendation:** Improve delivery-time estimation, "
            "monitor delayed shipments and strengthen communication "
            "with customers when deliveries are delayed."
        )

        st.caption(
            "These results indicate an association between delivery "
            "performance and customer satisfaction, not proof of causation."
        )

    else:
        st.write(
            "There are insufficient early- and late-delivery review "
            "groups in this selected period for a comparison."
        )

else:
    st.write("No delivery and review data is available for this period.")


st.divider()

st.caption(
    "Business recommendations are analytical suggestions based on "
    "the observed dataset. They should be validated against additional "
    "operational and business information before implementation."
)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "E-commerce Sales & Customer Analytics | "
    "Python • SQL • SQLite • Streamlit • Plotly"
)
