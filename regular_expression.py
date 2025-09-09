import re

my_folder = r"C:\desktop\notes"
print(my_folder)

result_search = re.search("pattern", r"string to contain in pattern")
print(result_search)

result_search_2 = re.search("pattern", r"the phrase is to find the string")
print(result_search_2)

string = r"sara was able to help me find the items I needed quickly"
new_string = re.sub("sara", "sarah", string)
print(new_string)

customer_reviews = [
    "sam was a great help to me in store",
    "the cashier was very rude on me,I think her name was eleoner",
    "amazing work from sadeen!",
    "sarah was able to help me find the item I needed quickly",
    "lucky is such a great addition to the team",
    "great services from sara she found me what i wanted"
]

# Find reviews mentioning "sara" or "sarah"
sarahs_reviews = []
pattern_to_find = r"sarah?"  # Matches "sara" and "sarah"

for string in customer_reviews:
    if re.search(pattern_to_find, string):
        sarahs_reviews.append(string)
print(sarahs_reviews)

# Reviews starting with 'a'
a_reviews = []
pattern_to_find = r"^a"

for string in customer_reviews:
    if re.search(pattern_to_find, string):
        a_reviews.append(string)
print(a_reviews)

# Reviews ending with 'y'
y_review = []
pattern_to_find = r"y$"

for string in customer_reviews:
    if re.search(pattern_to_find, string):
        y_review.append(string)
print(y_review)

# Reviews containing "needed" or "wanted"
z_review = []
pattern_to_find = r"(need|want)ed"

for string in customer_reviews:
    if re.search(pattern_to_find, string):
        z_review.append(string)
print(z_review)

# Email pattern matching
text = "My email is ranganath@example.com"
pattern = r"\w+@\w+\.\w+"

match = re.search(pattern, text)
print(match.group())  # Output: ranganath@example.com
