import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load Data
# -------------------------------
@st.cache_data
def load_data():
    matches = pd.read_csv("matches.csv")
    deliveries = pd.read_csv("deliveries.csv")
    return matches, deliveries

matches, deliveries = load_data()

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🏏 IPL Data Analysis Dashboard")
st.markdown("This project analyzes **IPL match data** with interactive visualizations using Streamlit.")

# Sidebar
st.sidebar.header("Filter Options")
team_list = sorted(set(matches['team1']).union(set(matches['team2'])))
selected_team = st.sidebar.selectbox("Select a Team", team_list)

# -------------------------------
# Basic Stats
# -------------------------------
st.subheader("Dataset Overview")
st.write("Matches Dataset", matches.shape)
st.write(matches.head())

st.write("Deliveries Dataset", deliveries.shape)
st.write(deliveries.head())

# -------------------------------
# Team Performance
# -------------------------------
st.subheader(f"Performance of {selected_team}")

team_matches = matches[(matches['team1'] == selected_team) | (matches['team2'] == selected_team)]
total_matches = team_matches.shape[0]
wins = team_matches[team_matches['winner'] == selected_team].shape[0]

st.metric(label=f"Total Matches Played by {selected_team}", value=total_matches)
st.metric(label="Total Wins", value=wins)
st.metric(label="Win Percentage", value=f"{(wins/total_matches)*100:.2f}%")

# -------------------------------
# Match Results Distribution
# -------------------------------
st.subheader("Match Result Distribution")
result_counts = matches['result'].value_counts()

fig, ax = plt.subplots()
sns.barplot(x=result_counts.index, y=result_counts.values, ax=ax)
plt.title("Match Result Types")
st.pyplot(fig)

# -------------------------------
# Top Winning Teams
# -------------------------------
st.subheader("Top 10 Winning Teams")
top_winners = matches['winner'].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=top_winners.index, x=top_winners.values, ax=ax, palette="viridis")
plt.title("Most Winning Teams")
st.pyplot(fig)

# -------------------------------
# Toss Decision Impact
# -------------------------------
st.subheader("Toss Decision Impact")
toss_decision = matches['toss_decision'].value_counts()

fig, ax = plt.subplots()
sns.barplot(x=toss_decision.index, y=toss_decision.values, ax=ax, palette="Set2")
plt.title("Toss Decision (Bat/Field)")
st.pyplot(fig)

# -------------------------------
# Player of the Match Awards
# -------------------------------
st.subheader("Top 10 Players of the Match Awards")
pom = matches['player_of_match'].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=pom.index, x=pom.values, ax=ax, palette="magma")
plt.title("Most Player of the Match Awards")
st.pyplot(fig)

# -------------------------------
# Venue Analysis
# -------------------------------
st.subheader("Top 10 Venues by Matches Hosted")
venue_counts = matches['venue'].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=venue_counts.index, x=venue_counts.values, ax=ax, palette="coolwarm")
plt.title("Most Popular IPL Venues")
st.pyplot(fig)

# -------------------------------
# Batsman Analysis
# -------------------------------
st.subheader("Top 10 Run Scorers")
batsman_runs = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots()
sns.barplot(y=batsman_runs.index, x=batsman_runs.values, ax=ax, palette="plasma")
plt.title("Top Run Scorers")
st.pyplot(fig)

# -------------------------------
# Bowler Analysis
# -------------------------------
st.subheader("Top 10 Wicket Takers")
# Count wickets (dismissal_kind excluding 'run out', 'retired hurt', etc.)
dismissals = deliveries[deliveries['dismissal_kind'].notnull()]
bowler_wickets = dismissals.groupby('bowler')['dismissal_kind'].count().sort_values(ascending=False).head(10)

fig, ax = plt.subplots()
sns.barplot(y=bowler_wickets.index, x=bowler_wickets.values, ax=ax, palette="cubehelix")
plt.title("Top Wicket Takers")
st.pyplot(fig)

st.markdown("### Analysis Completed")
