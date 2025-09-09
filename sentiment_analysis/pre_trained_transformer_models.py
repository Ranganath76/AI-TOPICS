# Pre-trained Tranformer 
sentence_1 = "i had a great time at the movie it was really funny"
sentence_2 = "i had a great time at the movie but the parking was terrible"
sentence_3 = "i had a great time at the movie but the parking wasn't great"
sentence_4 = "i went to see a movie"


import transformers 
from transformers import pipeline
sentiment_pipeline = pipeline("sentiment-analysis")

print(sentence_1)
sentiment_pipeline(sentence_1)

print(sentence_2)
sentiment_pipeline(sentence_2)


 
print(sentence_3)
sentiment_pipeline(sentence_3)



print(sentence_4)
sentiment_pipeline(sentence_4)