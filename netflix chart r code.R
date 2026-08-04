# Load Netflix dataset
netflix <- read.csv("Netflix_shows_movies.csv")

# View first few rows
head(netflix)
     
# Check for missing values
colSums(is.na(netflix))

# Remove missing values
netflix_clean <- na.omit(netflix)

# Create rating distribution chart using base R 
barplot(
  table(netflix_clean$rating),
  main= "Netflix Raings Distribution",
  xlab="Rating",
  ylab="Number of Titles",
  las=2
) 

