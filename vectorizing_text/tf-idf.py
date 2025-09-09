import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Sample data
data = [
    'Most shark attacks occur about 10 feet from the beach since that is where the people are',
    'the efficiency with which he paired the socks in the drawer was quite admirable',
    'carol drank the blood as if she were a vampire',
    'giving directions that the mountains are to the west only works when you can see them',
    'the sign said there was road work ahead so he decided to speed up',
    'the gruff old man sat in the back of the bait shop grumbling to himself as he scooped out a handful of worms'
]

# Create TfidfVectorizer object
tfidfvec = TfidfVectorizer()

# Fit and transform the data
tfidfvec_fit = tfidfvec.fit_transform(data)

# Convert to DataFrame
tfidf_bag = pd.DataFrame(tfidfvec_fit.toarray(), columns=tfidfvec.get_feature_names_out())

# Print the result
print(tfidf_bag)




# 🔍 TF-IDF Vectorization (Term Frequency-Inverse Document Frequency)

# TF-IDF is a technique used in Natural Language Processing (NLP) to convert text into numerical features that reflect the importance of words in a document relative to a collection of documents (called a corpus).

# 📘 Components of TF-IDF:

# ✅ 1. Term Frequency (TF)
# Measures how frequently a term appears in a document.

# Formula:
# TF(t, d) = (Number of times term t appears in document d) / (Total number of terms in document d)

# ✅ 2. Inverse Document Frequency (IDF)
# Measures how important a term is by reducing the weight of commonly occurring words.

# Formula:
# IDF(t) = log(Total number of documents / Number of documents containing term t)

# ✅ 3. TF-IDF Score
# Combines both TF and IDF to give a score for each word in each document.

# Formula:
# TF-IDF(t, d) = TF(t, d) × IDF(t)

# ✅ Why Use TF-IDF?

# - Filters out common words like "the", "is", "and" that appear in many documents but carry little meaning.
# - Highlights unique and relevant words in a specific document.
# - Widely used in:
#   - Text classification
#   - Search engines
#   - Document clustering
#   - Recommendation systems
