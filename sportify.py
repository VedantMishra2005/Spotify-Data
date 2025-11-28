import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns

a = pd.read_csv("spotify_data clean.csv")
a.head()
a.info()
a.describe()
a.isnull().sum()
a=a.drop_duplicates()
a["album_release_date"]=pd.to_datetime(a["album_release_date"],errors='coerce')
a['year']=a['album_release_date'].dt.year

a["artist_name"].value_counts().head(10)
# print(b)

a["artist_genres"].value_counts().head(10)
# print(c)

a["track_popularity"].describe()
# print(d)

top_song = a.sort_values("track_popularity",ascending=False).head(10)
top_song[["track_name","artist_name","track_popularity"]]


sns.histplot(a["track_popularity"],bins=30,kde=True)
plt.title("Track Popularity Distribution")
plt.show()


a["artist_name"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Artists (By Number of Songs)")
plt.xlabel("Artist")
plt.ylabel("Song Count")
plt.show()

a.groupby('year')['track_popularity'].mean().plot(kind='line', marker='o')
plt.title("Average Popularity by Year")
plt.xlabel("Year")
plt.ylabel("Popularity")
plt.show()


print("\nAverage Popularity:", a['track_popularity'].mean())
print("Most common Genre:", a['artist_genres'].mode()[0])
print("Most common Artist:", a['artist_name'].mode()[0])
print("Oldest Year in Dataset:", a['year'].min())
print("Newest Year in Dataset:", a['year'].max())
