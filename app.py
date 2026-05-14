import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
import requests
import json
import matplotlib.pyplot as plt
import seaborn as sns

# Page Configuration
st.set_page_config(
    page_title="PhonePe Pulse | Insights & Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Compact & Premium UI
st.html("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
/* Ultra-Modern Futuristic Base */
.stApp {
    background: #020617 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: #e2e8f0 !important;
    overflow-x: hidden;
}

/* Moving Aurora Background */
.stApp::before {
    content: "";
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    background: 
        radial-gradient(circle at 20% 30%, rgba(99, 102, 241, 0.15) 0%, transparent 40%),
        radial-gradient(circle at 80% 70%, rgba(168, 85, 247, 0.15) 0%, transparent 40%),
        radial-gradient(circle at 50% 50%, rgba(236, 72, 153, 0.08) 0%, transparent 50%);
    filter: blur(100px);
    z-index: -1;
    animation: aurora 20s infinite alternate ease-in-out;
}

@keyframes aurora {
    0% { transform: translate(0, 0) scale(1); }
    50% { transform: translate(-5%, 5%) scale(1.1); }
    100% { transform: translate(5%, -5%) scale(1); }
}

/* Shimmering Text Effect */
h1, .hero-title {
    background: linear-gradient(to right, #fff 20%, #818cf8 40%, #c084fc 60%, #fff 80%);
    background-size: 200% auto;
    color: #000;
    background-clip: text;
    text-fill-color: transparent;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shine 5s linear infinite;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 800 !important;
    letter-spacing: -2px !important;
    text-shadow: 0 0 30px rgba(255,255,255,0.1);
}

@keyframes shine {
    to { background-position: 200% center; }
}

/* Floating Mesh Hero */
.hero-container {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(168, 85, 247, 0.15)),
                url('https://images.unsplash.com/photo-1639762681485-074b7f938ba0?q=80&w=2832&auto=format&fit=crop');
    background-size: cover; background-position: center; border-radius: 40px; padding: 60px 40px; margin-bottom: 40px;
    border: 1px solid rgba(255, 255, 255, 0.08); position: relative; overflow: hidden;
    box-shadow: 0 40px 80px -20px rgba(0, 0, 0, 0.6);
}

.hero-container::before {
    content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.1) 0%, transparent 70%);
    animation: rotate 25s linear infinite;
}

@keyframes rotate { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

/* Ultra-Glass Modules */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.01) !important;
    backdrop-filter: blur(30px) saturate(200%) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 32px !important;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1) !important;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3) !important;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-8px) !important;
    border-color: rgba(129, 140, 248, 0.4) !important;
    background: rgba(255, 255, 255, 0.03) !important;
    box-shadow: 0 40px 80px rgba(99, 102, 241, 0.15) !important;
}

/* Modern Pill Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px !important;
    background-color: rgba(255, 255, 255, 0.04) !important;
    padding: 6px !important;
    border-radius: 24px !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    width: 100% !important;
    display: flex !important;
}

.stTabs [data-baseweb="tab"] {
    background-color: transparent !important;
    border: none !important;
    color: #94a3b8 !important;
    padding: 10px 20px !important;
    border-radius: 18px !important;
    transition: all 0.3s ease !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600 !important;
    flex-grow: 1 !important;
    text-align: center !important;
    font-size: 0.95rem !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
    color: white !important;
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.4) !important;
}

.stTabs [data-baseweb="tab-highlight"], [data-testid="stTabHighlight"] { display: none !important; }

/* Metrics Styling */
.metric-card {
    padding: 24px;
    border-radius: 24px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.05);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.metric-card::after {
    content: '';
    position: absolute;
    top: 0; left: -100%;
    width: 100%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.05), transparent);
    transition: 0.5s;
}

.metric-card:hover::after {
    left: 100%;
}

.metric-card:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(99, 102, 241, 0.6);
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0 30px 60px rgba(0, 0, 0, 0.5), 0 0 20px rgba(99, 102, 241, 0.2);
}

/* Global Artifact Purge */
.st-emotion-cache-1vq4p9l:empty, .st-emotion-cache-16p649q:empty, 
div[data-testid="stMarkdownContainer"] p:empty { 
    display: none !important; 
}

/* Glow Decoration */
.glow-spot {
    position: absolute;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.1) 0%, transparent 70%);
    border-radius: 50%;
    pointer-events: none;
    z-index: 0;
}

/* Status Dot Pulse */
.status-dot {
    height: 10px; width: 10px; background-color: #10b981; border-radius: 50%;
    display: inline-block; margin-right: 10px;
    box-shadow: 0 0 15px #10b981;
    animation: dot-pulse 2s infinite;
}

@keyframes dot-pulse { 0% { transform: scale(0.9); opacity: 0.5; } 50% { transform: scale(1.1); opacity: 1; } 100% { transform: scale(0.9); opacity: 0.5; } }

/* Hide Scrollbars */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(0,0,0,0.1); }
::-webkit-scrollbar-thumb { background: rgba(99, 102, 241, 0.2); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(99, 102, 241, 0.4); }

#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent !important; }

/* Custom Sidebar */
[data-testid="stSidebar"] {
    background-color: #020617 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
}

.sidebar-logo-pulse {
    padding: 20px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    margin-bottom: 30px;
    animation: logo-glow 3s ease-in-out infinite alternate;
}

@keyframes logo-glow {
    from { text-shadow: 0 0 5px rgba(99, 102, 241, 0.2); }
    to { text-shadow: 0 0 20px rgba(99, 102, 241, 0.6); }
}
/* Vertical Centering for Columns */
[data-testid="stHorizontalBlock"] {
    align-items: center !important;
}

/* Geo Spotlight Card */
.geo-spotlight {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(168, 85, 247, 0.05)) !important;
    border: 1px solid rgba(99, 102, 241, 0.2) !important;
    border-radius: 24px !important;
    padding: 20px !important;
    margin-bottom: 20px !important;
}

.geo-tag {
    background: rgba(99, 102, 241, 0.1);
    color: #818cf8;
    padding: 4px 12px;
    border-radius: 100px;
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    border: 1px solid rgba(99, 102, 241, 0.2);
}

.map-container-glow {
    position: relative;
    border-radius: 32px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 0 40px rgba(99, 102, 241, 0.1);
}

.map-container-glow::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    pointer-events: none;
    border-radius: 32px;
    box-shadow: inset 0 0 60px rgba(0, 0, 0, 0.5);
}
</style>

""")

# Database Connection
def get_connection():
    return sqlite3.connect("phonepe_insights.db")

# Helper to format state names for Map & Display
def format_state_name(name):
    # Mapping to exactly match the GeoJSON ST_NM properties
    mapping = {
        "andaman-&-nicobar-islands": "Andaman & Nicobar Island",
        "andhra-pradesh": "Andhra Pradesh",
        "arunachal-pradesh": "Arunachal Pradesh",
        "assam": "Assam",
        "bihar": "Bihar",
        "chandigarh": "Chandigarh",
        "chhattisgarh": "Chhattisgarh",
        "dadra-&-nagar-haveli-&-daman-&-diu": "Dadra and Nagar Haveli and Daman and Diu",
        "delhi": "Delhi",
        "goa": "Goa",
        "gujarat": "Gujarat",
        "haryana": "Haryana",
        "himachal-pradesh": "Himachal Pradesh",
        "jammu-&-kashmir": "Jammu & Kashmir",
        "jharkhand": "Jharkhand",
        "karnataka": "Karnataka",
        "kerala": "Kerala",
        "ladakh": "Ladakh",
        "lakshadweep": "Lakshadweep",
        "madhya-pradesh": "Madhya Pradesh",
        "maharashtra": "Maharashtra",
        "manipur": "Manipur",
        "meghalaya": "Meghalaya",
        "mizoram": "Mizoram",
        "nagaland": "Nagaland",
        "odisha": "Odisha",
        "puducherry": "Puducherry",
        "punjab": "Punjab",
        "rajasthan": "Rajasthan",
        "sikkim": "Sikkim",
        "tamil-nadu": "Tamil Nadu",
        "telangana": "Telangana",
        "tripura": "Tripura",
        "uttar-pradesh": "Uttar Pradesh",
        "uttarakhand": "Uttarakhand",
        "west-bengal": "West Bengal"
    }
    return mapping.get(name.lower(), name.replace("-", " ").title())

# Custom Plotly Template for Modern Representation
def get_plotly_theme():
    return {
        "layout": go.Layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Plus Jakarta Sans', color='#94a3b8', size=12),
            title={'text': '', 'font': dict(family='Outfit', size=22, color='#ffffff', weight=700)},
            xaxis=dict(
                showgrid=False, color='#64748b', 
                tickfont=dict(size=10), linecolor='rgba(255,255,255,0.05)'
            ),
            yaxis=dict(
                showgrid=True, gridcolor='rgba(255,255,255,0.03)', 
                color='#64748b', tickfont=dict(size=10)
            ),
            colorway=['#6366f1', '#8b5cf6', '#ec4899', '#f43f5e', '#f59e0b', '#10b981'],
            margin=dict(t=20, b=40, l=40, r=40),
            hoverlabel=dict(
                bgcolor='#0f172a', bordercolor='rgba(255,255,255,0.1)',
                font=dict(family='Plus Jakarta Sans', color='#f8fafc', size=13)
            ),
            # Add subtle glow to traces
            clickmode='event+select'
        )
    }


# Load Data Functions
@st.cache_data
def fetch_data(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# Helper to render metric card
def render_metric(label, value, prefix=""):
    with st.container(border=True):
        st.html(f"""
        <div class="metric-card">
            <p style='color:#94a3b8; font-size:0.85rem; margin:0; font-family:Plus Jakarta Sans; font-weight:500; text-transform:uppercase; letter-spacing:1px;'>{label}</p>
            <h2 style='margin:10px 0 0 0; color:white; font-family:Outfit; font-size:2rem; font-weight:700;'>{prefix}{value}</h2>
        </div>
        """)

# Global Undefined Protection & Visual Kill-Switch
st.html("""
<script>
    (function() {
        const artifacts = ['undefined', 'nan', 'null', 'none'];
        
        function scanAndDestroy() {
            // 1. Text Node Purge
            const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false);
            let node;
            while(node = walker.nextNode()) {
                const val = node.nodeValue.trim().toLowerCase();
                if (artifacts.includes(val)) {
                    if (node.parentElement) {
                        // Hide the most immediate relevant parent (like a div or p or header)
                        let target = node.parentElement;
                        // If it's a small wrapper, hide it
                        if (target.textContent.trim().toLowerCase() === val) {
                            target.style.setProperty('display', 'none', 'important');
                        }
                    }
                } else if (artifacts.some(a => val.includes(a))) {
                    node.nodeValue = node.nodeValue.replace(/undefined|nan|null|none/gi, '');
                }
            }

            // 2. Element Level Purge
            document.querySelectorAll('*').forEach(el => {
                if (['SCRIPT', 'STYLE', 'IFRAME'].includes(el.tagName)) return;

                const text = el.textContent.trim().toLowerCase();
                if (artifacts.includes(text) && el.children.length === 0) {
                    el.style.setProperty('display', 'none', 'important');
                }
                
                // Aggressive check for headers or divs that just contain the artifact
                if (artifacts.some(a => text === a)) {
                     el.style.setProperty('display', 'none', 'important');
                }
            });
        }

        const observer = new MutationObserver(scanAndDestroy);
        observer.observe(document.body, { childList: true, subtree: true, characterData: true });
        setInterval(scanAndDestroy, 500);
    })();
</script>
<style>
    /* Absolute suppression via CSS for known artifact containers */
    .st-emotion-cache-1vq4p9l:empty, .st-emotion-cache-16p649q:empty {
        display: none !important;
    }
</style>
""")



# --- Sidebar ---
with st.sidebar:
    st.html("""<div class="sidebar-logo-pulse">
    <h2 style='margin:0; color:white; font-family:Outfit; font-size:1.6rem; letter-spacing:2px;'>PULSE</h2>
    <p style='margin:0; color:rgba(255,255,255,0.8); font-size:0.7rem; font-weight:600; text-transform:uppercase;'>Transaction Insights</p>
    </div>""")

    year = st.selectbox("Year", [2024, 2023, 2022, 2021, 2020, 2019, 2018], index=0)
    quarter = st.selectbox("Quarter", [1, 2, 3, 4], index=0)
    
    states_list = fetch_data("SELECT DISTINCT State FROM map_map ORDER BY State")['State'].tolist()
    state_selection = st.selectbox("Select State", ["All India"] + [format_state_name(s) for s in states_list])
    
    # Reverse mapping for database queries
    if state_selection == "All India":
        selected_state_raw = "All India"
        state_filter = ""
    else:
        # Find the raw state name from the formatted one
        selected_state_raw = [s for s in states_list if format_state_name(s) == state_selection][0]
        state_filter = f"AND State='{selected_state_raw}'"

    st.info("Precision insights at your fingertips.")

# --- Main Content ---
st.html(f"""
<div class="hero-container">
    <div style="position: relative; z-index: 2;">
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 15px;">
            <span class="status-dot"></span>
            <span style="color: rgba(255,255,255,0.7); font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 2px;">Live Intelligence</span>
        </div>
        <div class="hero-title">PhonePe Pulse</div>
        <div class="hero-subtitle" style="max-width: 600px; font-size: 1.1rem; line-height: 1.6; color: rgba(255,255,255,0.85); font-weight: 400;">
            Visualizing the digital economy of India. Insights from <strong>{year} | Q{quarter}</strong> for <strong>{state_selection}</strong>.
        </div>
    </div>
</div>
""")

# Metrics
c1, c2, c3, c4 = st.columns(4)
t_query = f"SELECT SUM(Transaction_Count) as count, SUM(Transaction_Amount) as amount FROM aggregated_transaction WHERE Year={year} AND Quarter={quarter} {state_filter}"
u_query = f"SELECT SUM(Registered_Users) as users, SUM(App_Opens) as opens FROM aggregated_user WHERE Year={year} AND Quarter={quarter} {state_filter}"
t_df = fetch_data(t_query)
u_df = fetch_data(u_query)

# Safe data extraction
t_count = t_df['count'][0] if not t_df.empty and t_df['count'][0] is not None else 0
t_amount = t_df['amount'][0] if not t_df.empty and t_df['amount'][0] is not None else 0
u_users = u_df['users'][0] if not u_df.empty and u_df['users'][0] is not None else 0
u_opens = u_df['opens'][0] if not u_df.empty and u_df['opens'][0] is not None else 0

with c1: render_metric("Transactions", f"{t_count:,.0f}")
with c2: 
    val = f"{t_amount/1e12:,.2f} T" if t_amount >= 1e12 else f"{t_amount/1e7:,.2f} Cr"
    render_metric("Volume", val, "₹")
with c3: render_metric("Users", f"{u_users/1e6:,.2f} M")
with c4: render_metric("App Opens", f"{u_opens/1e6:,.1f} M")

st.write("")
tabs = st.tabs(["🏠 Overview", "🗺️ Geo", "📊 Categories", "📱 Users", "🛡️ Insurance", "🏆 Top", "💡 Insights"])

# 🏠 Overview
with tabs[0]:
    with st.container(border=True):
        st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📈 Transaction Pulse</h3>")

        trend_query = f"SELECT Year, Quarter, SUM(Transaction_Amount) as Total_Amount FROM aggregated_transaction WHERE 1=1 {state_filter} GROUP BY Year, Quarter"
        trend_df = fetch_data(trend_query)
        if not trend_df.empty:
            trend_df['Period'] = trend_df['Year'].astype(str) + " Q" + trend_df['Quarter'].astype(str)
            fig = px.area(trend_df, x='Period', y='Total_Amount', color_discrete_sequence=['#6366f1'])
            fig.update_layout(
                get_plotly_theme()['layout'],
                height=450,
                xaxis=dict(showgrid=False, linecolor='rgba(255,255,255,0.1)'),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', title="Total Volume (₹)"),
                margin=dict(t=20, b=20)
            )
            fig.update_traces(
                fillcolor='rgba(99, 102, 241, 0.15)',
                line=dict(width=4, color='#6366f1'),
                hovertemplate='<b>%{x}</b><br>Volume: ₹%{y:,.0f}<extra></extra>'
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No transaction trend data available for the selected period.")

# 🗺️ Geo
with tabs[1]:
    # Main National Data
    m_query = f"SELECT State, SUM(Amount) as Total_Amount FROM map_map WHERE Year={year} AND Quarter={quarter} GROUP BY State"
    m_df = fetch_data(m_query)
    
    if not m_df.empty:
        m_df['Formatted_State'] = m_df['State'].apply(format_state_name)
        total_vol = m_df['Total_Amount'].sum()
        is_national = (selected_state_raw == "All India")
        
        # --- 1. Unified Geo Header ---
        st.html(f"""
        <div style="background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.05); border-radius: 24px; padding: 25px; margin-bottom: 25px; display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="display: flex; gap: 8px; margin-bottom: 10px;">
                    <span class="geo-tag">Analytics Hub</span>
                    <span class="geo-tag" style="background: rgba(56, 189, 248, 0.1); color: #38bdf8; border-color: rgba(56, 189, 248, 0.2);">Geographic</span>
                </div>
                <h2 style='font-family:Outfit; margin:0; font-size:2.2rem; color: white;'>
                    {state_selection if not is_national else "All India Insights"}
                </h2>
                <p style="color: #64748b; margin-top: 5px; font-size: 0.9rem;">Exploring transaction density across {len(m_df)} regions</p>
            </div>
            <div style="text-align: right; background: rgba(99, 102, 241, 0.05); padding: 15px 25px; border-radius: 20px; border: 1px solid rgba(99, 102, 241, 0.1);">
                <p style="color: #94a3b8; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 5px;">Total Regional Volume</p>
                <h3 style="color: #818cf8; font-family: Outfit; font-size: 1.8rem; margin: 0;">₹{total_vol/1e12:,.2f} T</h3>
            </div>
        </div>
        """)

        # --- 2. KPI Ribbon ---
        kpi_cols = st.columns(4)
        top_state_row = m_df.sort_values('Total_Amount', ascending=False).iloc[0]
        
        with kpi_cols[0]: render_metric("Network Nodes", f"{len(m_df)} States")
        with kpi_cols[1]: render_metric("Market Leader", top_state_row['Formatted_State'])
        with kpi_cols[2]: render_metric("Dominance", f"{(top_state_row['Total_Amount']/total_vol*100):.1f}%")
        with kpi_cols[3]: render_metric("Avg Vol/State", f"₹{m_df['Total_Amount'].mean()/1e10:,.1f} Cr")

        st.write("")
        
        # --- 3. Main Content Grid (List View) ---
        with st.container(border=True):
            if is_national:
                st.html("<div style='margin-bottom: 20px; text-align: center;'><span style='color: #fbbf24; font-weight: 700; font-size: 1.2rem; text-transform: uppercase; letter-spacing: 2px;'>🏆 National Performance Leaderboard</span></div>")
                
                # Show top states in a more expansive layout
                top_states = m_df.sort_values(by='Total_Amount', ascending=False).head(12)
                l_col, r_col = st.columns(2, gap="large")
                
                for i, (_, row) in enumerate(top_states.iterrows()):
                    pct = (row['Total_Amount'] / total_vol * 100)
                    target_col = l_col if i < 6 else r_col
                    rank_color = "#fbbf24" if i == 0 else "#94a3b8"
                    
                    with target_col:
                        st.html(f"""
                        <div style="margin-bottom: 15px; background: rgba(255,255,255,0.02); padding: 18px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.05);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div style="display: flex; align-items: center; gap: 12px;">
                                    <span style="font-family: Outfit; font-weight: 800; color: {rank_color}; font-size: 1.2rem;">{i+1}</span>
                                    <span style="color: white; font-weight: 600; font-family: Outfit; font-size: 1rem;">{row['Formatted_State']}</span>
                                </div>
                                <div style="text-align: right;">
                                    <span style="color: #818cf8; font-weight: 700; font-size: 0.95rem;">₹{row['Total_Amount']/1e10:,.1f} Cr</span>
                                    <p style="margin:0; color:#64748b; font-size:0.75rem;">{pct:.1f}% Share</p>
                                </div>
                            </div>
                            <div style="background: rgba(255,255,255,0.05); height: 4px; border-radius: 10px; margin-top: 12px;">
                                <div style="background: linear-gradient(to right, #6366f1, #a855f7); width: {pct*2}%; max-width: 100%; height: 100%; border-radius: 10px;"></div>
                            </div>
                        </div>
                        """)
            else:
                st.html(f"<div style='margin-bottom: 20px; text-align: center;'><span style='color: #a855f7; font-weight: 700; font-size: 1.2rem; text-transform: uppercase; letter-spacing: 2px;'>🏙️ {state_selection} District Insights</span></div>")
                d_query = f"SELECT District, SUM(Amount) as Amount FROM map_map WHERE Year={year} AND Quarter={quarter} AND State='{selected_state_raw}' GROUP BY District ORDER BY Amount DESC"
                d_df = fetch_data(d_query)
                
                if not d_df.empty:
                    state_vol = d_df['Amount'].sum()
                    l_col, r_col = st.columns(2, gap="large")
                    
                    for i, (_, row) in enumerate(d_df.head(14).iterrows()):
                        d_pct = (row['Amount'] / state_vol * 100)
                        target_col = l_col if i < 7 else r_col
                        
                        with target_col:
                            st.html(f"""
                            <div style="margin-bottom: 15px; background: rgba(168, 85, 247, 0.03); padding: 18px; border-radius: 20px; border: 1px solid rgba(168, 85, 247, 0.08);">
                                <div style="display: flex; justify-content: space-between; align-items: center;">
                                    <span style="color: #e2e8f0; font-weight: 600; font-family: Outfit; font-size: 1rem;">{row['District'].title()}</span>
                                    <span style="color: #a855f7; font-weight: 700; font-size: 0.9rem;">{d_pct:.1f}%</span>
                                </div>
                                <p style="margin: 4px 0 10px 0; color: #94a3b8; font-size: 0.8rem;">₹{row['Amount']/1e7:,.1f} Cr Volume</p>
                                <div style="background: rgba(255,255,255,0.05); height: 4px; border-radius: 10px;">
                                    <div style="background: linear-gradient(to right, #a855f7, #ec4899); width: {d_pct}%; height: 100%; border-radius: 10px;"></div>
                                </div>
                            </div>
                            """)
                else:
                    st.info("District data for this region is currently being synchronized.")

        # --- 4. Deep Analysis Row ---
        st.write("")
        ig1, ig2 = st.columns([1, 1.4], gap="medium")
        
        with ig1:
            with st.container(border=True):
                st.html("<p style='color: #94a3b8; font-weight: 700; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 15px;'>📍 Volume Concentration</p>")
                fig_tree = px.treemap(m_df, path=['Formatted_State'], values='Total_Amount', color='Total_Amount', color_continuous_scale="Viridis")
                fig_tree.update_layout(get_plotly_theme()['layout'], height=280, margin=dict(t=0, b=0, l=0, r=0))
                fig_tree.update_traces(marker=dict(cornerradius=15))
                st.plotly_chart(fig_tree, use_container_width=True)
                
        with ig2:
            with st.container(border=True):
                st.html("<p style='color: #94a3b8; font-weight: 700; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 15px;'>📈 Growth Velocity</p>")
                g_trend_query = f"SELECT Year, Quarter, SUM(Amount) as Amount FROM map_map WHERE 1=1 {state_filter} GROUP BY Year, Quarter"
                g_trend_df = fetch_data(g_trend_query)
                if not g_trend_df.empty:
                    g_trend_df['Period'] = g_trend_df['Year'].astype(str) + " Q" + g_trend_df['Quarter'].astype(str)
                    fig_gt = px.line(g_trend_df, x='Period', y='Amount', markers=True)
                    fig_gt.update_layout(get_plotly_theme()['layout'], height=280, margin=dict(t=10, b=10))
                    fig_gt.update_traces(line=dict(width=3, color='#6366f1'), marker=dict(size=8, color='#fff', line=dict(width=2, color='#6366f1')))
                    st.plotly_chart(fig_gt, use_container_width=True)
    else:
        st.info("Geographic data not available for this period.")



# 📊 Categories
with tabs[2]:
    cat_query = f"SELECT Transaction_Type, SUM(Transaction_Amount) as Amount FROM aggregated_transaction WHERE Year={year} AND Quarter={quarter} {state_filter} GROUP BY Transaction_Type"
    cat_df = fetch_data(cat_query)
    
    if not cat_df.empty:
        # Category Tab Metrics
        total_cat_vol = cat_df['Amount'].sum()
        top_cat = cat_df.sort_values('Amount', ascending=False).iloc[0]['Transaction_Type']
        
        cm1, cm2, cm3 = st.columns(3)
        with cm1: render_metric("Total Volume", f"₹{total_cat_vol/1e7:,.2f} Cr")
        with cm2: render_metric("Top Category", top_cat)
        with cm3: render_metric("Segments", f"{len(cat_df)}")

        st.write("")
        
        col_donut, col_breakdown = st.columns([1.5, 1])
        
        with col_donut:
            with st.container(border=True):
                st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #ec4899, #f43f5e); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📊 Transaction Breakdown</h3>")
                fig_pie = px.pie(cat_df, values='Amount', names='Transaction_Type', hole=0.6)
                fig_pie.update_layout(get_plotly_theme()['layout'])
                fig_pie.update_traces(
                    textposition='inside', textinfo='percent+label',
                    marker=dict(line=dict(color='rgba(2,6,23,1)', width=3)),
                    pull=[0.05] * len(cat_df)
                )
                st.plotly_chart(fig_pie, use_container_width=True)

        with col_breakdown:
            with st.container(border=True):
                st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #8b5cf6, #d946ef); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>💰 Volume Share</h3>")
                if total_cat_vol > 0:
                    for _, row in cat_df.sort_values('Amount', ascending=False).iterrows():
                        pct = (row['Amount'] / total_cat_vol * 100)
                        st.html(f"""
                        <div style="margin-bottom: 18px; padding: 12px; background: rgba(255,255,255,0.02); border-radius: 12px; border: 1px solid rgba(255,255,255,0.05);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <span style="color: white; font-weight: 600; font-family: Outfit; font-size: 0.9rem;">{row['Transaction_Type']}</span>
                                <span style="color: #ec4899; font-weight: 700;">₹{row['Amount']/1e7:,.1f} Cr</span>
                            </div>
                            <div style="background: rgba(255,255,255,0.05); height: 5px; border-radius: 10px; margin-top: 10px;">
                                <div style="background: linear-gradient(to right, #ec4899, #8b5cf6); width: {pct}%; height: 100%; border-radius: 10px;"></div>
                            </div>
                        </div>
                        """)
                else:
                    st.write("Volume breakdown unavailable.")
    else:
        st.info("Category data not available for the selected region and period.")

# 📱 Users
with tabs[3]:
    b_query = f"SELECT Brand, SUM(Brand_Count) as Count, AVG(Brand_Percentage) as Avg_Pct FROM aggregated_user WHERE Year={year} AND Quarter={quarter} AND Brand IS NOT NULL {state_filter} GROUP BY Brand ORDER BY Count DESC"
    b_df = fetch_data(b_query)
    
    if not b_df.empty:
        # User Tab Metrics
        total_devices = b_df['Count'].sum()
        top_brand = b_df.iloc[0]['Brand']
        top_brand_pct = (b_df.iloc[0]['Count'] / total_devices * 100) if total_devices > 0 else 0
        
        um1, um2, um3 = st.columns(3)
        with um1: render_metric("Total Devices", f"{total_devices/1e6:,.2f} M")
        with um2: render_metric("Market Leader", top_brand)
        with um3: render_metric("Leader Share", f"{top_brand_pct:.1f}%")
        
        st.write("")
        
        col_bar, col_list = st.columns([2, 1])
        
        with col_bar:
            with st.container(border=True):
                title_suffix = "Across India" if selected_state_raw == "All India" else f"in {state_selection}"
                st.html(f"<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #22d3ee, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📱 Brand Distribution: {title_suffix}</h3>")
                
                fig_b = px.bar(
                    b_df.head(10), x='Count', y='Brand', orientation='h',
                    color='Count', color_continuous_scale="Viridis",
                    labels={'Count': 'Device Count', 'Brand': 'Manufacturer'}
                )
                fig_b.update_layout(
                    get_plotly_theme()['layout'],
                    height=500,
                    margin=dict(t=10, b=10, l=10, r=10)
                )
                fig_b.update_traces(
                    marker=dict(cornerradius=12),
                    texttemplate='%{x:,.0s}', textposition='outside'
                )
                st.plotly_chart(fig_b, use_container_width=True)

        with col_list:
            with st.container(border=True):
                st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🚀 Market Share</h3>")
                
                for _, row in b_df.head(8).iterrows():
                    pct = (row['Count'] / total_devices * 100) if total_devices > 0 else 0
                    st.html(f"""
                    <div style="margin-bottom: 20px;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                            <span style="color: white; font-weight: 600; font-family: Outfit;">{row['Brand']}</span>
                            <span style="color: #6366f1; font-weight: 700;">{pct:.1f}%</span>
                        </div>
                        <div style="background: rgba(255,255,255,0.05); height: 8px; border-radius: 10px; overflow: hidden;">
                            <div style="background: linear-gradient(to right, #6366f1, #a855f7); width: {pct}%; height: 100%; border-radius: 10px;"></div>
                        </div>
                    </div>
                    """)
                
                st.html(f"""
                <div style="background: rgba(34, 211, 238, 0.05); border-left: 4px solid #22d3ee; padding: 15px; border-radius: 12px; margin-top: 20px;">
                    <p style="color: #22d3ee; font-weight: 700; font-size: 0.8rem; margin-bottom: 5px;">ECOSYSTEM NOTE</p>
                    <p style="color: #94a3b8; font-size: 0.85rem; line-height: 1.4; margin: 0;">Android dominance remains steady at <strong>{top_brand}</strong> leads the hardware race.</p>
                </div>
                """)
    else:
        st.info("Device ecosystem data not available for the selected region and period.")

# 🛡️ Insurance
with tabs[4]:
    if selected_state_raw == "All India":
        i_query = f"SELECT State as Entity, SUM(Amount) as Amount, SUM(Count) as Count FROM map_insurance WHERE Year={year} AND Quarter={quarter} GROUP BY State"
    else:
        i_query = f"SELECT District as Entity, Amount, Count FROM map_insurance WHERE Year={year} AND Quarter={quarter} AND State='{selected_state_raw}'"
    
    i_df = fetch_data(i_query)
    
    if not i_df.empty:
        if selected_state_raw == "All India":
            i_df['Entity'] = i_df['Entity'].apply(format_state_name)
        
        # Insurance Tab Metrics
        total_i_amt = i_df['Amount'].sum()
        total_i_count = i_df['Count'].sum()
        top_i_entity = i_df.sort_values('Amount', ascending=False).iloc[0]['Entity']
        
        im1, im2, im3 = st.columns(3)
        with im1: render_metric("Insurance Volume", f"₹{total_i_amt/1e7:,.2f} Cr")
        with im2: render_metric("Policy Count", f"{total_i_count/1e3:,.1f} K")
        with im3: render_metric("Leading Market", top_i_entity)
        
        st.write("")
        
        col_tree, col_insight = st.columns([2, 1])
        
        with col_tree:
            with st.container(border=True):
                title_suffix = "Across India" if selected_state_raw == "All India" else f"in {state_selection}"
                st.html(f"<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #a855f7, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🛡️ Insurance: {title_suffix}</h3>")
                
                fig_i = px.treemap(
                    i_df, path=['Entity'], values='Amount', color='Amount',
                    color_continuous_scale=["#1e1b4b", "#4338ca", "#6366f1", "#a855f7", "#ec4899"],
                    labels={'Amount': 'Volume (₹)', 'Entity': 'Region'}
                )
                fig_i.update_layout(
                    get_plotly_theme()['layout'],
                    margin=dict(t=10, b=10, l=10, r=10),
                    height=500
                )
                fig_i.update_traces(
                    marker=dict(cornerradius=20, line=dict(color='rgba(2,6,23,0.8)', width=3)),
                    textfont=dict(family="Outfit", size=16, color="white"),
                    hovertemplate='<b>%{label}</b><br>Volume: ₹%{value:,.0f}<extra></extra>'
                )
                st.plotly_chart(fig_i, use_container_width=True)

        with col_insight:
            with st.container(border=True):
                st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #22d3ee, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>💡 Sector Analysis</h3>")
                
                # Show top 8 entities
                if not i_df.empty and total_i_amt > 0:
                    for _, row in i_df.sort_values('Amount', ascending=False).head(8).iterrows():
                        st.html(f"""
                        <div style="background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.05); padding: 15px; border-radius: 16px; margin-bottom: 12px; transition: all 0.3s ease;">
                            <p style="color: #94a3b8; font-size: 0.75rem; margin: 0; text-transform: uppercase; letter-spacing: 1px;">{row['Entity']}</p>
                            <div style="display: flex; justify-content: space-between; align-items: flex-end; margin-top: 5px;">
                                <span style="color: white; font-weight: 700; font-family: Outfit; font-size: 1.2rem;">₹{row['Amount']/1e7:,.2f} Cr</span>
                                <span style="color: #6366f1; font-size: 0.8rem; font-weight: 600;">{row['Count']:,.0f} policies</span>
                            </div>
                        </div>
                        """)
                    
                    max_amt = i_df['Amount'].max() if not i_df.empty else 0
                    st.html(f"""
                    <div style="background: linear-gradient(135deg, rgba(168, 85, 247, 0.1), rgba(236, 72, 153, 0.1)); border: 1px dashed rgba(168, 85, 247, 0.3); padding: 20px; border-radius: 20px; margin-top: 20px;">
                        <p style="color: #d8b4fe; font-weight: 700; font-family: Outfit; margin-bottom: 5px;">PRO INSIGHT</p>
                        <p style="color: #e2e8f0; font-size: 0.85rem; line-height: 1.5; margin: 0;">Market leaders are driving <strong>{(max_amt/total_i_amt*100):.1f}%</strong> of total insurance volume in this view.</p>
                    </div>
                    """)
                else:
                    st.write("Sector analysis data unavailable.")
    else: 
        st.info("No insurance data available for the selected region and period.")

# 🏆 Top
with tabs[5]:
    with st.container(border=True):
        st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #fbbf24, #d97706); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>👑 Market Leaders</h3>")

        rtype = st.segmented_control("Select View", ["Volume", "Users"], default="Volume", label_visibility="collapsed")
        
        if rtype == "Volume":
            r_df = fetch_data(f"SELECT Entity_Name, Amount, Type FROM top_map WHERE Year={year} AND Quarter={quarter} ORDER BY Amount DESC LIMIT 10")
            if not r_df.empty:
                r_df['Entity_Name'] = r_df.apply(lambda x: format_state_name(x['Entity_Name']) if x['Type'] == 'state' else x['Entity_Name'].title(), axis=1)
                fig_r = px.bar(
                    r_df, x='Entity_Name', y='Amount', color='Type',
                    color_discrete_map={'district': '#6366f1', 'state': '#a855f7'},
                    labels={'Entity_Name': 'Region', 'Amount': 'Transaction Volume (₹)'}
                )
            else: fig_r = None
        else:
            r_df = fetch_data(f"SELECT Entity_Name, Registered_Users as Users, Type FROM top_user WHERE Year={year} AND Quarter={quarter} ORDER BY Users DESC LIMIT 10")
            if not r_df.empty:
                r_df['Entity_Name'] = r_df.apply(lambda x: format_state_name(x['Entity_Name']) if x['Type'] == 'state' else x['Entity_Name'].title(), axis=1)
                fig_r = px.bar(
                    r_df, x='Entity_Name', y='Users', color='Type',
                    color_discrete_map={'district': '#6366f1', 'state': '#a855f7'},
                    labels={'Entity_Name': 'Region', 'Users': 'Registered Users'}
                )
            else: fig_r = None
        
        if fig_r:
            fig_r.update_layout(
                get_plotly_theme()['layout'], height=450,
                showlegend=True, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(t=80)
            )
            st.plotly_chart(fig_r, use_container_width=True)
        else:
            st.info("No leaderboard data found.")


# 💡 Insights
with tabs[6]:
    with st.container(border=True):
        st.html("<h3 style='font-family:Outfit; margin-bottom:20px; background: linear-gradient(to right, #34d399, #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>💡 Strategic Insights</h3>")
        
        st.html("""
        <div style="display: flex; gap: 20px; margin-bottom: 30px;">
            <div style="flex: 1; background: rgba(16, 185, 129, 0.05); border: 1px solid rgba(16, 185, 129, 0.1); padding: 20px; border-radius: 20px; border-left: 4px solid #10b981;">
                <p style="color: #34d399; font-weight: 800; margin: 0 0 10px 0; font-family: 'Outfit'; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px;">Market Dynamics</p>
                <p style="color: #e2e8f0; font-size: 0.95rem; line-height: 1.6; margin: 0;"><strong>Tier-2 Dominance:</strong> High adoption rates in non-metro areas indicate a massive shift in India's digital landscape.</p>
            </div>
            <div style="flex: 1; background: rgba(99, 102, 241, 0.05); border: 1px solid rgba(99, 102, 241, 0.1); padding: 20px; border-radius: 20px; border-left: 4px solid #6366f1;">
                <p style="color: #818cf8; font-weight: 800; margin: 0 0 10px 0; font-family: 'Outfit'; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px;">Growth Velocity</p>
                <p style="color: #e2e8f0; font-size: 0.95rem; line-height: 1.6; margin: 0;"><strong>Merchant Scaling:</strong> P2M transactions are scaling significantly faster than traditional P2P transfers.</p>
            </div>
        </div>
        """)
        
        cor_df = fetch_data(f'SELECT a.State, SUM(a.Amount) as Amount, SUM(u.Registered_Users) as Users, SUM(u.App_Opens) as Opens FROM map_map a JOIN map_user u ON a.State = u.State AND a.District = u.District AND a.Year = u.Year AND a.Quarter = u.Quarter WHERE a.Year={year} AND a.Quarter={quarter} GROUP BY a.State')
        
        if not cor_df.empty:
            cor_df['Formatted_State'] = cor_df['State'].apply(format_state_name)
            fig_cor = px.scatter(
                cor_df, x='Users', y='Amount', size='Opens', color='Formatted_State',
                hover_name='Formatted_State', log_x=True, log_y=True,
                labels={'Users': 'Registered Users', 'Amount': 'Volume (₹)'}
            )
            fig_cor.update_layout(
                get_plotly_theme()['layout'],
                title={'text': ''}, # Explicitly clear title
                height=500,
                showlegend=False,
                margin=dict(t=20) # Reduce top margin
            )
            st.plotly_chart(fig_cor, use_container_width=True)
        else:
            st.info("Insufficient data for correlation analysis.")


# Footer
st.write("")
st.html("""
<div style="text-align: center; padding: 40px 0; border-top: 1px solid rgba(255, 255, 255, 0.05); margin-top: 50px;">
    <p style="color: #475569; font-size: 0.85rem; font-family: 'Plus Jakarta Sans';">
        &copy; 2024 PhonePe Pulse Insights | <span style="color: #6366f1; font-weight: 600;">Data-Driven Intelligence</span>
    </p>
</div>
""")
