# Mini Movie Ratings Dashboard

## Project Overview
This project analyzes a small movie ratings dataset to gain insights about average ratings by genre and top-rated movies. It demonstrates practical data analysis using the Pandas library and data visualization with Matplotlib. The goal is to showcase core data manipulation, aggregation, filtering, and visualization skills relevant for data analysis internships.

## Dataset
- The dataset, `movies.csv`, contains the following columns:
  - `movie_title`: Movie name (string)
  - `genre`: Movie genre/category (string)
  - `rating`: User rating on a 1-10 scale (float)
  - `votes`: Number of user votes (integer)
- The dataset is a small sample (~30-50 rows), manually created or from open sources.

## Project Setup
1. Python 3 installed
2. Required libraries: Pandas and Matplotlib
3. Place `movies.csv` in the same directory as the script `movie_ratings_dashboard.py`.

## How to Run
- Run the Python script in VSCode or any IDE:
- The script performs:
- Data loading and cleaning
- Grouping and aggregation (average ratings by genre)
- Filtering top movies by rating and votes
- Plots visualizations of results

## Key Insights
- Average rating trends by movie genre
- Top 10 highest rated movies with a minimum number of votes

## Code Overview
- Main libraries: Pandas for data handling, Matplotlib for plotting
- Key functions used:
- `pd.read_csv()`
- `groupby()`, `mean()`, `sort_values()`
- Filtering with boolean indexing
- `plot()` and `barh()` from Matplotlib
## Future Enhancements
- Add interactivity with widgets or a web dashboard
- Expand dataset for more detailed analysis
- Include temporal trends and additional features like director or year

## Contact
For questions or feedback, please contact:
- Your Name (arhankhan57707@gmail.com)
- GitHub: Arhan57707

