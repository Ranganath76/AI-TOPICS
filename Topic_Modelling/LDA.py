import pandas as pd
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import gensim

import gensim.corpora as corpora

data = pd.read_csv("news_articles.csv")

data.head()