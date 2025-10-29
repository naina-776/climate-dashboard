import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

def load_data():
    df= pd.read_csv("data/co2.csv")
    return df
df= load_data()

st.title("CO2 Emission overview")
st.write("In this section we will be observing the emission of Carbon Dioxide through various means e.g. fossil fuels, population or just " \
"the generale increase in emissions through the years")

#.....................................................................................................................................#
#graph1 for co2
st.subheader("carbon emissions over the years")
st.write("This graph analysis the growth in Carbon Dioxide" \
        " emissions globally throughout the years starting from 1750s to " \
        "present year. We can see that there is a relatively constant" \
        " increase from 1850s to about mid 1900s but rapid and sharp" \
        " increase after the 1950s basically after the growth of industries. ")
fig1, ax = plt.subplots(figsize=(10,5))
sns.lineplot(data= df, x= "year", y="co2")
st.pyplot(fig1)

#........................................................................................................................................#

#graph 2 for co2
st.subheader("Top 10 Contributers")
st.write("The bar chart below compairs the top 10 contributors of carbon emissions" \
        " with the whole world in general being the highest contributor with emission higher than 35000." \
        " The lowest carbon emitter out of the 10 is north america which was actually surprising for me " \
        "considering this continent comprises of major countries like the USA and canada and this being a" \
         " continent has a lower carbon emission than China that is just one country.") 
latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
top10= df_latest.nlargest(10,"co2")
fig2, ax = plt.subplots(figsize=(10,5))
sns.barplot(data= top10, x="country", y="co2", ax=ax, color= "red")
plt.xticks(rotation=45)
st.pyplot(fig2)

#........................................................................................................................................#
#graph 3 for co2 

st.subheader("Top 10 countries with the lowest CO2 emissions")
st.write("This was probably the most surprising analysis, the bar graph" \
" here shows us the top 10 countries with the least amount of carbon" \
" emissions in the recent year with Antartica, Christmas Island," \
" Kuwaiti Oil Fires(GCP) and Ryuku Islands have no carbon emissions within the recent year." \
" The rest of the locations that have carbon emissions are very low, however, " \
"according to these locations their carbon emissions make a lot of sense because these areas" \
" do not have much industry or population for there to be scallable emission. ")
fig3, ax= plt.subplots(figsize=(10,5))
latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
bottom10= df_latest.nsmallest(10,"co2")
sns.barplot(data= bottom10, x="country", y="co2", ax=ax, color= "pink")
plt.xticks(rotation=45)
st.pyplot(fig3)

#.........................................................................................................................................#
#graph 4 for co2

st.subheader(f"population vs CO2 emissions({latest_year})")
st.write(" According to the scatterplot above we can certainly draw this conclusion" \
" that as population of an area increases, so does its carbon emissions, this graph is" \
" mainly for the carbon emissions of one year only i.e. 2023. ")
fig4, ax = plt.subplots(figsize=(10,5))
latest_year= df["year"].max()
df_latest= df[df["year"]== latest_year]
sns.scatterplot(data= df_latest, x="population", y="co2", ax=ax)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("population (log scale)")
plt.ylabel("CO2 Emissions (log scale)")
st.pyplot(fig4)

#........................................................................................................................................#
#graph 5 for emissions 

df["fossil_fuels"]= (
    df["gas_co2"].fillna(0)+
    df["oil_co2"].fillna(0)+
    df["coal_co2"].fillna(0)
 
    )
st.subheader("CO2 emission from fossil fuels over the years")
st.write("Analysis: This graph shows the emission of CO2 because of fossil fuels throughout the year." \
" I have combined data for emissions by coal, gas and oil under one variable for fossil fuels. " \
"We can see that there is a rapid increase in emission from fossil fuels past late 1800s, " \
"this is the point where the world was going towards the industrial revolution and then we see the sudden" \
" increase in emission immediately after 1950s which is when the industrial revolution took place." \
" As we know it, fossil fuels are essential for industries as they are used for power, heat and generating" \
" electricity and in recent years, emissions have reached to more than 600 million tonnes. ")
fig5, ax= plt.subplots(figsize=(10,5))
sns.lineplot(data= df, x="year", y="fossil_fuels", color= "orange", ax=ax)
plt.title("CO2 emission from fossil fuels over the years")
plt.xlabel("Years")
plt.ylabel("Fossil fuel emission (Million Tonnes)")
plt.grid(True)
st.pyplot(fig5)

