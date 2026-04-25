# cs22b-term-project-bundle-buds
cs22b-term-project-bundle-buds created by GitHub Classroom
# Steam Bundle Pricing Analysis (CS 22B Term Project)

Team: Phuong Hua, Sydney Cao, Matthew Gouyer  
Course: CS-22B Sec 05 – Python Data Analysis (Spring 2026)  
Instructor: Professor Jessica Huynh-Westfall  

## Project Overview
This project analyzes Steam game pricing data to explore consumer value and pricing patterns. Our original motivation was the “negative discount” problem (cases where bundles may not be cheaper than buying games individually). Using the Steam Games dataset, we built a repeatable workflow to load data, clean it, run exploratory data analysis (EDA), and create visualizations.

## Dataset
We use the Steam Games Dataset (Kaggle) with a main dataset file called games.csv.  
Key columns used include:
- 'App ID', 'Name', 'Release date', 'Price',
- 'Peak CPU', 'Estimated owners',
- 'Positive', 'Negative', 'DiscountDLC count',
- 'Publishers', 'Genres', 'Tags'
## What We Built
- P1 Pure Functions (with asserts): value ratio logic, price audit labeling, safe parsing, summary stats, and savings calculations.
- P2 EDA + Visualizations:** missing-data checks and plots showing pricing and popularity patterns (Peak CCU).

## How to Run (Google Colab / Notebook)
1. Open the main notebook in Google Colab:
   - Steam’s_Negative_Discount_Problem.ipynb (or your latest notebook file)
2. Upload games.csv to Colab (Files → Upload).  
   Make sure it is located at:
   - /content/games.csv
3. Run the notebook cells from top to bottom.
4. Outputs (plots/tables) will display in the notebook and may also be saved to an \outputs\ folder if configured.

## Testing Strategy
We use assert statements to test our pure functions in P1_pure_functions.py.
In the notebooks, we also do basic data validation checks such as:
- No negative prices
- Correct data types for key columns
- Handling missing values in non-essential columns

## References
- Steam Games Dataset (Kaggle): https://www.kaggle.com/datasets/fronkongames/steam-games-dataset  
- SteamDB (validation / reference): https://steamdb.info/
