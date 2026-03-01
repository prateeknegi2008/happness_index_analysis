import streamlit as st
import pandas as pd
import plotly.express as px
df=pd.read_csv('happy.csv')

#front end config

st.title("Happyness index analysis")
country_input=st.text_input("Select country :",key="country_input_key")
if country_input:
    st.table(data=df[df['country']==country_input.title()])

st.write("Select x-axis :")
option1=st.selectbox(label="",options=list(df.columns[1:]),key="selectboxkey1")
st.write("Select y-axis :")
option2=st.selectbox(label="",options=list(df.columns[1:]),key="selectboxkey2")


#plot config
st.subheader(f"Plot ({option1} vs {option2})")
figure=px.scatter(x=df[option1],y=df[option2],labels={"x":option1,"y":option2})
st.plotly_chart(figure)
