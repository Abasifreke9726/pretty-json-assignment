# main word
main_word = "football"

# JSON data from API
data = [
 {"word":"professional","score":1000},
 {"word":"american","score":999},
 {"word":"modern","score":998},
 {"word":"international","score":997},
 {"word":"competitive","score":996},
 {"word":"organized","score":995},
 {"word":"popular","score":994},
 {"word":"youth","score":993}
]

# empty list to store adjectives
adjectives = []

# loop through data
for item in data:
    adjectives.append(item["word"])

# combine into one sentence
result = ", ".join(adjectives)

# print output
print(f"Adjectives for the word {main_word}: {result}")