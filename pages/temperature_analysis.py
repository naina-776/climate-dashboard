import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

def load_data():
    df= pd.read_csv("data/co2.csv")
    return df
df= load_data()

st.title("Temperature Analysis")
st.write(" In this section we are going to analyse the changes in temperature throughout the years caused by various factors such as CO2 emissions" \
", the use of coal or gases. ")

st.subheader("Temperature change from CO2 over time ")
st.write("Analysis: This graph presents the temperature changes over the years due to the emission of carbon dioxide." \
" As we can see, the line increases almost constantly/exponentially throughout the years but in recent years the line" \
" becomes steep telling us that there was a sudden increase in emission, more than previous years. one thing to note here " \
"are the values for temperature changes, they are in degree celsius.")
fig6, ax= plt.subplots(figsize=(10,5))
sns.lineplot(data=df, x="year", y="temperature_change_from_co2")
plt.xlabel("Years")
plt.ylabel("temperature change")
st.pyplot(fig6)

st.subheader("Temperature change from methane gas emission overtime")
st.write("Analysis: This graph presents the temperature changes over the years due" \
" to the emission of methane gas. As we can see, the line increases almost constantly/exponentially " \
"throughout the years butthere is a sudden sharp increase in emission after the 1950s again the point" \
" here being that there was a rapid increase in industrializaion and population.  ")
fig,ax= plt.subplots(figsize=(10,5))
sns.lineplot(data=df, x="year", y="temperature_change_from_ch4")
plt.title(" temperature change from methane emission over time")
plt.xlabel("Years")
plt.ylabel("temperature change (celsius)")
st.pyplot(fig)