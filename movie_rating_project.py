import pandas as pd
import matplotlib.pyplot as plt
#load data set
df = pd.read_csv('movies.csv')
print(df.head())
print(df.info())

#handling missing values
print(df.isnull().sum())
df = df.dropna() #drop rows with missing data 
df['rating'] = df['rating'].astype(float)
df['votes'] = df['votes'].astype(int)

#data analysis start

avg_rating_by_genre = df.groupby('genre')['rating'].mean().sort_values(ascending=False)
print("Average rating by genre:\n", avg_rating_by_genre)
#filter popular movies 
popular_movies = df[df['votes'] > 12]
top_10_movies = popular_movies.sort_values(by = 'rating', ascending=False).head(10)
print("Top 10 Movies by Rating:\n", top_10_movies[['movie_title', 'rating', 'votes']])

#visualization with matplotlib
#plot average rating by genre
avg_rating_by_genre.plot(kind='bar', color='skyblue')
plt.title('Average Movie Rating by Genre')
plt.xlabel('Genre')
plt.ylabel('Average Rating')
plt.tight_layout()
plt.show()
#top 10 movies by rating
plt.barh(top_10_movies['movie_title'], top_10_movies['rating'], color='orange')
plt.xlabel('Rating')
plt.title('Top 10 Movies by Rating')
plt.gca().invert_yaxis()  # highest rating on top
plt.tight_layout()
plt.show()
#andd thats it i will be updating this project by time as i m learning day by day 
