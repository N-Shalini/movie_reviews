
import pandas as pd

# Load the dataset
df = pd.read_excel("Movie_Review.xlsx")

# Set User Name as index
df.set_index("User Name", inplace=True)

# Replace missing values with the average rating of each movie
df = df.fillna(df.mean())
print("Missing values replaced successfully!")

# Calculate covariance matrix for all movies
covariance_matrix = df.cov()
print("Covariance matrix calculated successfully!")

# Save cleaned dataset and covariance matrix
with pd.ExcelWriter("cleaned_movie_data.xlsx") as writer:
    df.to_excel(writer, sheet_name="Cleaned Data")
    covariance_matrix.to_excel(writer, sheet_name="Covariance Matrix")

print("Output saved in cleaned_movie_data.xlsx")
