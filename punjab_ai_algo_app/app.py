import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="PUNJAB AI ALGO",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DB_PATH = Path(__file__).with_name("research_history.sqlite3")

st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp {
  background: radial-gradient(circle at 15% 0%, #082b48 0, #050912 42%, #03060c 100%);
  color: #eaf7ff;
}
.block-container {max-width: 1180px; padding-top: 1.2rem; padding-bottom: 3rem;}
h1, h2, h3 {color: #eafaff !important;}
.hero {
  border: 1px solid #12d8f2; border-radius: 22px; padding: 22px;
  background: linear-gradient(120deg, rgba(0,190,255,.17), rgba(0,255,190,.07));
  box-shadow: 0 0 24px rgba(0,210,255,.12);
}
.brand {font-size: 1.7rem; font-weight: 850; letter-spacing: .12em;}
.sub {color: #8daec4; letter-spacing: .12em; font-size: .78rem;}
.panel {
  border: 1px solid #15566b; border-radius: 18px; padding: 18px;
  background: rgba(9,19,34,.88); min-height: 132px;
}
.pill {
  display:inline-block; border:1px solid #13d9ef; color:#65efff;
  border-radius:999px; padding:5px 11px; font-size:.78rem;
}
div[data-testid="stMetric"] {
  background: rgba(10,25,43,.9); border:1px solid #14566b;
  border-radius:15px; padding:13px;
}
.stButton > button {
  border: 1px solid #12d9ef; border-radius: 13px;
  background: linear-gradient(90deg,#0877ff,#00cce8);
  color: white; font-weight: 800; min-height: 46px;
}
[data-testid="stSelectbox"] > div > div {
  background: #0b1728; border-color: #15566b; border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="brand">⚡ PUNJAB <span style="color:#27e7d1">AI ALGO</span></div>
  <div class="sub">MARKET INTELLIGENCE · EDUCATIONAL RESEARCH / PAPER DEMO</div>
  <br><span class="pill">● SIMULATION MODE · EXECUTION DISABLED</span>
</div>
""", unsafe_allow_html=True)

st.warning(
    "EDUCATIONAL DEMO ONLY — no live prices, trading signals, financial advice, "
    "broker connection, or order execution. The chart below is randomly generated "
    "illustrative data and must not be used to make financial decisions."
)

try:
    jordan_now = datetime.now(ZoneInfo("Asia/Amman"))
except Exception:
    jordan_now = datetime.now(timezone.utc)

m1, m2, m3, m4 = st.columns(4)
m1.metric("SYSTEM", "DEMO", "Educational workspace")
m2.metric("JORDAN TIME", jordan_now.strftime("%I:%M:%S %p"), jordan_now.strftime("%d %b %Y"))
m3.metric("MARKET FEED", "SIMULATED", "Not connected to exchanges")
m4.metric("EXECUTION", "DISABLED", "No broker connection")

st.markdown("### 🌐 Market Research Terminal")
category = st.radio(
    "Market category",
    ["Currencies", "Crypto", "Commodities"],
    horizontal=True,
    label_visibility="collapsed",
)
market_map = {
    "Currencies": ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "EUR/JPY"],
    "Crypto": ["BTC/USD", "ETH/USD", "SOL/USD"],
    "Commodities": ["XAU/USD", "XAG/USD", "WTI/USD"],
}
c1, c2 = st.columns([1.4, 1])
with c1:
    symbol = st.selectbox("Instrument (for display only)", market_map[category])
with c2:
    timeframe = st.selectbox("Research timeframe", ["M1", "M2", "M3", "M10", "M30", "H1", "H4"])

st.markdown("### 📊 Simulated Market Chart")
st.caption("Illustrative random walk only — not live or historical market data, not a forecast.")
seed = sum(ord(ch) for ch in f"{category}-{symbol}-{timeframe}")
series = pd.Series(range(60), dtype="float64")
# Deterministic, synthetic values make the demo repeatable between reruns.
steps = [(((i * 17 + seed) % 13) - 6) / 10 for i in range(60)]
values = [100.0]
for step in steps[1:]:
    values.append(values[-1] + step)
chart = pd.DataFrame({"Synthetic index": values}, index=series.astype(int))
st.line_chart(chart, use_container_width=True)

st.markdown("### 📝 Research Snapshot")
st.write(
    f"Selected workspace: **{category} · {symbol} · {timeframe}**. "
    "Use the journal below to write a learning note. The app does not calculate "
    "UP/DOWN directions or recommend trades."
)

def init_db():
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS research_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                category TEXT NOT NULL,
                instrument TEXT NOT NULL,
                timeframe TEXT NOT NULL,
                note TEXT NOT NULL
            )
        """)
        connection.commit()

def save_note(note_text):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "INSERT INTO research_notes (created_at, category, instrument, timeframe, note) VALUES (?, ?, ?, ?, ?)",
            (datetime.now(ZoneInfo("Asia/Amman")).isoformat(timespec="seconds"),
             category, symbol, timeframe, note_text.strip()),
        )
        connection.commit()

def load_notes():
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql_query(
            "SELECT created_at AS 'Jordan time', category AS 'Category', "
            "instrument AS 'Instrument', timeframe AS 'Timeframe', note AS 'Research note' "
            "FROM research_notes ORDER BY id DESC",
            connection,
        )

init_db()
with st.form("research_journal_form", clear_on_submit=True):
    note_text = st.text_area(
        "Your educational observation",
        placeholder="Example: I am learning how to identify chart ranges...",
        max_chars=2000,
    )
    submitted = st.form_submit_button("💾 Save Research Note", use_container_width=True)
    if submitted:
        if note_text.strip():
            save_note(note_text)
            st.success("Research note saved in this app's local SQLite database.")
        else:
            st.error("Please write a note before saving.")

st.markdown("### 🗂️ Research History")
history = load_notes()
if history.empty:
    st.info("No saved notes yet. Add an educational observation above.")
else:
    st.dataframe(history, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download Research History (CSV)",
        data=history.to_csv(index=False).encode("utf-8"),
        file_name="punjab_ai_algo_research_history.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.markdown("### 🧩 Platform Modules")
a, b, c = st.columns(3)
with a:
    st.markdown('<div class="panel"><h3>📈 Demo Chart</h3><p>Generated synthetic values for interface testing and chart-reading practice.</p></div>', unsafe_allow_html=True)
with b:
    st.markdown('<div class="panel"><h3>🗂️ Research Journal</h3><p>Save learning notes locally and export them as CSV.</p></div>', unsafe_allow_html=True)
with c:
    st.markdown('<div class="panel"><h3>🕒 Jordan Clock</h3><p>Current time displayed using the Asia/Amman timezone.</p></div>', unsafe_allow_html=True)

st.markdown("### 🛡️ System & Data Status")
s1, s2 = st.columns(2)
with s1:
    st.success("App interface: demo dashboard")
    st.write("Chart data: synthetic simulation only")
    st.write("Research journal: local SQLite storage enabled")
with s2:
    st.info("Jordan clock: enabled")
    st.write("Live market feed: not connected")
    st.write("Telegram integration: separate setup required")
    st.write("Broker connection and order execution: disabled")

st.caption(
    "Storage note: SQLite data is stored on the app host. Some hosting platforms may "
    "reset local files during redeploys or restarts; use managed database storage for "
    "reliable long-term cloud persistence."
)
st.divider()
st.caption(
    "PUNJAB AI ALGO · Educational research / paper demo only · "
    "Updated (UTC): " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
)
