import streamlit as st
import pandas as pd
import joblib  
teams = [
    'Royal Challengers Bangalore',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Delhi Capitals',
 'Gujarat Titans',
 'Kolkata Knight Riders', 
 'Lucknow Super Giants',
 'Mumbai Indians',
 'Rajasthan Royals',
 'Sunrisers Hyderabad'
]   
cities = ['Bangalore', 'Chandigarh', 'Delhi', 'Mumbai', 'Kolkata', 'Jaipur',
       'Hyderabad', 'Chennai', 'Cape Town', 'Port Elizabeth', 'Durban',
       'Centurion', 'East London', 'Johannesburg', 'Kimberley',
       'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
       'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
       'Bengaluru', 'Indore', 'Sharjah', 'Dubai', 'Navi Mumbai',
       'Lucknow', 'Guwahati']

pipe = joblib.load('pipe.joblib')

st.title("IPL Winner Prediction")

col1, col2 = st.columns(2)

with col1:   
    batting_team = st.selectbox("Select Batting Team",sorted(teams))
with col2:   
    bowling_team = st.selectbox("Select Bowling Team",sorted(teams))

    selected_city = st.selectbox('select host city',sorted(cities))

target = st.number_input('Target')   

col3,col4,col5 = st.columns(3)

with col3:
    score = st.number_input('Score',min_value=0)
with col4:
    overs = st.number_input('Over completed')
with col5:   
    wickets = st.number_input('Wickets out')

if st.button('Predict Probability'):
    runs_left = target -score
    ball_left = 120 -(overs*6)
    wickets = 10 - wickets
    crr = score/(overs)
    rrr = runs_left*6/ball_left

    input_df = pd.DataFrame({'batting_team':[batting_team],'bowling_team':[bowling_team],
                             'city':[selected_city],'runs_left':[runs_left],'ball_left':[ball_left],'wickets_remaining':[wickets],'total_runs_x':[target],'crr':[crr],'rrr':[rrr]})
    st.table(input_df)
    result = pipe.predict_proba(input_df)
    loss = result[0][0]
    win = result[0][1]
   
    st.text(batting_team + " has a " + str(round(win*100,2)) + "% chance of winning")
    st.text(bowling_team + " has a " + str(round(loss*100,2)) + "% chance of winning")
