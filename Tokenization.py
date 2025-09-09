# NLTK stands for Natural Language Toolkit. 
# It's a powerful Python library used for working with human language data (also known as natural language processing or NLP).


import nltk
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize , sent_tokenize

sentences = "Her cat's name is Luna. Her dog name is Max"

result = sent_tokenize(sentences)
print(result)


sentence = "Her cat's name is Luna"
result = word_tokenize(sentence)
print(result)