import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
plt.figure(figsize=(12,8))
df=pd.read_csv("netflix_titles.csv")
df=df.dropna()

df["date_added"] = df["date_added"].str.strip()
df["date_added"]=pd.to_datetime(df["date_added"],format="%B %d, %Y")
df["year_added"]=df["date_added"].dt.year
df["month_added"]=df["date_added"].dt.month

for i in range(len(df["duration"].values)):
    s=df["duration"].values[i].split()
    df["duration"].values[i]=s[0]

#MOVIES VS TV SHOWS DISTRIBUTION
plt.title("Movies vs TV shows distribution",fontsize=20,fontweight="bold")
plt.bar(df["type"],df["type"].count(),edgecolor="black")

#CONTENT PRODUCTION YEAR WISE
plt.title("Content production year wise",fontsize=20,fontweight="bold")
year=df["year_added"].value_counts()
plt.bar(x=year.index, height=year.values, color="orange") #from this graph we can see that many movies were added after 2016


#TOP 10 GENRES BAR GRAPH

genre=df.copy()
genre["listed_in"]=genre["listed_in"].str.split()
genre = genre.explode("listed_in")
genre["listed_in"]=genre["listed_in"].str.strip()
genre=genre["listed_in"].value_counts().head(10)
plt.title("Top 10 Genres in Netflix",fontsize=20,fontweight="bold")
plt.barh(genre.index,genre.values,edgecolor='black',color="red")

#RATING DISTRIBUTION
plt.title("Rating Distribution",fontsize=20,fontweight="bold")
rating=df["rating"].value_counts()
plt.bar(rating.index,rating.values,edgecolor='black',color="Maroon")

content_type=df["type"].value_counts()
plt.bar(content_type.index,content_type.values,edgecolor='black',color="LightSkyBlue")

#DISTRIBUTION OF CONTENT ADDED VS YEAR ADDED
content_add=df["year_added"].value_counts(ascending=True)
plt.title("Content added year-wise",fontsize=20,fontweight="bold")
plt.bar(content_add.index,content_add.values,edgecolor="black",color="green")


#DISTRIBUTION OF CONTENT ADDED BY DIFFERENT COUNTRIES
countries=df.copy()
countries["country"]=countries["country"].str.split(",")
countries=countries.explode("country")
countries["country"]=countries["country"].str.strip()
countries=countries["country"].value_counts().head(10)

plt.title("Countries with Most content",fontsize=20,fontweight="bold")
plt.bar(countries.index,countries.values,edgecolor="black",color="darkblue")

#MOVIES VS TV SHOWS YEARWISE
movies=df[df["type"]=="Movie"].groupby("year_added").size()
tv=df[df["type"]=="TV Show"].groupby("year_added").size()
plt.title("Movies vs TV shows Year wise",fontsize=20,fontweight="bold")
plt.plot(movies.index,movies.values,color="blue",label="Movies")
plt.plot(tv.index,tv.values,color="orange",label="TV shows")


print("\n================ NETFLIX CONTENT ANALYSIS SUMMARY ================\n")

print("👉 Post-2016 Growth:")
print("Content additions increased significantly after 2016, indicating aggressive expansion in Netflix’s catalog.\n")

print("👉 TV Show Acceleration:")
print("TV Shows show faster growth post-2016 compared to Movies, suggesting a strategic shift toward episodic content.\n")

print("👉 Country Dominance:")
print(f"The top content-producing country is {countries.index[0]}, highlighting its dominance in Netflix’s library.\n")

print("👉 Genre Dominance:")
print(f"The most common genre is '{genre.index[0]}', indicating strong audience preference in this category.\n")

print("👉 Rating Maturity Trend:")
print(f"The most frequent content rating is '{rating.index[0]}', suggesting Netflix's primary audience focus.\n")

print("===================================================================")

plt.legend()
plt.show()



