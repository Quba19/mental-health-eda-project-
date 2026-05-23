import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Mental Health in Tech - ID 70177772",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Mental Health in Tech Survey — Exploratory Data Analysis")
st.markdown("**Student ID:** 70177772 &nbsp;|&nbsp; **Dataset:** OSMI Mental Health in Tech Survey &nbsp;|&nbsp; **Respondents:** 1,259 &nbsp;|&nbsp; **Columns:** 27")
st.markdown("---")

@st.cache_data
def load_data():
    df = pd.read_csv("survey.csv")

    # Fix impossible Age values
    df = df[(df['Age'] >= 15) & (df['Age'] <= 75)]

    # Clean Gender column
    df['Gender'] = df['Gender'].str.strip().str.lower()
    df['Gender'] = df['Gender'].replace({
        'male': 'Male', 'm': 'Male', 'man': 'Male',
        'cis male': 'Male', 'cis man': 'Male',
        'maile': 'Male', 'mal': 'Male',
        'male (cis)': 'Male', 'male-ish': 'Male',
        'something kinda male?': 'Male',
        'female': 'Female', 'f': 'Female', 'woman': 'Female',
        'cis female': 'Female', 'cis-female/femme': 'Female',
        'femail': 'Female', 'femake': 'Female',
        'trans-female': 'Other', 'queer/she/they': 'Other',
        'non-binary': 'Other'
    })
    df.loc[~df['Gender'].isin(['Male', 'Female', 'Other']), 'Gender'] = 'Other'

    # Fill missing values
    df['work_interfere'].fillna(df['work_interfere'].mode()[0], inplace=True)
    df['self_employed'].fillna(df['self_employed'].mode()[0], inplace=True)

    return df

df = load_data()

# ── Section 1: Overview ───────────────────────────────────────────
st.header("1. Dataset Overview")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Respondents", f"{df.shape[0]:,}")
col2.metric("Total Columns", df.shape[1])
col3.metric("Sought Treatment", df[df['treatment']=='Yes'].shape[0])
col4.metric("Treatment Rate", f"{round((df['treatment']=='Yes').mean()*100, 1)}%")

st.subheader("First 10 rows of the dataset")
st.dataframe(df.head(10), use_container_width=True)

st.subheader("Statistical Summary")
st.dataframe(df.describe().round(2), use_container_width=True)

# ── Section 2: Data Cleaning ──────────────────────────────────────
st.header("2. Data Cleaning")

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**Age Cleaning**\n\nRemoved impossible age values below 15 and above 75. Original data had values like -1726 and 99999999999.")
with col2:
    st.info("**Gender Cleaning**\n\n49 different gender variations standardized into 3 groups: Male, Female, and Other.")
with col3:
    st.info("**Missing Values**\n\nFilled 264 missing work_interfere values and 18 missing self_employed values using mode.")

st.success("✓ Dataset is now fully clean and ready for analysis.")

# ── Section 3: Visualizations ─────────────────────────────────────
st.header("3. Visualizations & Analysis")

colors = ['steelblue', 'tomato', 'gray']

# Chart 1
st.subheader("Chart 1 — Mental Health Treatment Sought")
st.write("How many tech workers have sought mental health treatment?")

fig, ax = plt.subplots(figsize=(6, 4))
sns.countplot(x='treatment', data=df, palette=['steelblue', 'tomato'], ax=ax)
ax.set_title('Have Tech Workers Sought Mental Health Treatment?', fontsize=13)
ax.set_ylabel('Number of Respondents')
ax.set_xlabel('Sought Treatment')
for p in ax.patches:
    ax.annotate(str(int(p.get_height())),
                (p.get_x() + p.get_width()/2., p.get_height()),
                ha='center', va='bottom', fontsize=12, fontweight='bold')
plt.tight_layout()
st.pyplot(fig)

yes = df[df['treatment']=='Yes'].shape[0]
no  = df[df['treatment']=='No'].shape[0]
col1, col2 = st.columns(2)
col1.metric("Sought Treatment (Yes)", f"{yes} ({round(yes/len(df)*100,1)}%)")
col2.metric("Did NOT Seek Treatment (No)", f"{no} ({round(no/len(df)*100,1)}%)")
st.markdown("**Finding:** Treatment is almost a 50/50 split — mental health issues are extremely common in tech.")

st.markdown("---")

# Chart 2
st.subheader("Chart 2 — Age Distribution")
st.write("What is the age range of tech workers in this survey?")

fig, ax = plt.subplots(figsize=(8, 5))
df['Age'].hist(bins=25, color='steelblue', edgecolor='white', ax=ax)
ax.set_title('Age Distribution of Tech Workers', fontsize=13)
ax.set_xlabel('Age (years)')
ax.set_ylabel('Number of Respondents')
plt.tight_layout()
st.pyplot(fig)

col1, col2, col3 = st.columns(3)
col1.metric("Average Age", round(df['Age'].mean(), 1))
col2.metric("Youngest", int(df['Age'].min()))
col3.metric("Oldest", int(df['Age'].max()))
st.markdown("**Finding:** Most tech workers are between **25–35 years old** — a young workforce dealing with mental health challenges early in their careers.")

st.markdown("---")

# Chart 3
st.subheader("Chart 3 — Gender Distribution")
st.write("What is the gender breakdown of survey respondents?")

fig, ax = plt.subplots(figsize=(6, 4))
sns.countplot(x='Gender', data=df, order=['Male', 'Female', 'Other'],
              palette=colors, ax=ax)
ax.set_title('Gender Distribution of Respondents', fontsize=13)
ax.set_ylabel('Number of Respondents')
for p in ax.patches:
    ax.annotate(str(int(p.get_height())),
                (p.get_x() + p.get_width()/2., p.get_height()),
                ha='center', va='bottom', fontsize=12, fontweight='bold')
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** The tech industry is **heavily male-dominated**. This gender imbalance may affect how mental health is discussed and treated in workplaces.")

st.markdown("---")

# Chart 4
st.subheader("Chart 4 — Company Mental Health Benefits")
st.write("Do tech companies provide mental health benefits to employees?")

fig, ax = plt.subplots(figsize=(7, 4))
sns.countplot(x='benefits', data=df,
              order=['Yes', 'No', "Don't know"],
              palette=colors, ax=ax)
ax.set_title("Does Your Company Provide Mental Health Benefits?", fontsize=13)
ax.set_ylabel('Number of Respondents')
ax.set_xlabel('Mental Health Benefits')
for p in ax.patches:
    ax.annotate(str(int(p.get_height())),
                (p.get_x() + p.get_width()/2., p.get_height()),
                ha='center', va='bottom', fontsize=12, fontweight='bold')
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** Only **477 companies** provide mental health benefits. **374 do not** and **408 are unsure** — showing a major gap in workplace support.")

st.markdown("---")

# Chart 5
st.subheader("Chart 5 — How Often Mental Health Interferes With Work")
st.write("How frequently does mental health affect job performance?")

fig, ax = plt.subplots(figsize=(7, 4))
order = ['Never', 'Rarely', 'Sometimes', 'Often']
sns.countplot(x='work_interfere', data=df, order=order,
              palette='Blues_d', ax=ax)
ax.set_title('How Often Does Mental Health Interfere With Work?', fontsize=13)
ax.set_ylabel('Number of Respondents')
ax.set_xlabel('Frequency of Interference')
for p in ax.patches:
    ax.annotate(str(int(p.get_height())),
                (p.get_x() + p.get_width()/2., p.get_height()),
                ha='center', va='bottom', fontsize=11)
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** **609 respondents** (Sometimes + Often combined) say mental health regularly interferes with their work — nearly half of all respondents.")

st.markdown("---")

# Chart 6
st.subheader("Chart 6 — Family History vs Treatment Sought")
st.write("Does having a family history of mental illness affect whether someone seeks treatment?")

fig, ax = plt.subplots(figsize=(7, 5))
sns.countplot(x='family_history', hue='treatment', data=df,
              palette=['steelblue', 'tomato'], ax=ax)
ax.set_title('Family History of Mental Illness vs Treatment Sought', fontsize=13)
ax.set_xlabel('Family History of Mental Illness')
ax.legend(['No Treatment', 'Sought Treatment'])
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** People **with a family history** of mental illness are much more likely to have sought treatment — showing a strong hereditary pattern.")

st.markdown("---")

# Chart 7
st.subheader("Chart 7 — Top 10 Countries by Respondents")
st.write("Which countries have the most survey respondents?")

fig, ax = plt.subplots(figsize=(10, 5))
top_countries = df['Country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index,
            palette='Blues_r', ax=ax)
ax.set_title('Top 10 Countries by Number of Respondents', fontsize=13)
ax.set_xlabel('Number of Respondents')
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** The **United States dominates** with 751 respondents (60%), followed by UK (185) and Canada (72). Results are heavily US-focused.")

st.markdown("---")

# Chart 8
st.subheader("Chart 8 — Company Size vs Mental Health Benefits")
st.write("Do larger companies provide better mental health support?")

fig, ax = plt.subplots(figsize=(11, 5))
size_order = ['1-5', '6-25', '26-100', '100-500', '500-1000', 'More than 1000']
sns.countplot(x='no_employees', hue='benefits', data=df,
              order=size_order,
              palette=['steelblue', 'tomato', 'gray'], ax=ax)
ax.set_title('Company Size vs Mental Health Benefits Provided', fontsize=13)
ax.set_xlabel('Number of Employees')
ax.set_ylabel('Number of Respondents')
ax.legend(title='Benefits')
plt.xticks(rotation=20)
plt.tight_layout()
st.pyplot(fig)
st.markdown("**Finding:** **Larger companies (500+)** are more likely to provide mental health benefits compared to small startups with 1–25 employees.")

# ── Section 4: Key Findings ───────────────────────────────────────
st.markdown("---")
st.header("4. Key Findings & Conclusion")

st.markdown("""
| # | Finding | Detail |
|---|---------|--------|
| 1 | **50/50 Treatment Split** | 637 sought treatment (50.6%) vs 622 who did not |
| 2 | **Young Workforce** | Most respondents aged 25–35, average age ~32 years |
| 3 | **Male Dominated Industry** | ~1,000 Male vs ~250 Female respondents |
| 4 | **Companies Lack Benefits** | Only 477 of 1,259 companies provide mental health benefits |
| 5 | **Work Interference is Common** | 609 respondents say mental health sometimes/often affects work |
| 6 | **Family History is a Key Factor** | People with family history far more likely to seek treatment |
| 7 | **US Dominates Dataset** | 60% of respondents are from the United States |
| 8 | **Larger Companies = Better Support** | Big companies provide more mental health benefits than small ones |
""")

st.markdown("""
### Conclusion
Mental health is a **widespread and serious issue** in the tech industry,
affecting approximately **50% of workers**. Despite this, many companies —
especially small ones — still fail to provide adequate mental health benefits
or support programs. Family history, age, and company size are all important
factors that influence mental health outcomes in the workplace.
""")

st.success("✅ EDA Complete — Student ID: 70177772")
st.caption("Dataset: OSMI Mental Health in Tech Survey | Tools: Python, Pandas, Matplotlib, Seaborn, Streamlit")
