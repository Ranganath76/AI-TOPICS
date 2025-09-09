import nltk
import pandas as pd
import matplotlib.pyplot as plt

# Cleaned and corrected word list
text = ['the', 'rise', 'of', 'artificial', 'intelligence', 'has', 'led', 'to', 'significant', 'advancements', 'in',
        'natural', 'language', 'processing', 'computer', 'vision', 'and', 'other', 'fields', 'machine', 'learning',
        'algorithms', 'are', 'becoming', 'more', 'more', 'sophisticated', 'enabling', 'computers', 'to', 'perform',
        'complex', 'tasks', 'that', 'were', 'once', 'thought', 'to', 'be', 'the', 'exclusive', 'domain', 'of', 'humans',
        'with', 'the', 'advent', 'of', 'deep', 'learning', 'neural', 'networks', 'have', 'become', 'even', 'more',
        'powerful', 'capable', 'of', 'processing', 'vast', 'amounts', 'of', 'data', 'and', 'learning', 'from', 'it',
        'in', 'ways', 'that', 'were', 'not', 'possible', 'before', 'as', 'a', 'result', 'ai', 'is', 'increasingly',
        'being', 'used', 'in', 'a', 'wide', 'range', 'of', 'industries', 'from', 'healthcare', 'to', 'finance', 'to',
        'transportation', 'and', 'its', 'impact', 'is', 'only', 'set', 'to', 'grow', 'in', 'the', 'years', 'to', 'come']

# Generate unigrams (just the words themselves)
bigrams = pd.Series(text)

#  pd.Series(list(nltk.bigrams(text)))    this is for bigram 

#  pd.Series(list(nltk.trigrams(text)))  this is for trigram 


# Count and display bigram frequencies
bigram_counts = bigrams.value_counts()
print(bigram_counts)

# Plot top 10 most frequent bigrams
bigram_counts.head(10).plot.bar(color='skyblue', width=0.9, figsize=(12, 8))
plt.title("Top 10 Most Frequent Bigrams")
plt.xlabel("Bigrams")
plt.ylabel("Frequency")
plt.show()
