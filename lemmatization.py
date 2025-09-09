# Lemmatization is a natural language processing (NLP) technique used to reduce words to their base or root form, known as a lemma. Unlike stemming, which may simply chop off word endings, lemmatization uses vocabulary and morphological analysis to ensure that the root word is a valid word in the language.

# 🔍 Example:
# Words: "running", "ran", "runs"
# Lemma: "run"


# ✅ Key Features:
# Context-aware: It considers the meaning and part of speech of the word.
# Dictionary-based: Lemmatization uses a dictionary to find the correct base form.
# Accurate: More precise than stemming, especially for complex language tasks.



# 📚 Use Cases:
# Text preprocessing for machine learning models
# Search engines (to match queries with documents)
# Chatbots and virtual assistants
# Sentiment analysis


from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
import nltk

# Download required resources
nltk.download('wordnet')
nltk.download('omw-1.4')

lemmatizer = WordNetLemmatizer()

words = ["running", "ran", "runs", "better", "feet"]
lemmatized_words = [lemmatizer.lemmatize(word, pos='v') for word in words]

print("Lemmatized words:", lemmatized_words)


