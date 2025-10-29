import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

def load_data():
    df= pd.read_csv("data/co2.csv")
    return df
df= load_data()

st.title("Climate Data Dashboard")
st.write("Welcome to the Climate Data Dashboard, A dashboard that explores the impact on climate due to Carbon Dioxide emission/Methane emission via various means")

#....................................................................................#

#graph1#

fig1, ax = plt.subplots(figsize=(10,5))
sns.lineplot(data= df, x= "year", y="co2")

#.....................................................................................#

#graph2#


latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
top10= df_latest.nlargest(10,"co2")
fig2, ax = plt.subplots(figsize=(10,5))
sns.barplot(data= top10, x="country", y="co2", ax=ax, color= "red")
plt.xticks(rotation=45)


#........................................................................................#

#graph3#


fig3, ax= plt.subplots(figsize=(10,5))
latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
bottom10= df_latest.nsmallest(10,"co2")
sns.barplot(data= bottom10, x="country", y="co2", ax=ax, color= "pink")
plt.xticks(rotation=45)
st.pyplot(fig3)

#.......................................................................................#

#graph4#


fig4, ax = plt.subplots(figsize=(10,5))
latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
sns.scatterplot(data= df_latest, x="population", y="co2", ax=ax)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("population (log scale)")
plt.ylabel("CO2 Emissions (log scale)")
st.pyplot(fig4)

col1, col2 = st.columns(2)
with col1:
    st.pyplot(fig1)
with col2:
    st.pyplot(fig2)


#.................................................................................................................................#
#graph 5 
df["fossil_fuels"]= (
    df["gas_co2"].fillna(0)+
    df["oil_co2"].fillna(0)+
    df["coal_co2"].fillna(0)
 
    )


fig5, ax= plt.subplots(figsize=(10,5))
sns.lineplot(data= df, x="year", y="fossil_fuels", color= "orange", ax=ax)

plt.xlabel("Years")
plt.ylabel("Fossil fuel emission (Million Tonnes)")
plt.grid(True)
st.pyplot(fig5)