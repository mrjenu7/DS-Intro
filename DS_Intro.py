import pandas as pd

#us_baby_names = pd.read_csv("us_baby_names.csv")
us_baby_names

#state_babies = pd.read_csv("state_baby_names.csv")
state_babies.head()

state_babies_2014 = state_babies.loc[state_babies["Year"]==2014, :]
state_babies_2014

state_babies_ca = state_babies_2014.loc[state_babies_2014["State"] == "CA", :]
state_babies_ca

state_babies_M = state_babies_2014.loc[state_babies_2014["Gender"] == "M", :]
state_babies_M

sort_state_babies = state_babies_ca.sort_values("Count", ascending = False)
sort_state_babies

sort_state_babies.iloc[0:5]

def popular(s):
    return s.iloc[0]
ca_grouped = state_babies.sort_values("Count", ascending = False).groupby(["Year", "Gender"]).agg(popular)
ca_grouped

#us_babies = pd.read_csv("us_baby_names.csv")
us_babies

#Relationship Visualization :

#vehicles = pd.read_csv("vehicles.csv")
vehicles.head()

vehicles.plot(kind="scatter", x="citympg", y = "co2emissions")

vehicles["co2emissions"].plot(kind="hist")

vehicles.pivot(columns="drive", values="co2emissions")

vehicles.pivot(columns="drive", values="co2emissions").plot(kind="box", figsize=(9,4))

vehicles.groupby("year")["drive"].value_counts()

vehicles.groupby("year")["drive"].value_counts().unstack()

vehicles.groupby("year")["drive"].value_counts().unstack().plot(kind="bar", stacked=True, figsize=(10,4))

