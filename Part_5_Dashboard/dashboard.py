import streamlit as st
import pandas as pd
import requests
import plotly.graph_objects as go
import datetime
import json
import math

# 1. Setup the Premium Page Layout
st.set_page_config(page_title="D2C Customer Intelligence", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
    .big-font { font-size:24px !important; font-weight: bold; color: #00F0FF; }
    .risk-high { color: #FF4B4B; font-weight: bold; }
    .risk-safe { color: #00FF00; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

st.title("🎮 Customer Intelligence & Retention Engine")
st.markdown("---")

# 2. Connect to the Databases (Local Data Folder)
@st.cache_data
def load_databases():
    try:
        db = pd.read_csv("data/real_customer_database.csv")
    except:
        db = None
        
    try:
        orders = pd.read_csv("data/orders.csv")
        date_col = [c for c in orders.columns if 'date' in c.lower()][0]
        orders[date_col] = pd.to_datetime(orders[date_col])
    except:
        orders = None
        
    try:
        web = pd.read_csv("data/web_events_snapshot.csv")
        date_col = [c for c in web.columns if 'date' in c.lower() or 'time' in c.lower()][0]
        web[date_col] = pd.to_datetime(web[date_col])
    except:
        web = None
        
    try:
        support = pd.read_csv("data/support_tickets.csv")
        date_col = [c for c in support.columns if 'date' in c.lower()][0]
        support[date_col] = pd.to_datetime(support[date_col])
    except:
        support = None
        
    try:
        interventions = pd.read_csv("data/intervention_history.csv")
        date_col = [c for c in interventions.columns if 'date' in c.lower()][0]
        interventions[date_col] = pd.to_datetime(interventions[date_col])
    except:
        interventions = None
        
    return db, orders, web, support, interventions

db, orders_db, web_db, support_db, interventions_db = load_databases()

# 3. The Control Panel
st.markdown('<p class="big-font">1. Locate Customer</p>', unsafe_allow_html=True)
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    search_id = st.text_input("🔍 Enter Customer ID", placeholder="e.g. CUST00004")
with col2:
    st.info("🔒 AI Snapshot: Locked to Sept 30, 2025")
with col3:
    history_limit = st.date_input("📅 View History Up To:", datetime.date(2025, 9, 30))

st.markdown("---")

# 4. The 360-Degree AI Summary Engine
def get_persona(payload, risk):
    risk_pct = round(risk * 100, 1)
    
    rec = payload.get('recency_days', 0)
    freq = payload.get('frequency_180d', 0)
    mon = payload.get('monetary_180d', 0)
    tick = payload.get('ticket_count_90d', 0)
    sessions = payload.get('sessions_30d', 0)
    abandoned = payload.get('abandoned_carts_30d', 0)
    
    # 1. The Ghost (Lost Cause)
    if risk >= 0.85:
        role = "👻 The Ghost (Unrecoverable)"
        strategy = "Halt marketing spend. Do not intervene."
        summary = f"At {risk_pct}% churn risk, this customer is unrecoverable. They have been entirely inactive for {rec} days, spent only ${mon:.2f} recently, and had {sessions} web sessions in the last month. Retention budget will result in negative ROI."
        return role, strategy, summary
    
    # 2. At-Risk (Friction Driven)
    elif tick >= 1 and risk >= 0.50:
        role = "⚠️ At-Risk (High Friction)"
        strategy = "Escalate immediately to VIP human support."
        summary = f"This customer is at {risk_pct}% risk due to high friction. Despite {freq} past orders and {sessions} recent web visits, they have {tick} open/negative support tickets driving them away. Immediate human intervention required."
        return role, strategy, summary

    # 3. The Window Shopper (High Web, Low Buy)
    elif sessions > 3 and freq < 2 and risk >= 0.50:
        role = "🛒 The Window Shopper"
        strategy = "Deploy targeted cart-abandonment or browsing discounts."
        summary = f"With a {risk_pct}% risk, this customer is browsing but not buying. They had {sessions} web sessions and {abandoned} abandoned carts recently, but only {freq} actual orders. Deploy an immediate conversion incentive."
        return role, strategy, summary

    # 4. The Camper (Dormancy Driven)
    elif rec > 45 and risk >= 0.50:
        role = "🏕️ The Camper (Dormant)"
        strategy = "Deploy heavy win-back discount immediately."
        summary = f"With a {risk_pct}% churn risk, dormancy is the primary factor. It has been {rec} days since their last purchase. Because they have a history of {freq} orders, a targeted win-back email is highly recommended."
        return role, strategy, summary

    # 5. The Rusher (High Value VIP)
    elif freq >= 5 and mon >= 1000:
        role = "🚀 The Rusher (VIP)"
        strategy = "Reward with early access drops! Do not discount."
        summary = f"This is a low-risk ({risk_pct}%), ultra-high-value customer. They have placed {freq} orders totaling ${mon:.2f}. They remain highly engaged with {sessions} recent web sessions. Retain them through exclusive VIP perks."
        return role, strategy, summary

    # 6. The Support (Average, Consistent)
    else:
        role = "🛡️ The Support (Consistent)"
        strategy = "Offer 'Buy 2 Get 1' loyalty perks."
        summary = f"This customer sits at a stable {risk_pct}% risk. They are a reliable baseline buyer with {freq} recent orders and normal web activity ({sessions} sessions). Standard automated loyalty campaigns are sufficient."
        return role, strategy, summary

# 5. The Core Engine
if st.button("Generate Customer Profile", type="primary", use_container_width=True):
    if not search_id:
        st.warning("Please enter a Customer ID to begin.")
    elif db is None:
        st.error("❌ 'real_customer_database.csv' is missing.")
    else:
        customer_row = db[db['customer_id'] == search_id].copy()
        
        if customer_row.empty:
            st.error(f"Customer ID '{search_id}' not found in the AI database.")
        else:
            # --- BULLETPROOF API SANITIZATION ---
            cat_cols = ['city_tier', 'age_group', 'acquisition_channel', 'loyalty_tier', 'preferred_category', 'skin_type', 'marketing_consent']
            
            for col in cat_cols:
                if col in customer_row.columns:
                    customer_row[col] = customer_row[col].fillna("Unknown")
            
            customer_row = customer_row.fillna(0)
            raw_data = json.loads(customer_row.iloc[0].to_json())
            payload = {k: v for k, v in raw_data.items() if k != 'customer_id'}
            # ------------------------------------
            
            try:
                response = requests.post("http://127.0.0.1:8000/predict", json=payload)
                response.raise_for_status() 
                api_result = response.json()
                
                risk_score = api_result["churn_probability"]
                prediction = "Yes (High Risk)" if api_result["predicted_class"] == 1 else "No (Safe)"
                
                role, strategy, summary = get_persona(payload, risk_score)
                
                # PART B: UI DASHBOARD
                st.markdown('<p class="big-font">2. AI Assessment & Persona</p>', unsafe_allow_html=True)
                
                profile_col, radar_col = st.columns([1.2, 1])
                
                with profile_col:
                    st.header(role)
                    if risk_score > 0.5:
                        st.markdown(f"**Risk Level:** <span class='risk-high'>{prediction}</span>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"**Risk Level:** <span class='risk-safe'>{prediction}</span>", unsafe_allow_html=True)
                    
                    color = "inverse" if risk_score > 0.5 else "normal"
                    st.metric("Churn Probability", f"{risk_score * 100:.1f}%", delta="Confidence", delta_color=color)
                    
                    st.success(f"**Action Plan:** {strategy}")
                    st.info(f"**AI Reasoning:** {summary}")
                    
                    st.markdown("### 📊 Snapshot Stats (Sept 30)")
                    c1, c2, c3 = st.columns(3)
                    c1.metric("180d Spend", f"${payload.get('monetary_180d', 0):.2f}")
                    c2.metric("Orders", f"{payload.get('frequency_180d', 0)}")
                    c3.metric("Days Inactive", f"{payload.get('recency_days', 0)}")
                    
                with radar_col:
                    recency = payload.get('recency_days', 0)
                    frequency = payload.get('frequency_180d', 0)
                    monetary = payload.get('monetary_180d', 0)
                    tickets = payload.get('ticket_count_90d', 0)
                    
                    eng_score = max(0, 100 - recency)      
                    loyalty_score = min(100, frequency * 15)
                    spend_score = min(100, (monetary / 3000) * 100)
                    friction_score = min(100, tickets * 25) 
                    
                    categories = ['Engagement', 'Loyalty', 'Spend Velocity', 'Friction', 'Engagement']
                    values = [eng_score, loyalty_score, spend_score, friction_score, eng_score]
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatterpolar(
                        r=values, theta=categories, fill='toself',
                        line_color='#00F0FF', fillcolor='rgba(0, 240, 255, 0.2)', hoverinfo='skip' 
                    ))
                    fig.update_layout(
                        polar=dict(radialaxis=dict(visible=False, range=[0, 100])), 
                        showlegend=False, margin=dict(t=20, b=20), dragmode=False 
                    )
                    st.plotly_chart(fig, use_container_width=True, config={'staticPlot': True, 'displayModeBar': False})

                st.markdown("---")
                
                # PART C: THE 360-DEGREE TABBED VIEW
                st.markdown('<p class="big-font">3. Historical 360° View</p>', unsafe_allow_html=True)
                st.write(f"Filtered up to: **{history_limit}**")
                
                tab1, tab2, tab3, tab4 = st.tabs(["🛒 Orders", "🌐 Web Traffic", "🎧 Support Tickets", "📢 Interventions"])
                
                def display_tab_data(df, search_id, limit_date, name):
                    if df is not None:
                        date_col = [c for c in df.columns if 'date' in c.lower() or 'time' in c.lower()][0]
                        filtered_df = df[(df['customer_id'] == search_id) & (df[date_col].dt.date <= limit_date)]
                        if not filtered_df.empty:
                            st.dataframe(filtered_df.sort_values(by=date_col, ascending=False), use_container_width=True, hide_index=True)
                        else:
                            st.info(f"No {name} found for this customer before {limit_date}.")
                    else:
                        st.warning(f"Could not load data for {name}.")

                with tab1:
                    display_tab_data(orders_db, search_id, history_limit, "Orders")
                with tab2:
                    display_tab_data(web_db, search_id, history_limit, "Web Traffic")
                with tab3:
                    display_tab_data(support_db, search_id, history_limit, "Support Tickets")
                with tab4:
                    display_tab_data(interventions_db, search_id, history_limit, "Interventions")

            except requests.exceptions.ConnectionError:
                st.error("❌ Could not connect to the API. Make sure FastAPI is running on Port 8000 in your other terminal!")
            except Exception as e:
                st.error(f"❌ An error occurred: {e}")