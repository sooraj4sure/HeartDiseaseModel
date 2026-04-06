# # import streamlit as st
# # import pandas as pd
# # import joblib

# # # Load saved model, scaler, and expected columns
# # model = joblib.load("LogReg_heaet.pkl")
# # scaler = joblib.load("scaler.pkl")
# # expected_columns = joblib.load("columns.pkl")

# # st.title("Heart Stroke Prediction")
# # st.markdown("Provide the following details to check your heart stroke risk:")

# # # Collect user input
# # age = st.slider("Age", 18, 100, 40)
# # sex = st.selectbox("Sex", ["M", "F"])
# # chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
# # resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
# # cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
# # fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
# # resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
# # max_hr = st.slider("Max Heart Rate", 60, 220, 150)
# # exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
# # oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
# # st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

# # # When Predict is clicked
# # if st.button("Predict"):

# #     # Create a raw input dictionary
# #     raw_input = {
# #         'Age': age,
# #         'RestingBP': resting_bp,
# #         'Cholesterol': cholesterol,
# #         'FastingBS': fasting_bs,
# #         'MaxHR': max_hr,
# #         'Oldpeak': oldpeak,
# #         'Sex_' + sex: 1,
# #         'ChestPainType_' + chest_pain: 1,
# #         'RestingECG_' + resting_ecg: 1,
# #         'ExerciseAngina_' + exercise_angina: 1,
# #         'ST_Slope_' + st_slope: 1
# #     }

# #     # Create input dataframe
# #     input_df = pd.DataFrame([raw_input])

# #     # Fill in missing columns with 0s
# #     for col in expected_columns:
# #         if col not in input_df.columns:
# #             input_df[col] = 0

# #     # Reorder columns
# #     input_df = input_df[expected_columns]

# #     # Scale the input
# #     scaled_input = scaler.transform(input_df)

# #     # Make prediction
# #     prediction = model.predict(scaled_input)[0]

# #     # Show result
# #     if prediction == 1:
# #         st.error("⚠️ High Risk of Heart Disease")
# #     else:
# #         st.success("✅ Low Risk of Heart Disease")










# import streamlit as st
# import pandas as pd
# import joblib
# import numpy as np

# # ── Page config (must be first Streamlit call) ─────────────────────────────
# st.set_page_config(
#     page_title="CardioRisk · Heart Disease Predictor",
#     page_icon="🫀",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # ── Custom CSS ─────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');

# /* Global reset */
# html, body, [class*="css"] {
#     font-family: 'DM Sans', sans-serif;
# }

# /* Background */
# .stApp {
#     background: linear-gradient(135deg, #0f1923 0%, #1a2535 60%, #0f1923 100%);
#     color: #e8edf3;
# }

# /* Sidebar */
# [data-testid="stSidebar"] {
#     background: linear-gradient(180deg, #141f2e 0%, #0d1520 100%);
#     border-right: 1px solid rgba(255,255,255,0.06);
# }
# [data-testid="stSidebar"] .stSlider label,
# [data-testid="stSidebar"] .stSelectbox label,
# [data-testid="stSidebar"] .stNumberInput label {
#     color: #94a3b8 !important;
#     font-size: 0.78rem;
#     font-weight: 500;
#     letter-spacing: 0.04em;
#     text-transform: uppercase;
# }

# /* Cards */
# .card {
#     background: rgba(255,255,255,0.04);
#     border: 1px solid rgba(255,255,255,0.08);
#     border-radius: 16px;
#     padding: 24px 28px;
#     margin-bottom: 16px;
#     backdrop-filter: blur(8px);
# }
# .card-accent {
#     border-left: 3px solid #ef4444;
# }
# .card-success {
#     border-left: 3px solid #22c55e;
# }

# /* Hero title */
# .hero-title {
#     font-family: 'DM Serif Display', serif;
#     font-size: 2.6rem;
#     line-height: 1.15;
#     background: linear-gradient(135deg, #f1f5f9 30%, #94a3b8);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
#     margin: 0 0 6px 0;
# }
# .hero-sub {
#     color: #64748b;
#     font-size: 0.95rem;
#     font-weight: 300;
#     margin: 0 0 32px 0;
# }

# /* Metric chips */
# .metric-chip {
#     display: inline-block;
#     background: rgba(255,255,255,0.06);
#     border: 1px solid rgba(255,255,255,0.1);
#     border-radius: 999px;
#     padding: 4px 14px;
#     font-size: 0.78rem;
#     color: #94a3b8;
#     margin: 3px;
# }
# .metric-chip span {
#     color: #e2e8f0;
#     font-weight: 600;
#     margin-left: 4px;
# }

# /* Risk gauge container */
# .gauge-wrap {
#     text-align: center;
#     padding: 12px 0 0;
# }
# .risk-label-high {
#     font-family: 'DM Serif Display', serif;
#     font-size: 2rem;
#     color: #ef4444;
# }
# .risk-label-low {
#     font-family: 'DM Serif Display', serif;
#     font-size: 2rem;
#     color: #22c55e;
# }
# .risk-pct-high { font-size: 3.5rem; font-weight: 700; color: #ef4444; line-height: 1; }
# .risk-pct-low  { font-size: 3.5rem; font-weight: 700; color: #22c55e; line-height: 1; }

# /* Section headers */
# .section-header {
#     font-size: 0.7rem;
#     font-weight: 600;
#     letter-spacing: 0.1em;
#     text-transform: uppercase;
#     color: #475569;
#     margin: 24px 0 10px;
#     padding-bottom: 6px;
#     border-bottom: 1px solid rgba(255,255,255,0.05);
# }

# /* Disclaimer */
# .disclaimer {
#     background: rgba(245,158,11,0.07);
#     border: 1px solid rgba(245,158,11,0.2);
#     border-radius: 10px;
#     padding: 12px 16px;
#     font-size: 0.78rem;
#     color: #92400e;
#     color: #fbbf24;
# }

# /* Prediction button */
# div[data-testid="stButton"] > button {
#     width: 100%;
#     background: linear-gradient(135deg, #ef4444, #b91c1c);
#     color: white;
#     border: none;
#     border-radius: 10px;
#     padding: 14px 0;
#     font-size: 0.95rem;
#     font-weight: 600;
#     letter-spacing: 0.04em;
#     cursor: pointer;
#     transition: opacity 0.2s;
#     margin-top: 8px;
# }
# div[data-testid="stButton"] > button:hover { opacity: 0.88; }

# /* Input widgets */
# [data-testid="stSlider"] > div > div > div > div {
#     background: #ef4444 !important;
# }
# .stSelectbox > div > div,
# .stNumberInput > div > div > input {
#     background: rgba(255,255,255,0.05) !important;
#     border: 1px solid rgba(255,255,255,0.1) !important;
#     border-radius: 8px !important;
#     color: #e2e8f0 !important;
# }

# /* Progress bar override */
# .stProgress > div > div > div > div {
#     background: linear-gradient(90deg, #22c55e, #ef4444) !important;
# }

# /* Hide Streamlit branding */
# #MainMenu {visibility:hidden;}
# footer {visibility:hidden;}
# </style>
# """, unsafe_allow_html=True)


# # ── Load artefacts ─────────────────────────────────────────────────────────
# @st.cache_resource
# def load_model():
#     model    = joblib.load("LogReg_heaet.pkl")
#     scaler   = joblib.load("scaler.pkl")
#     columns  = joblib.load("columns.pkl")
#     return model, scaler, columns

# try:
#     model, scaler, expected_columns = load_model()
#     model_loaded = True
# except Exception as e:
#     model_loaded = False
#     load_error = str(e)


# # ── Sidebar – Input form ───────────────────────────────────────────────────
# with st.sidebar:
#     st.markdown("""
#         <div style='padding:8px 0 20px'>
#             <div style='font-family:"DM Serif Display",serif;font-size:1.3rem;color:#f1f5f9'>🫀 CardioRisk</div>
#             <div style='font-size:0.75rem;color:#475569;margin-top:2px'>Patient Input Panel</div>
#         </div>
#     """, unsafe_allow_html=True)

#     st.markdown('<div class="section-header">Demographics</div>', unsafe_allow_html=True)
#     age = st.slider("Age", 18, 100, 50,
#                     help="Patient's age in years")
#     sex = st.selectbox("Biological Sex", ["M", "F"],
#                        format_func=lambda x: "Male" if x == "M" else "Female")

#     st.markdown('<div class="section-header">Clinical Measurements</div>', unsafe_allow_html=True)
#     resting_bp    = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120,
#                                     help="Measured at hospital admission")
#     cholesterol   = st.number_input("Serum Cholesterol (mg/dL)", 100, 600, 200,
#                                     help="Total serum cholesterol level")
#     fasting_bs    = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1],
#                                  format_func=lambda x: "Yes (> 120 mg/dL)" if x == 1 else "No (≤ 120 mg/dL)")
#     max_hr        = st.slider("Max Heart Rate Achieved", 60, 220, 150,
#                               help="Maximum heart rate during exercise test")
#     oldpeak       = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0, step=0.1,
#                               help="ST depression induced by exercise relative to rest")

#     st.markdown('<div class="section-header">Diagnostic Results</div>', unsafe_allow_html=True)
#     chest_pain      = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"],
#                                    format_func=lambda x: {
#                                        "ATA": "Atypical Angina",
#                                        "NAP": "Non-Anginal Pain",
#                                        "TA" : "Typical Angina",
#                                        "ASY": "Asymptomatic",
#                                    }[x])
#     resting_ecg     = st.selectbox("Resting ECG Result", ["Normal", "ST", "LVH"],
#                                    format_func=lambda x: {
#                                        "Normal": "Normal",
#                                        "ST"    : "ST-T Wave Abnormality",
#                                        "LVH"   : "Left Ventricular Hypertrophy",
#                                    }[x])
#     exercise_angina = st.selectbox("Exercise-Induced Angina", ["N", "Y"],
#                                    format_func=lambda x: "Yes" if x == "Y" else "No")
#     st_slope        = st.selectbox("ST Slope", ["Up", "Flat", "Down"],
#                                    format_func=lambda x: f"{x}sloping")

#     st.markdown("<br>", unsafe_allow_html=True)
#     predict_btn = st.button("🔍 Analyse Risk", use_container_width=True)


# # ── Main panel ─────────────────────────────────────────────────────────────
# st.markdown('<p class="hero-title">Heart Disease<br>Risk Predictor</p>', unsafe_allow_html=True)
# st.markdown('<p class="hero-sub">Logistic Regression model trained on clinical cardiovascular data</p>', unsafe_allow_html=True)

# if not model_loaded:
#     st.error(f"⚠️ Could not load model files: `{load_error}`  \nMake sure `LogReg_heaet.pkl`, `scaler.pkl`, and `columns.pkl` are in the same directory.")
#     st.stop()

# # Summary chips of current inputs
# st.markdown(
#     f"""
#     <div>
#         <span class='metric-chip'>Age <span>{age} yrs</span></span>
#         <span class='metric-chip'>Sex <span>{"Male" if sex=="M" else "Female"}</span></span>
#         <span class='metric-chip'>BP <span>{resting_bp} mmHg</span></span>
#         <span class='metric-chip'>Cholesterol <span>{cholesterol} mg/dL</span></span>
#         <span class='metric-chip'>Max HR <span>{max_hr} bpm</span></span>
#         <span class='metric-chip'>Oldpeak <span>{oldpeak}</span></span>
#         <span class='metric-chip'>Chest Pain <span>{chest_pain}</span></span>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# st.markdown("<br>", unsafe_allow_html=True)

# col_result, col_factors = st.columns([1, 1], gap="large")

# # ── Right column – risk factor legend ─────────────────────────────────────
# with col_factors:
#     st.markdown('<div class="section-header">Risk Factor Reference</div>', unsafe_allow_html=True)

#     factors = {
#         "Age > 55"                  : age > 55,
#         "High Blood Pressure > 140" : resting_bp > 140,
#         "High Cholesterol > 240"    : cholesterol > 240,
#         "Elevated Fasting BS"       : fasting_bs == 1,
#         "Asymptomatic Chest Pain"   : chest_pain == "ASY",
#         "Exercise-Induced Angina"   : exercise_angina == "Y",
#         "Downsloping ST Slope"      : st_slope == "Down",
#         "Low Max Heart Rate < 100"  : max_hr < 100,
#         "High Oldpeak > 2"          : oldpeak > 2.0,
#         "ECG Abnormality"           : resting_ecg in ["ST", "LVH"],
#     }

#     present  = sum(factors.values())
#     total    = len(factors)

#     st.markdown(f"<div style='color:#94a3b8;font-size:0.85rem;margin-bottom:12px'>"
#                 f"<b style='color:#f1f5f9'>{present}</b> of {total} classical risk factors flagged</div>",
#                 unsafe_allow_html=True)
#     st.progress(present / total)

#     for label, flagged in factors.items():
#         icon  = "🔴" if flagged else "🟢"
#         color = "#fca5a5" if flagged else "#4ade80"
#         st.markdown(
#             f"<div style='display:flex;justify-content:space-between;align-items:center;"
#             f"padding:7px 12px;margin:4px 0;background:rgba(255,255,255,0.03);"
#             f"border-radius:8px;font-size:0.82rem'>"
#             f"<span style='color:{color}'>{icon} {label}</span>"
#             f"<span style='color:#475569'>{'Present' if flagged else 'Absent'}</span></div>",
#             unsafe_allow_html=True,
#         )

# # ── Left column – prediction result ───────────────────────────────────────
# with col_result:
#     st.markdown('<div class="section-header">Prediction Result</div>', unsafe_allow_html=True)

#     if predict_btn:
#         # Build input dict
#         raw_input = {
#             'Age'         : age,
#             'RestingBP'   : resting_bp,
#             'Cholesterol' : cholesterol,
#             'FastingBS'   : fasting_bs,
#             'MaxHR'       : max_hr,
#             'Oldpeak'     : oldpeak,
#             'Sex_'              + sex             : 1,
#             'ChestPainType_'    + chest_pain      : 1,
#             'RestingECG_'       + resting_ecg     : 1,
#             'ExerciseAngina_'   + exercise_angina : 1,
#             'ST_Slope_'         + st_slope        : 1,
#         }

#         input_df = pd.DataFrame([raw_input])
#         for col in expected_columns:
#             if col not in input_df.columns:
#                 input_df[col] = 0
#         input_df    = input_df[expected_columns]
#         scaled      = scaler.transform(input_df)
#         prediction  = model.predict(scaled)[0]

#         # Probability (if supported)
#         try:
#             prob_high = model.predict_proba(scaled)[0][1]
#             prob_low  = 1 - prob_high
#             has_proba = True
#         except Exception:
#             has_proba = False
#             prob_high = 1.0 if prediction == 1 else 0.0

#         if prediction == 1:
#             st.markdown(f"""
#             <div class='card card-accent'>
#                 <div class='gauge-wrap'>
#                     <div class='risk-label-high'>⚠ High Risk</div>
#                     {'<div class="risk-pct-high">' + f"{prob_high*100:.1f}%" + '</div>' if has_proba else ''}
#                     <div style='color:#64748b;font-size:0.8rem;margin-top:6px'>probability of heart disease</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#             st.markdown("""
#             <div style='background:rgba(239,68,68,0.06);border:1px solid rgba(239,68,68,0.2);
#                         border-radius:12px;padding:16px 18px;font-size:0.84rem;color:#fca5a5;margin-top:4px'>
#                 <b>Recommended Actions</b><br><br>
#                 • Consult a cardiologist at the earliest<br>
#                 • Undergo a stress ECG / echocardiogram<br>
#                 • Review lipid panel and BP medications<br>
#                 • Adopt a heart-healthy diet & stop smoking
#             </div>
#             """, unsafe_allow_html=True)

#         else:
#             st.markdown(f"""
#             <div class='card card-success'>
#                 <div class='gauge-wrap'>
#                     <div class='risk-label-low'>✓ Low Risk</div>
#                     {'<div class="risk-pct-low">' + f"{prob_low*100:.1f}%" + '</div>' if has_proba else ''}
#                     <div style='color:#64748b;font-size:0.8rem;margin-top:6px'>probability of being disease-free</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#             st.markdown("""
#             <div style='background:rgba(34,197,94,0.06);border:1px solid rgba(34,197,94,0.2);
#                         border-radius:12px;padding:16px 18px;font-size:0.84rem;color:#86efac;margin-top:4px'>
#                 <b>Preventive Tips</b><br><br>
#                 • Maintain a balanced, low-sodium diet<br>
#                 • Exercise at least 150 min/week (moderate)<br>
#                 • Schedule an annual cardiovascular check-up<br>
#                 • Monitor blood pressure and cholesterol regularly
#             </div>
#             """, unsafe_allow_html=True)

#         # Probability bar (if available)
#         if has_proba:
#             st.markdown("<br>", unsafe_allow_html=True)
#             st.markdown('<div class="section-header">Risk Probability Breakdown</div>', unsafe_allow_html=True)
#             bar_col1, bar_col2 = st.columns(2)
#             with bar_col1:
#                 st.metric("Heart Disease Risk", f"{prob_high*100:.1f}%",
#                           delta=f"{'⬆ Above' if prob_high > 0.5 else '⬇ Below'} 50% threshold",
#                           delta_color="inverse")
#             with bar_col2:
#                 st.metric("Disease-Free Probability", f"{prob_low*100:.1f}%")

#     else:
#         # Placeholder before prediction
#         st.markdown("""
#         <div class='card' style='text-align:center;padding:48px 28px'>
#             <div style='font-size:3rem;margin-bottom:12px'>🫀</div>
#             <div style='font-family:"DM Serif Display",serif;font-size:1.3rem;color:#f1f5f9;margin-bottom:8px'>
#                 Ready to Analyse
#             </div>
#             <div style='color:#475569;font-size:0.85rem;line-height:1.6'>
#                 Fill in the patient details in the<br>
#                 sidebar, then press <b style='color:#94a3b8'>Analyse Risk</b>.
#             </div>
#         </div>
#         """, unsafe_allow_html=True)

# # ── Disclaimer ─────────────────────────────────────────────────────────────
# st.markdown("<br>", unsafe_allow_html=True)
# st.markdown("""
# <div class='disclaimer'>
#     ⚠️ <b>Medical Disclaimer</b> — This tool is intended for research and educational purposes only.
#     It does <u>not</u> constitute medical advice. Always consult a qualified healthcare professional
#     for diagnosis and treatment decisions.
# </div>
# """, unsafe_allow_html=True)












































import streamlit as st
import pandas as pd
import joblib
import numpy as np

# ── Page config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CardioRisk · Heart Disease Predictor",
    page_icon="🫀",
    layout="centered",          # centered works on every screen size
    initial_sidebar_state="collapsed",
)

# ── CSS – mobile-first, desktop enhanced ───────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,300&display=swap');

/* ── Base ── */
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp {
    background: linear-gradient(160deg, #0c1520 0%, #162032 55%, #0c1520 100%);
    color: #e2e8f0;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; }
[data-testid="collapsedControl"] { display: none; }

/* ── Hero ── */
.hero {
    text-align: center;
    padding: clamp(20px, 5vw, 48px) 0 clamp(16px, 3vw, 28px);
}
.hero-icon {
    font-size: clamp(2.4rem, 8vw, 3.6rem);
    display: block;
    margin-bottom: 8px;
    animation: pulse 2.4s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { transform: scale(1);   opacity: 1;    }
    50%       { transform: scale(1.1); opacity: 0.85; }
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: clamp(1.75rem, 6vw, 2.8rem);
    line-height: 1.15;
    background: linear-gradient(135deg, #f8fafc 30%, #7dd3fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 8px;
}
.hero-sub {
    color: #475569;
    font-size: clamp(0.8rem, 2.5vw, 0.95rem);
    font-weight: 300;
    font-style: italic;
    margin: 0;
}

/* ── Step badge ── */
.step-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(125,211,252,0.08);
    border: 1px solid rgba(125,211,252,0.18);
    border-radius: 999px;
    padding: 5px 14px 5px 8px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #7dd3fc;
    margin: 20px 0 10px;
}
.step-dot {
    width: 22px; height: 22px;
    background: rgba(125,211,252,0.2);
    border-radius: 50%;
    display: inline-flex; align-items: center; justify-content: center;
    font-size: 0.7rem; color: #7dd3fc; font-weight: 700;
}

/* ── Expanders ── */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 14px !important;
    margin-bottom: 10px !important;
    overflow: hidden;
}
[data-testid="stExpander"] summary {
    font-weight: 600;
    font-size: 0.9rem;
    color: #cbd5e1;
    padding: 14px 18px;
}
[data-testid="stExpander"] > div > div { padding: 6px 18px 18px; }

/* ── Widget labels ── */
.stSlider label, .stSelectbox label,
.stNumberInput label, .stRadio label {
    color: #64748b !important;
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
}
[data-testid="stSlider"] > div > div > div > div { background: #38bdf8 !important; }
.stSelectbox > div > div,
.stNumberInput > div > div > input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 9px !important;
    color: #e2e8f0 !important;
    font-size: 0.93rem !important;
}

/* ── Predict button ── */
div[data-testid="stButton"] > button {
    width: 100%;
    background: linear-gradient(135deg, #0ea5e9, #0369a1);
    color: #fff;
    border: none;
    border-radius: 12px;
    padding: clamp(12px,3vw,16px) 0;
    font-size: clamp(0.9rem, 2.5vw, 1rem);
    font-weight: 600;
    letter-spacing: 0.05em;
    cursor: pointer;
    transition: transform 0.15s, opacity 0.15s;
    margin-top: 6px;
    box-shadow: 0 4px 20px rgba(14,165,233,0.25);
}
div[data-testid="stButton"] > button:hover  { opacity: 0.9; transform: translateY(-1px); }
div[data-testid="stButton"] > button:active { transform: translateY(0); }

/* ── Result card ── */
.result-card {
    border-radius: 18px;
    padding: clamp(20px,5vw,32px) clamp(16px,4vw,28px);
    text-align: center;
    margin: 8px 0 16px;
}
.result-card.high { background: rgba(239,68,68,0.12); border: 1px solid rgba(239,68,68,0.3); }
.result-card.low  { background: rgba(34,197,94,0.10);  border: 1px solid rgba(34,197,94,0.25); }
.result-emoji  { font-size: clamp(2.2rem,8vw,3rem); display:block; margin-bottom:8px; }
.result-verdict {
    font-family: 'DM Serif Display', serif;
    font-size: clamp(1.5rem, 5vw, 2.2rem);
    line-height: 1.1; margin-bottom: 4px;
}
.result-verdict.high { color: #f87171; }
.result-verdict.low  { color: #4ade80; }
.result-pct {
    font-size: clamp(2.8rem, 10vw, 4rem);
    font-weight: 700; line-height: 1; margin: 6px 0 4px;
}
.result-pct.high { color: #ef4444; }
.result-pct.low  { color: #22c55e; }
.result-sub { font-size: clamp(0.75rem,2.2vw,0.85rem); color: #64748b; margin-top: 2px; }

/* ── Probability bars ── */
.prob-bar-wrap { margin: 12px 0; }
.prob-bar-track {
    height: 10px; background: rgba(255,255,255,0.07);
    border-radius: 999px; overflow: hidden; margin: 6px 0;
}
.prob-bar-fill-high {
    height: 100%; border-radius: 999px;
    background: linear-gradient(90deg,#f87171,#ef4444);
    transition: width 0.6s cubic-bezier(.4,0,.2,1);
}
.prob-bar-fill-low {
    height: 100%; border-radius: 999px;
    background: linear-gradient(90deg,#4ade80,#22c55e);
    transition: width 0.6s cubic-bezier(.4,0,.2,1);
}
.prob-row {
    display:flex; justify-content:space-between;
    font-size:0.78rem; color:#64748b; margin-bottom:2px;
}
.prob-row span:last-child { color:#94a3b8; font-weight:600; }

/* ── Advice box ── */
.advice-box {
    border-radius: 12px;
    padding: clamp(14px,3vw,18px) clamp(14px,3vw,20px);
    font-size: clamp(0.8rem,2.2vw,0.87rem);
    line-height: 1.7; margin-top: 4px;
}
.advice-box.high {
    background: rgba(239,68,68,0.07);
    border: 1px solid rgba(239,68,68,0.2); color: #fca5a5;
}
.advice-box.low {
    background: rgba(34,197,94,0.07);
    border: 1px solid rgba(34,197,94,0.2); color: #86efac;
}
.advice-title {
    font-weight: 700; font-size: 0.8rem;
    letter-spacing: 0.06em; text-transform: uppercase;
    margin-bottom: 10px; display: block;
}

/* ── Risk factor grid (2-col desktop, 1-col mobile) ── */
.rf-header {
    display:flex; justify-content:space-between; align-items:center;
    margin-bottom:10px; font-size:0.82rem;
}
.rf-count { color:#94a3b8; }
.rf-count b { color:#f1f5f9; font-size:1rem; }
.rf-grid {
    display:grid;
    grid-template-columns: 1fr 1fr;
    gap:7px;
}
@media (max-width:520px) { .rf-grid { grid-template-columns:1fr; } }
.rf-item {
    display:flex; align-items:center; gap:8px;
    background:rgba(255,255,255,0.03);
    border:1px solid rgba(255,255,255,0.06);
    border-radius:9px; padding:8px 11px; font-size:0.78rem;
}
.rf-item.flagged { border-color:rgba(239,68,68,0.25); background:rgba(239,68,68,0.05); }
.rf-label { flex:1; color:#94a3b8; }
.rf-label.flagged { color:#fca5a5; }
.rf-dot { width:8px; height:8px; border-radius:50%; flex-shrink:0; }
.rf-dot.flagged { background:#ef4444; box-shadow:0 0 6px #ef4444; }
.rf-dot.ok      { background:#22c55e; }

/* ── Summary chips ── */
.chips-row { display:flex; flex-wrap:wrap; gap:6px; margin:14px 0 20px; }
.chip {
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:999px; padding:4px 12px;
    font-size:clamp(0.7rem,2vw,0.78rem); color:#94a3b8; white-space:nowrap;
}
.chip b { color:#e2e8f0; margin-left:3px; }

/* ── Placeholder ── */
.placeholder {
    text-align:center;
    padding:clamp(28px,8vw,56px) clamp(16px,4vw,28px);
    background:rgba(255,255,255,0.02);
    border:1px dashed rgba(255,255,255,0.08);
    border-radius:18px;
}
.placeholder-title {
    font-family:'DM Serif Display',serif;
    font-size:clamp(1.1rem,4vw,1.4rem); color:#f1f5f9; margin:10px 0 6px;
}
.placeholder-sub { color:#334155; font-size:0.83rem; line-height:1.6; }

/* ── Disclaimer ── */
.disclaimer {
    background:rgba(245,158,11,0.06);
    border:1px solid rgba(245,158,11,0.18);
    border-radius:10px; padding:12px 16px;
    font-size:clamp(0.73rem,2vw,0.8rem);
    color:#fbbf24; margin-top:24px; line-height:1.6;
}

/* ── Divider ── */
.divider { border:none; border-top:1px solid rgba(255,255,255,0.06); margin:20px 0; }

/* ── Progress bar ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#22c55e,#ef4444) !important;
}

/* ── Tabs ── */
[data-testid="stTabs"] [data-testid="stTab"] {
    font-size:0.85rem; font-weight:500; color:#475569;
}
[data-testid="stTabs"] [aria-selected="true"] { color:#7dd3fc !important; }
</style>
""", unsafe_allow_html=True)


# ── Load artefacts ─────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    m = joblib.load("LogReg_heaet.pkl")
    s = joblib.load("scaler.pkl")
    c = joblib.load("columns.pkl")
    return m, s, c

try:
    model, scaler, expected_columns = load_model()
    model_loaded = True
except Exception as e:
    model_loaded = False
    load_error   = str(e)


# ══════════════════════════════════════════════════════════════════
#  HERO
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
    <span class="hero-icon">🫀</span>
    <p class="hero-title">CardioRisk<br>Predictor</p>
    <p class="hero-sub">Logistic Regression · Clinical Cardiovascular Data</p>
</div>
""", unsafe_allow_html=True)

if not model_loaded:
    st.error(f"⚠️ Could not load model files: `{load_error}`\n\n"
             f"Place `LogReg_heaet.pkl`, `scaler.pkl`, and `columns.pkl` in the same directory.")
    st.stop()


# ══════════════════════════════════════════════════════════════════
#  STEP 1 – INPUT FORM  (main area, no sidebar — works on mobile)
# ══════════════════════════════════════════════════════════════════
st.markdown('<div class="step-badge"><span class="step-dot">1</span>Patient Details</div>',
            unsafe_allow_html=True)

with st.expander("👤  Demographics", expanded=True):
    c1, c2 = st.columns(2)
    with c1:
        age = st.slider("Age (years)", 18, 100, 50)
    with c2:
        sex = st.selectbox("Biological Sex", ["M","F"],
                           format_func=lambda x: "Male" if x=="M" else "Female")

with st.expander("🩺  Clinical Measurements", expanded=False):
    c1, c2 = st.columns(2)
    with c1:
        resting_bp  = st.number_input("Resting BP (mm Hg)", 80, 200, 120,
                                       help="Blood pressure at hospital admission")
        max_hr      = st.slider("Max Heart Rate", 60, 220, 150,
                                 help="Peak HR during exercise test")
    with c2:
        cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
        oldpeak     = st.slider("Oldpeak (ST Depr.)", 0.0, 6.0, 1.0, step=0.1,
                                 help="ST depression induced by exercise vs rest")
    fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0,1],
                               format_func=lambda x: "Yes  (> 120 mg/dL)" if x==1 else "No  (≤ 120 mg/dL)")

with st.expander("📋  Diagnostic Results", expanded=False):
    chest_pain = st.selectbox("Chest Pain Type", ["ATA","NAP","TA","ASY"],
                               format_func=lambda x: {
                                   "ATA":"Atypical Angina","NAP":"Non-Anginal Pain",
                                   "TA" :"Typical Angina","ASY":"Asymptomatic"}[x])
    c1, c2 = st.columns(2)
    with c1:
        resting_ecg = st.selectbox("Resting ECG", ["Normal","ST","LVH"],
                                    format_func=lambda x: {
                                        "Normal":"Normal","ST":"ST-T Abnormality",
                                        "LVH":"Left Vent. Hypertrophy"}[x])
        st_slope = st.selectbox("ST Slope", ["Up","Flat","Down"],
                                 format_func=lambda x: f"{x}sloping")
    with c2:
        exercise_angina = st.selectbox("Exercise-Induced Angina", ["N","Y"],
                                        format_func=lambda x: "Yes" if x=="Y" else "No")

# Live summary chips
cp_labels = {"ATA":"Atypical","NAP":"Non-Anginal","TA":"Typical","ASY":"Asymp."}
st.markdown(
    f"""<div class="chips-row">
        <div class="chip">Age <b>{age} yrs</b></div>
        <div class="chip"><b>{"Male" if sex=="M" else "Female"}</b></div>
        <div class="chip">BP <b>{resting_bp} mmHg</b></div>
        <div class="chip">Chol <b>{cholesterol} mg/dL</b></div>
        <div class="chip">Max HR <b>{max_hr}</b></div>
        <div class="chip">Oldpeak <b>{oldpeak}</b></div>
        <div class="chip">{cp_labels[chest_pain]}</div>
    </div>""",
    unsafe_allow_html=True,
)


# ══════════════════════════════════════════════════════════════════
#  STEP 2 – PREDICT
# ══════════════════════════════════════════════════════════════════
st.markdown('<div class="step-badge"><span class="step-dot">2</span>Run Analysis</div>',
            unsafe_allow_html=True)
predict_btn = st.button("🔍  Analyse Cardiovascular Risk", use_container_width=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  Risk factors (always live)
# ══════════════════════════════════════════════════════════════════
factors = {
    "Age > 55"               : age > 55,
    "High BP > 140"          : resting_bp > 140,
    "High Cholesterol > 240" : cholesterol > 240,
    "Elevated Fasting BS"    : fasting_bs == 1,
    "Asymptomatic Chest Pain": chest_pain == "ASY",
    "Exercise Angina"        : exercise_angina == "Y",
    "Downsloping ST"         : st_slope == "Down",
    "Low Max HR < 100"       : max_hr < 100,
    "High Oldpeak > 2"       : oldpeak > 2.0,
    "ECG Abnormality"        : resting_ecg in ["ST","LVH"],
}
present = sum(factors.values())
total   = len(factors)


# ══════════════════════════════════════════════════════════════════
#  STEP 3 – RESULTS TABS
# ══════════════════════════════════════════════════════════════════
st.markdown('<div class="step-badge"><span class="step-dot">3</span>Results</div>',
            unsafe_allow_html=True)

tab_result, tab_factors_tab = st.tabs(["🫀  Prediction", "📊  Risk Factors"])

# ─── Tab 1: Prediction ────────────────────────────────────────────
with tab_result:
    if predict_btn:
        raw_input = {
            'Age': age, 'RestingBP': resting_bp, 'Cholesterol': cholesterol,
            'FastingBS': fasting_bs, 'MaxHR': max_hr, 'Oldpeak': oldpeak,
            'Sex_'            + sex            : 1,
            'ChestPainType_'  + chest_pain     : 1,
            'RestingECG_'     + resting_ecg    : 1,
            'ExerciseAngina_' + exercise_angina: 1,
            'ST_Slope_'       + st_slope       : 1,
        }
        input_df = pd.DataFrame([raw_input])
        for col in expected_columns:
            if col not in input_df.columns:
                input_df[col] = 0
        input_df   = input_df[expected_columns]
        scaled     = scaler.transform(input_df)
        prediction = model.predict(scaled)[0]

        try:
            prob_high = model.predict_proba(scaled)[0][1]
            prob_low  = 1 - prob_high
            has_proba = True
        except Exception:
            has_proba = False
            prob_high = 1.0 if prediction == 1 else 0.0
            prob_low  = 1.0 - prob_high

        # Result card
        if prediction == 1:
            st.markdown(f"""
            <div class="result-card high">
                <span class="result-emoji">⚠️</span>
                <div class="result-verdict high">High Risk Detected</div>
                {'<div class="result-pct high">' + f"{prob_high*100:.1f}%" + '</div>'
                 + '<div class="result-sub">probability of heart disease</div>' if has_proba else ''}
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-card low">
                <span class="result-emoji">✅</span>
                <div class="result-verdict low">Low Risk — Good News!</div>
                {'<div class="result-pct low">' + f"{prob_low*100:.1f}%" + '</div>'
                 + '<div class="result-sub">probability of being disease-free</div>' if has_proba else ''}
            </div>""", unsafe_allow_html=True)

        # Dual probability bars
        if has_proba:
            st.markdown(f"""
            <div class="prob-bar-wrap">
                <div class="prob-row"><span>❤️ Disease risk</span><span>{prob_high*100:.1f}%</span></div>
                <div class="prob-bar-track">
                    <div class="prob-bar-fill-high" style="width:{prob_high*100:.1f}%"></div>
                </div>
                <div class="prob-row"><span>💚 Disease-free</span><span>{prob_low*100:.1f}%</span></div>
                <div class="prob-bar-track">
                    <div class="prob-bar-fill-low" style="width:{prob_low*100:.1f}%"></div>
                </div>
            </div>""", unsafe_allow_html=True)

        # Advice
        if prediction == 1:
            st.markdown("""
            <div class="advice-box high">
                <span class="advice-title">Recommended Actions</span>
                • Consult a cardiologist at the earliest<br>
                • Undergo a stress ECG or echocardiogram<br>
                • Review lipid panel and BP medications<br>
                • Adopt a heart-healthy diet &amp; quit smoking
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="advice-box low">
                <span class="advice-title">Preventive Tips</span>
                • Maintain a balanced, low-sodium diet<br>
                • Exercise at least 150 min/week (moderate)<br>
                • Schedule an annual cardiovascular check-up<br>
                • Monitor blood pressure and cholesterol regularly
            </div>""", unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="placeholder">
            <div style="font-size:2.4rem">🫀</div>
            <div class="placeholder-title">Ready to Analyse</div>
            <div class="placeholder-sub">
                Fill in the sections above and tap<br>
                <b>Analyse Cardiovascular Risk</b>.
            </div>
        </div>""", unsafe_allow_html=True)

# ─── Tab 2: Risk Factors ──────────────────────────────────────────
with tab_factors_tab:
    st.markdown(f"""
    <div class="rf-header">
        <div class="rf-count"><b>{present}</b> / {total} risk factors flagged</div>
    </div>""", unsafe_allow_html=True)
    st.progress(present / total)

    items_html = ""
    for label, flagged in factors.items():
        f_cls = "flagged" if flagged else ""
        dot   = "flagged" if flagged else "ok"
        items_html += (
            f'<div class="rf-item {f_cls}">'
            f'<div class="rf-dot {dot}"></div>'
            f'<span class="rf-label {f_cls}">{label}</span>'
            f'</div>'
        )
    st.markdown(f'<div class="rf-grid">{items_html}</div>', unsafe_allow_html=True)

    severity      = "high" if present >= 6 else "moderate" if present >= 3 else "low"
    insight_color = {"high":"#fca5a5","moderate":"#fde68a","low":"#86efac"}[severity]
    st.markdown(f"""
    <div style="margin-top:16px;padding:12px 15px;background:rgba(255,255,255,0.03);
                border-radius:10px;font-size:0.8rem;line-height:1.6;color:{insight_color}">
        <b>Pattern summary:</b> {present} of {total} classical cardiovascular risk markers present —
        indicating a <b>{severity}</b> baseline risk profile from input values alone.
    </div>""", unsafe_allow_html=True)


# ── Disclaimer ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="disclaimer">
    ⚠️ <b>Medical Disclaimer</b> — This tool is for research &amp; educational purposes only.
    It does <u>not</u> constitute medical advice. Always consult a qualified healthcare
    professional for diagnosis and treatment decisions.
</div>
""", unsafe_allow_html=True)