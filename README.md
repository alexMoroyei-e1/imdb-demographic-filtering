\# IMDb Demographic Filtering Project



\## Overview

This project applies demographic filtering to rank movies using the IMDb weighted rating formula. It identifies the top 10 movies by balancing average rating and number of votes.



\## Objective

To build a movie ranking system that avoids bias from movies with very few votes by using a weighted rating formula.



\## Dataset Columns

\- movie\_id

\- movie\_name

\- number\_of\_votes

\- rating

\- genre

\- year

\- duration\_min



\## Formula Used



WR = (v / (v + m) \* R) + (m / (v + m) \* C)



Where:

\- WR = Weighted Rating

\- v = number of votes for a movie

\- m = minimum votes required

\- R = average rating of the movie

\- C = mean rating across all movies



\## Steps Performed

1\. Loaded the dataset

2\. Cleaned column names

3\. Renamed columns for consistency

4\. Handled missing values

5\. Calculated weighted rating

6\. Selected top 10 movies

7\. Visualized results



\## Tools Used

\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Streamlit



\## Outcome

The project successfully ranked the top 10 movies using demographic filtering and presented the results in both notebook and interactive app format.



\## Author

Moroyei Alex

