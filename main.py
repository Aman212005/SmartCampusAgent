import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="Smart Campus Agent", page_icon="🎓", layout="wide")

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)
DATA_FILE = DATA_DIR / "student_records.csv"

st.title("🎓 Smart Campus Attendance & Grade Warning Agent")
st.caption("Track attendance, monitor assessments, identify risks, and plan what you need to pass.")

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
    # Minimum future consecutive classes to attend to reach target percentage.
    if attended / total * 100 >= target:
        return 0
    return max(0, int(np.ceil((target * total / 100 - attended) / (1 - target / 100))))

def required_final_score(scores, weights, pass_mark):
    # Scores and weights are percentages; weights should sum to 100.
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

# Sidebar controls
st.sidebar.header("University rules")
attendance_target = st.sidebar.number_input("Minimum attendance (%)", min_value=1, max_value=100, value=75)
pass_mark = st.sidebar.number_input("Overall passing mark (%)", min_value=1, max_value=100, value=40)
warning_average = st.sidebar.number_input("Academic warning threshold (%)", min_value=0, max_value=100, value=40)
st.sidebar.info("These are configurable example rules. Set them to match your university regulations.")

df = load_data()
st.subheader("1. Student records")
st.write("One row represents one class/session. Attendance: **1 = present**, **0 = absent**. Quiz Score is optional and should be entered as a percentage.")
uploaded = st.file_uploader("Import a CSV (Date, Subject, Attendance, Quiz Score)", type=["csv"])
if uploaded:
    try:
        df = normalize_data(pd.read_csv(uploaded))
        st.success("CSV loaded for this session.")
    except Exception as e:
        st.error(f"Could not load CSV: {e}")

edited = st.data_editor(df, num_rows="dynamic", use_container_width=True, key="records_editor")
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("Save records", type="primary"):
        try:
            clean = normalize_data(edited)
            clean.to_csv(DATA_FILE, index=False)
            st.success("Records saved to data/student_records.csv")
            df = clean
        except Exception as e:
            st.error(str(e))
with c2:
    csv_bytes = edited.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", csv_bytes, "student_records.csv", "text/csv")
with c3:
    if st.button("Reset sample data"):
        DEFAULT_ATTENDANCE.to_csv(DATA_FILE, index=False)
        st.rerun()

try:
    df = normalize_data(edited)
except Exception as e:
    st.warning(f"Analysis is paused until the table is valid: {e}")
    st.stop()

if df.empty:
    st.info("Add some attendance records to begin.")
    st.stop()

summary = subject_summary(df)
summary["Risk"] = np.select(
    [((summary["Attendance_%"] < attendance_target) | (summary["Quiz_Average"].fillna(100) < warning_average))],
    ["CRITICAL"],
    default="SAFE"
)

st.divider()
st.subheader("2. Performance overview")
m1, m2, m3, m4 = st.columns(4)
total_classes = len(df)
overall_att = df["Attendance"].mean() * 100
overall_quiz = df["Quiz Score"].mean()
critical_count = int((summary["Risk"] == "CRITICAL").sum())
m1.metric("Classes recorded", total_classes)
m2.metric("Overall attendance", f"{overall_att:.1f}%")
m3.metric("Average quiz score", "—" if pd.isna(overall_quiz) else f"{overall_quiz:.1f}%")
m4.metric("Critical subjects", critical_count)

st.subheader("3. Subject-wise risk analysis")
display = summary.copy()
display["Attendance_%"] = display["Attendance_%"].round(1)
display["Quiz_Average"] = display["Quiz_Average"].round(1)
st.dataframe(display, use_container_width=True, hide_index=True)

for _, row in summary.iterrows():
    subject = row["Subject"]
    attendance = row["Attendance_%"]
    quiz = row["Quiz_Average"]
    reasons = []
    if attendance < attendance_target:
        reasons.append(f"attendance is {attendance:.1f}% (required {attendance_target}%)")
    if pd.isna(quiz):
        reasons.append("no quiz scores recorded yet")
    elif quiz < warning_average:
        reasons.append(f"quiz average is {quiz:.1f}% (warning threshold {warning_average}%)")
    if reasons:
        st.error(f"**{subject}: CRITICAL WARNING** — " + "; ".join(reasons))
    else:
        st.success(f"**{subject}: SAFE** — current recorded indicators meet the configured thresholds.")

st.subheader("4. What do I need to do?")
for _, row in summary.iterrows():
    subject = row["Subject"]
    attended = int(row["Attended"])
    classes = int(row["Classes"])
    needed_classes = classes_to_target(attended, classes, attendance_target)
    if needed_classes == 0:
        attendance_msg = "Already meeting the attendance requirement."
    else:
        attendance_msg = f"Attend the next **{needed_classes} consecutive classes** (without absence) to reach {attendance_target}%."
    with st.expander(f"{subject} — attendance recovery"):
        st.write(f"Current attendance: **{attended}/{classes} ({row['Attendance_%']:.1f}%)**")
        st.write(attendance_msg)

st.markdown("#### Final assessment calculator")
st.write("Enter assessment weights that total 100%. Leave exactly one score blank to calculate the minimum score needed in that assessment.")
with st.form("grade_calc"):
    subject_names = summary["Subject"].tolist()
    chosen = st.selectbox("Subject", subject_names)
    a1, a2, a3 = st.columns(3)
    with a1:
        score1 = st.number_input("Assessment 1 score (%)", 0.0, 100.0, 35.0)
        weight1 = st.number_input("Assessment 1 weight (%)", 0.0, 100.0, 30.0)
    with a2:
        score2 = st.number_input("Assessment 2 score (%) — use -1 if pending", -1.0, 100.0, 30.0)
        weight2 = st.number_input("Assessment 2 weight (%)", 0.0, 100.0, 30.0)
    with a3:
        score3 = st.number_input("Final assessment score (%) — use -1 if pending", -1.0, 100.0, -1.0)
        weight3 = st.number_input("Final assessment weight (%)", 0.0, 100.0, 40.0)
    submitted = st.form_submit_button("Calculate required score")
if submitted:
    weights = [weight1, weight2, weight3]
    scores = [score1, None if score2 == -1 else score2, None if score3 == -1 else score3]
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

st.subheader("5. Attendance and grades over time")
daily = df.groupby(["Date", "Subject"]).agg(
    Attendance=("Attendance", "mean"),
    Quiz=("Quiz Score", "mean")
).reset_index()
fig, ax1 = plt.subplots(figsize=(11, 4.5))
for subject, group in daily.groupby("Subject"):
    group = group.sort_values("Date")
    cumulative_att = group["Attendance"].expanding().mean() * 100
    ax1.plot(group["Date"], cumulative_att, marker="o", label=f"{subject} attendance")
ax1.set_ylabel("Cumulative attendance (%)")
ax1.set_ylim(0, 105)
ax1.set_xlabel("Date")
ax2 = ax1.twinx()
quiz_daily = df.dropna(subset=["Quiz Score"]).groupby("Date")["Quiz Score"].mean()
if not quiz_daily.empty:
    ax2.bar(quiz_daily.index, quiz_daily.values, alpha=0.18, width=0.8, label="Quiz score")
ax2.set_ylabel("Quiz score (%)")
ax2.set_ylim(0, 105)
lines, labels = ax1.get_legend_handles_labels()
bars, bar_labels = ax2.get_legend_handles_labels()
ax1.legend(lines + bars, labels + bar_labels, loc="upper left", fontsize=8)
ax1.grid(alpha=0.25)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption("Important: This tool is an academic planning aid, not an official university result system. Verify attendance and grading rules with your institution.")
