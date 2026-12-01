import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="CampusIQ — Smart Campus Attendance & Grade Warning Agent",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CAMPUSIQ EXACT CSS DESIGN SYSTEM ---
st.markdown("""
<style>
:root {
    --outer-bg: #e9edf6;
    --frame-bg: #f3f5fc;
    --card-white: #ffffff;
    --ink-main: #26334b;
    --ink-muted: #8792a5;
    --ink-sub: #536078;
    --brand-blue: #2765ce;
    --bar-blue: #3979e5;
    --donut-blue: #3195dc;
}

/* Outer Shell & Dashboard Container */
.stApp {
    background-color: var(--outer-bg);
    color: var(--ink-main);
    font-family: "Segoe UI", Arial, sans-serif;
}

.block-container {
    max-width: 1450px !important;
    margin: 18px auto !important;
    padding: 22px 26px 32px 26px !important;
    background: var(--frame-bg);
    border-radius: 22px;
    box-shadow: 0 4px 24px rgba(38, 51, 75, 0.04);
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

/* Top Navbar */
.ciq-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 15px 22px;
    background: #ffffff;
    border-radius: 14px;
    margin-bottom: 22px;
    box-shadow: 0 2px 10px rgba(38, 51, 75, 0.03);
}
.ciq-logo {
    font-size: 21px;
    font-weight: 800;
    color: #2765ce;
    letter-spacing: -0.3px;
}
.ciq-links {
    display: flex;
    gap: 24px;
    font-size: 13px;
    color: #536078;
    font-weight: 500;
}
.ciq-links a {
    text-decoration: none;
    color: #536078;
}
.ciq-links a:hover {
    color: #2874db;
}
.ciq-nav-icons {
    font-size: 14px;
    color: #536078;
    display: flex;
    align-items: center;
    gap: 14px;
}

/* Page Heading Row */
.ciq-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
    flex-wrap: wrap;
    gap: 12px;
}
.ciq-heading h1 {
    font-size: 24px !important;
    font-weight: 700 !important;
    color: #26334b !important;
    margin: 0 0 4px 0 !important;
    padding: 0 !important;
}
.ciq-heading p {
    color: #8792a5;
    font-size: 12.5px;
    margin: 0;
}
.ciq-rules-pill {
    padding: 9px 18px;
    background: #ffffff;
    border: 1px solid #d9e4f6;
    border-radius: 20px;
    color: #356dc9;
    font-size: 12.5px;
    font-weight: 600;
}

/* 4-Card KPI Row */
.ciq-card {
    padding: 20px;
    border-radius: 17px;
    min-height: 128px;
    position: relative;
    box-shadow: 0 2px 10px rgba(38, 51, 75, 0.03);
}
.ciq-hero {
    color: #ffffff;
    background: linear-gradient(120deg, #0869c9, #168edc, #9ad8ff);
}
.ciq-blue {
    background: #e2f1ff;
    color: #26334b;
}
.ciq-green {
    background: #eaf5df;
    color: #26334b;
}
.ciq-orange {
    background: #fff0df;
    color: #26334b;
}
.ciq-card small {
    font-size: 11.5px;
    font-weight: 600;
    opacity: 0.85;
    display: block;
}
.ciq-value {
    font-size: 32px;
    margin: 8px 0;
    font-weight: 700;
    line-height: 1.1;
}
.ciq-card p {
    font-size: 11px;
    margin: 0;
    opacity: 0.8;
}

/* White Content Panels */
.ciq-panel {
    background: #ffffff;
    padding: 20px;
    border-radius: 17px;
    box-shadow: 0 2px 10px rgba(38, 51, 75, 0.03);
    margin-bottom: 16px;
}
.ciq-panel-title {
    font-size: 15px;
    font-weight: 700;
    color: #26334b;
    margin-bottom: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.ciq-badge-tag {
    font-size: 11px;
    font-weight: 600;
    color: #356dc9;
    background: #eef4fd;
    padding: 4px 10px;
    border-radius: 12px;
}

/* SVG Donut Summary */
.ciq-donut-area {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 24px;
    min-height: 235px;
}
.ciq-donut {
    width: 156px;
    height: 156px;
    position: relative;
}
.ciq-donut svg {
    width: 100%;
    height: 100%;
    transform: rotate(-90deg);
}
.ciq-donut-text {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}
.ciq-donut-text strong {
    font-size: 26px;
    color: #26334b;
}
.ciq-donut-text small {
    color: #8792a5;
    font-size: 11px;
}
.ciq-legend {
    font-size: 12px;
    line-height: 2.3;
    color: #66748b;
}
.ciq-legend span {
    display: inline-block;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    margin-right: 7px;
}

/* Subject Progress Grid */
.ciq-subject-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}
.ciq-subject {
    background: #f6f8fc;
    padding: 14px;
    border-radius: 12px;
}
.ciq-subject-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.ciq-subject strong {
    font-size: 13px;
    color: #26334b;
}
.ciq-subject p {
    color: #8792a5;
    font-size: 11.5px;
    margin-top: 7px;
    line-height: 1.5;
}
.ciq-progress {
    background: #e5eaf2;
    height: 7px;
    border-radius: 10px;
    margin-top: 10px;
    overflow: hidden;
}
.ciq-progress div {
    height: 100%;
    border-radius: 10px;
}

/* Smart Warnings List */
.ciq-warning {
    padding: 12px 14px;
    background: #fff1ef;
    border-radius: 11px;
    margin-bottom: 10px;
}
.ciq-warning strong {
    font-size: 12.5px;
    color: #bd5261;
    display: block;
}
.ciq-warning p {
    font-size: 11.5px;
    color: #748096;
    margin: 5px 0 0 0;
    line-height: 1.5;
}
.ciq-warning.safe {
    background: #eaf6ef;
}
.ciq-warning.safe strong {
    color: #218363;
}

/* Native Streamlit Widget Restyling to Match CampusIQ */
div[data-testid="stExpander"] {
    background: #ffffff !important;
    border: 1px solid #e2e8f4 !important;
    border-radius: 14px !important;
    margin-bottom: 14px !important;
}
div[data-testid="stFileUploader"] section {
    background-color: #f6f8fc !important;
    border: 1.5px dashed #bfd2f2 !important;
    border-radius: 12px !important;
    padding: 14px !important;
}
div.stButton > button {
    border-radius: 12px !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    border: 1px solid #d9e4f6 !important;
    background: #ffffff !important;
    color: #26334b !important;
    padding: 0.45rem 1rem !important;
}
div.stButton > button[kind="primary"] {
    background: #2765ce !important;
    color: #ffffff !important;
    border-color: #2765ce !important;
}
div.stDownloadButton > button {
    border-radius: 12px !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    border: 1px solid #d9e4f6 !important;
    background: #f6f8fc !important;
    color: #2765ce !important;
}
div[data-testid="stForm"] {
    background: #ffffff !important;
    border: none !important;
    border-radius: 17px !important;
    padding: 20px !important;
    box-shadow: 0 2px 10px rgba(38, 51, 75, 0.03);
}

/* Footer */
.ciq-footer {
    text-align: center;
    font-size: 10.5px;
    color: #929caf;
    margin-top: 22px;
    letter-spacing: 0.4px;
}

@media (max-width: 768px) {
    .ciq-subject-grid {
        grid-template-columns: 1fr;
    }
}
</style>
""", unsafe_allow_html=True)

# --- EXACT BACKEND LOGIC FROM MAIN.PY ---
DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)
DATA_FILE = DATA_DIR / "student_records.csv"

DEFAULT_ATTENDANCE = pd.DataFrame([
    ["2026-08-01", "DSA", 1, np.nan],
    ["2026-08-02", "DSA", 1, 75],
    ["2026-08-03", "DBMS", 0, np.nan],
    ["2026-08-04", "DBMS", 1, 35],
    ["2026-08-05", "OS", 1, 65],
    ["2026-08-06", "Java", 1, 55],
    ["2026-08-07", "DSA", 1, 80],
    ["2026-08-08", "DBMS", 0, np.nan],
    ["2026-08-09", "OS", 1, 70],
    ["2026-08-10", "Java", 1, 60],
], columns=["Date", "Subject", "Attendance", "Quiz Score"])


def load_data():
    if DATA_FILE.exists():
        df = pd.read_csv(DATA_FILE)
        if not df.empty:
            return df
    DEFAULT_ATTENDANCE.to_csv(DATA_FILE, index=False)
    return DEFAULT_ATTENDANCE.copy()


def normalize_data(df):
    required = {"Date", "Subject", "Attendance", "Quiz Score"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    out = df.copy()
    out["Date"] = pd.to_datetime(out["Date"], errors="coerce")
    out["Subject"] = out["Subject"].astype(str).str.strip()
    out["Attendance"] = pd.to_numeric(out["Attendance"], errors="coerce")
    out["Quiz Score"] = pd.to_numeric(out["Quiz Score"], errors="coerce")
    out = out.dropna(subset=["Date", "Subject", "Attendance"])
    if not out["Attendance"].isin([0, 1]).all():
        raise ValueError("Attendance must be 1 (present) or 0 (absent).")
    if ((out["Quiz Score"].dropna() < 0) | (out["Quiz Score"].dropna() > 100)).any():
        raise ValueError("Quiz scores must be between 0 and 100.")
    return out.sort_values("Date")


def subject_summary(df):
    grouped = df.groupby("Subject")
    summary = grouped.agg(
        Classes=("Attendance", "count"),
        Attended=("Attendance", "sum"),
        Quiz_Average=("Quiz Score", "mean"),
        Quiz_Count=("Quiz Score", "count")
    ).reset_index()
    summary["Attendance_%"] = summary["Attended"] / summary["Classes"] * 100
    return summary


def classes_to_target(attended, total, target):
    if attended / total * 100 >= target:
        return 0
    if target >= 100:
        return 999
    return max(0, int(np.ceil((target * total / 100 - attended) / (1 - target / 100))))


def required_final_score(scores, weights, pass_mark):
    completed = [(s, w) for s, w in zip(scores, weights) if pd.notna(s) and w > 0]
    remaining = [(s, w) for s, w in zip(scores, weights) if pd.isna(s) and w > 0]
    if not remaining:
        return None, "No remaining assessment"
    remaining_weight = sum(w for _, w in remaining)
    if len(remaining) != 1:
        return None, "Enter scores for all but one assessment to calculate the final required score"
    earned = sum(s * w / 100 for s, w in completed)
    needed = (pass_mark - earned) * 100 / remaining_weight
    if needed <= 0:
        return 0.0, "Already on track"
    if needed > 100:
        return needed, "Passing is mathematically impossible with the remaining assessment"
    return needed, "Achievable"


# --- TOP NAVBAR ---
st.markdown("""
<div class="ciq-nav">
    <div class="ciq-logo">◉ CampusIQ</div>
    <div class="ciq-links">
        <a href="#overview">Dashboard</a>
        <a href="#subjects">Subjects</a>
        <a href="#warnings">Warnings</a>
        <a href="#records">Records &amp; CSV</a>
        <a href="#calculator">Grade Solver</a>
    </div>
    <div class="ciq-nav-icons">⚙ &nbsp; 🔔 &nbsp; 👤</div>
</div>
""", unsafe_allow_html=True)

# --- UNIVERSITY RULES DRAWER (CLEAN TOP BAR INTEGRATION) ---
with st.expander("⚙ Configure University Rules (Attendance Target, Pass Mark & Warning Threshold)", expanded=False):
    r1, r2, r3 = st.columns(3)
    with r1:
        attendance_target = st.number_input("Minimum attendance (%)", min_value=1, max_value=100, value=75)
    with r2:
        pass_mark = st.number_input("Overall passing mark (%)", min_value=1, max_value=100, value=40)
    with r3:
        warning_average = st.number_input("Academic warning threshold (%)", min_value=0, max_value=100, value=40)

# --- HEADING ROW ---
st.markdown(f"""
<div class="ciq-heading" id="overview">
    <div>
        <h1>Dashboard Overview</h1>
        <p>Track attendance, monitor assessments, identify risks, and plan what you need to pass.</p>
    </div>
    <div class="ciq-rules-pill">
        ✧ Target: {attendance_target}% &nbsp;·&nbsp; Pass: {pass_mark}% &nbsp;·&nbsp; Warn: {warning_average}%
    </div>
</div>
""", unsafe_allow_html=True)

# --- MANUAL CSV DROP & STUDENT RECORDS LEDGER ---
df_initial = load_data()

with st.expander("📂 Drop CSV File or Edit Student Records Ledger", expanded=True):
    up_col, info_col = st.columns([1.4, 1])
    with up_col:
        uploaded = st.file_uploader(
            "Drag and drop your CSV file here (Columns: Date, Subject, Attendance, Quiz Score)",
            type=["csv"],
            key="csv_dropzone"
        )
    with info_col:
        st.markdown("""
        <div style="background:#f6f8fc; padding:13px 15px; border-radius:12px; font-size:12px; color:#536078; line-height:1.55;">
            <strong style="color:#26334b;">CSV Schema Guide</strong><br>
            • <b>Date:</b> YYYY-MM-DD format<br>
            • <b>Subject:</b> Course code or name (e.g. DSA, DBMS)<br>
            • <b>Attendance:</b> <code>1</code> = Present, <code>0</code> = Absent<br>
            • <b>Quiz Score:</b> Optional percentage (<code>0–100</code>)
        </div>
        """, unsafe_allow_html=True)

    if uploaded is not None:
        try:
            df_initial = normalize_data(pd.read_csv(uploaded))
            df_initial["Date"] = df_initial["Date"].dt.strftime("%Y-%m-%d")
            st.success("CSV loaded for this session. Click 'Save Records' below to persist to disk.")
        except Exception as e:
            st.error(f"Could not load CSV: {e}")

    edited = st.data_editor(
        df_initial,
        num_rows="dynamic",
        use_container_width=True,
        key="records_editor"
    )

    b1, b2, b3, _ = st.columns([1.1, 1.1, 1.2, 3])
    with b1:
        if st.button("Save Records", type="primary", use_container_width=True):
            try:
                clean = normalize_data(edited)
                clean_save = clean.copy()
                clean_save["Date"] = clean_save["Date"].dt.strftime("%Y-%m-%d")
                clean_save.to_csv(DATA_FILE, index=False)
                st.toast("Records saved to data/student_records.csv", icon="✅")
            except Exception as e:
                st.error(str(e))
    with b2:
        csv_bytes = edited.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", csv_bytes, "student_records.csv", "text/csv", use_container_width=True)
    with b3:
        if st.button("Reset Sample Data", use_container_width=True):
            DEFAULT_ATTENDANCE.to_csv(DATA_FILE, index=False)
            st.rerun()

# --- VALIDATION & METRIC COMPUTATION ---
try:
    df = normalize_data(edited)
except Exception as e:
    st.warning(f"Analysis is paused until the table is valid: {e}")
    st.stop()

if df.empty:
    st.info("Add some attendance records or drop a CSV file to begin.")
    st.stop()

summary = subject_summary(df)
summary["Risk"] = np.select(
    [((summary["Attendance_%"] < attendance_target) | (summary["Quiz_Average"].fillna(100) < warning_average))],
    ["CRITICAL"],
    default="SAFE"
)

total_classes = len(df)
present_classes = int(df["Attendance"].sum())
absent_classes = total_classes - present_classes
overall_att = df["Attendance"].mean() * 100
overall_quiz = df["Quiz Score"].mean()
quiz_count = int(df["Quiz Score"].notna().sum())
critical_count = int((summary["Risk"] == "CRITICAL").sum())
safe_count = len(summary) - critical_count

# --- 4-CARD KPI ROW (EXACT CAMPUSIQ PALETTE) ---
k1, k2, k3, k4 = st.columns([1.2, 1, 1, 1])

with k1:
    quiz_display = "—" if pd.isna(overall_quiz) else f"{overall_quiz:.0f}%"
    st.markdown(f"""
    <div class="ciq-card ciq-hero">
        <small>Overall Quiz Average</small>
        <div class="ciq-value">{quiz_display}</div>
        <p>Across {quiz_count} graded assessments (Warn &lt; {warning_average}%)</p>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="ciq-card ciq-blue">
        <small>Attendance Rate</small>
        <div class="ciq-value">{overall_att:.0f}%</div>
        <p>Required attendance: {attendance_target}% ({present_classes}/{total_classes} classes)</p>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="ciq-card ciq-green">
        <small>Subjects On Track</small>
        <div class="ciq-value">{safe_count:02d}</div>
        <p>Meeting academic &amp; attendance targets</p>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="ciq-card ciq-orange">
        <small>Subjects At Risk</small>
        <div class="ciq-value">{critical_count:02d}</div>
        <p>{"Need immediate attention" if critical_count > 0 else "Zero critical alerts"}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

# --- MIDDLE ROW: SUBJECT PERFORMANCE CHART & ATTENDANCE DONUT ---
c_left, c_right = st.columns([1.8, 1])

with c_left:
    st.markdown("""
    <div class="ciq-panel" style="margin-bottom:0;">
        <div class="ciq-panel-title">
            <span>Subject Performance &amp; Cumulative Trajectory</span>
            <span class="ciq-badge-tag">Attendance Bars &amp; Quiz Avg</span>
        </div>
    """, unsafe_allow_html=True)

    # CampusIQ Styled Chart (Blue Bars + Amber Quiz Line + Dashed Crimson Threshold)
    fig, ax = plt.subplots(figsize=(8.5, 3.35), facecolor="#ffffff")
    ax.set_facecolor("#ffffff")

    x = np.arange(len(summary))
    bar_width = min(0.38, 1.6 / max(1, len(summary)))

    bars = ax.bar(
        x,
        summary["Attendance_%"],
        width=bar_width,
        color="#3979e5",
        zorder=3,
        label="Attendance (%)"
    )

    quiz_vals = summary["Quiz_Average"].fillna(0)
    ax.plot(
        x,
        quiz_vals,
        color="#e6a13c",
        marker="o",
        markersize=6.5,
        linewidth=2.2,
        zorder=4,
        label="Quiz Average (%)"
    )

    ax.axhline(
        attendance_target,
        color="#e15e73",
        linestyle="--",
        linewidth=1.3,
        zorder=2,
        label=f"Target ({attendance_target}%)"
    )

    ax.set_ylim(0, 108)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xticks(x)
    ax.set_xticklabels(summary["Subject"], fontsize=9.5, color="#748096", fontweight="bold")
    ax.tick_params(axis="y", labelsize=8.5, colors="#8a95a8", length=0)
    ax.tick_params(axis="x", length=0, pad=8)

    ax.yaxis.grid(True, color="#edf0f5", linewidth=1, zorder=1)
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#edf0f5")

    ax.legend(loc="upper right", frameon=True, facecolor="#f6f8fc", edgecolor="none", fontsize=8)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.markdown("</div>", unsafe_allow_html=True)

with c_right:
    circumference = 2 * np.pi * 62
    dash_offset = circumference * (1 - overall_att / 100)
    ring_color = "#3195dc" if overall_att >= attendance_target else "#e15e73"

    st.markdown(f"""
    <div class="ciq-panel" style="height:100%;">
        <div class="ciq-panel-title">
            <span>Attendance Summary</span>
            <span class="ciq-badge-tag">{total_classes} Sessions</span>
        </div>
        <div class="ciq-donut-area">
            <div class="ciq-donut">
                <svg viewBox="0 0 160 160">
                    <circle cx="80" cy="80" r="62" fill="none" stroke="#edf1f6" stroke-width="18" />
                    <circle cx="80" cy="80" r="62" fill="none" stroke="{ring_color}" stroke-width="18"
                            stroke-linecap="round"
                            stroke-dasharray="{circumference:.2f}"
                            stroke-dashoffset="{dash_offset:.2f}" />
                </svg>
                <div class="ciq-donut-text">
                    <strong>{overall_att:.0f}%</strong>
                    <small>Attendance</small>
                </div>
            </div>
            <div class="ciq-legend">
                <div><span style="background:{ring_color}"></span>Present <b>{present_classes}</b></div>
                <div><span style="background:#d9eaf6"></span>Absent <b>{absent_classes}</b></div>
                <div><span style="background:#e15e73"></span>Target: <b>{attendance_target}%</b></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

# --- BOTTOM ROW: SUBJECT PROGRESS CARDS & SMART ACADEMIC WARNINGS ---
b_left, b_right = st.columns([1.3, 1])

with b_left:
    cards_parts = []
    for _, row in summary.iterrows():
        subj = row["Subject"]
        att = row["Attendance_%"]
        attended = int(row["Attended"])
        classes = int(row["Classes"])
        quiz = row["Quiz_Average"]
        quiz_str = "No quizzes" if pd.isna(quiz) else f"{quiz:.1f}%"
        bar_color = "#3679e1" if att >= attendance_target else "#e15e73"
        width_pct = min(100, max(0, att))

        cards_parts.append(
            f'<div class="ciq-subject">'
            f'<div class="ciq-subject-top">'
            f'<strong>{subj}</strong>'
            f'<span style="font-size:11px; font-weight:700; color:{bar_color};">{attended}/{classes}</span>'
            f'</div>'
            f'<p>Attendance: <b>{att:.1f}%</b><br>Quiz Average: <b>{quiz_str}</b></p>'
            f'<div class="ciq-progress"><div style="width:{width_pct:.1f}%; background:{bar_color};"></div></div>'
            f'</div>'
        )

    cards_html = "".join(cards_parts)

    st.markdown(
        f'<div class="ciq-panel" id="subjects">'
        f'<div class="ciq-panel-title">'
        f'<span>Subject Progress Overview</span>'
        f'<span class="ciq-badge-tag">{len(summary)} Subjects</span>'
        f'</div>'
        f'<div class="ciq-subject-grid">{cards_html}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

with b_right:
    warnings_parts = []
    for _, row in summary.iterrows():
        subj = row["Subject"]
        att = row["Attendance_%"]
        attended = int(row["Attended"])
        classes = int(row["Classes"])
        quiz = row["Quiz_Average"]
        needed = classes_to_target(attended, classes, attendance_target)

        msgs = []
        if att < attendance_target:
            msgs.append(
                f"Attendance is {att:.1f}% (required {attendance_target}%). "
                f"Attend the next <b>{needed} consecutive classes</b> without absence to recover."
            )
        if pd.isna(quiz):
            msgs.append("No quiz scores recorded yet.")
        elif quiz < warning_average:
            msgs.append(
                f"Quiz average is {quiz:.1f}% (warning threshold {warning_average}%). "
                f"Improve upcoming assessment scores."
            )

        if msgs:
            warnings_parts.append(
                f'<div class="ciq-warning">'
                f'<strong>⚠ {subj} — Critical Warning</strong>'
                f'<p>{" ".join(msgs)}</p>'
                f'</div>'
            )
        else:
            warnings_parts.append(
                f'<div class="ciq-warning safe">'
                f'<strong>✓ {subj} — Safe Standing</strong>'
                f'<p>Current recorded indicators meet the {attendance_target}% attendance and {warning_average}% grade thresholds.</p>'
                f'</div>'
            )

    warnings_html = "".join(warnings_parts)

    st.markdown(
        f'<div class="ciq-panel" id="warnings">'
        f'<div class="ciq-panel-title">'
        f'<span>Smart Academic Warnings</span>'
        f'<span class="ciq-badge-tag">Recovery Plan</span>'
        f'</div>'
        f'{warnings_html}'
        f'</div>',
        unsafe_allow_html=True
    )

# --- FINAL ASSESSMENT CALCULATOR ---
st.markdown('<div id="calculator" style="margin-top:8px;"></div>', unsafe_allow_html=True)
with st.form("grade_calc"):
    st.markdown("""
    <div class="ciq-panel-title" style="margin-bottom:6px;">
        <span>Final Assessment Calculator</span>
        <span class="ciq-badge-tag">Pass Target: """ + f"{pass_mark}%" + """</span>
    </div>
    <p style="font-size:12px; color:#8792a5; margin-bottom:14px;">
        Enter assessment weights that total 100%. Use <b>-1</b> for the single pending score you want to calculate.
    </p>
    """, unsafe_allow_html=True)

    subject_names = summary["Subject"].tolist()
    chosen = st.selectbox("Subject", subject_names)

    a1, a2, a3 = st.columns(3)
    with a1:
        score1 = st.number_input("Assessment 1 score (%) — use -1 if pending", -1.0, 100.0, 35.0)
        weight1 = st.number_input("Assessment 1 weight (%)", 0.0, 100.0, 30.0)
    with a2:
        score2 = st.number_input("Assessment 2 score (%) — use -1 if pending", -1.0, 100.0, 30.0)
        weight2 = st.number_input("Assessment 2 weight (%)", 0.0, 100.0, 30.0)
    with a3:
        score3 = st.number_input("Final assessment score (%) — use -1 if pending", -1.0, 100.0, -1.0)
        weight3 = st.number_input("Final assessment weight (%)", 0.0, 100.0, 40.0)

    submitted = st.form_submit_button("Calculate Required Score", type="primary")

if submitted:
    weights = [weight1, weight2, weight3]
    scores = [
        None if score1 == -1 else score1,
        None if score2 == -1 else score2,
        None if score3 == -1 else score3,
    ]
    if not np.isclose(sum(weights), 100):
        st.error("Assessment weights must add up to exactly 100%.")
    elif sum(pd.isna(s) for s in scores) != 1:
        st.error("Exactly one assessment score must be pending. Use -1 for a pending score.")
    else:
        required, status = required_final_score(scores, weights, pass_mark)
        if required is None:
            st.warning(status)
        elif required > 100:
            st.error(f"Required score: {required:.1f}% — {status}.")
        else:
            st.success(f"For **{chosen}**, you need at least **{required:.1f}%** in the pending assessment. Status: {status}.")

# --- FOOTER ---
st.markdown("""
<div class="ciq-footer">
    CAMPUSIQ · SMART CAMPUS ATTENDANCE &amp; GRADE WARNING AGENT · ACADEMIC PLANNING AID
</div>
""", unsafe_allow_html=True)
