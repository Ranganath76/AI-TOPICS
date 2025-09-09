import nltk
from nltk.stem import PorterStemmer

ps = PorterStemmer()

tokens1 = ["connecting","connected","connectivity","connect","connects"]

for t in tokens1:
    print(t,":",ps.stem(t))




token2 = ["learned","learning","learn","learns","learner"]
for t in token2:
    print(t,":",ps.stem(t))



token3 = ["likes","better","worse"]
for t in token3:
    print(t,":",ps.stem(t))