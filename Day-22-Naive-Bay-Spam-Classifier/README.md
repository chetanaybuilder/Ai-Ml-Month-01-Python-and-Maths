# 1. DATASET

dataset = [
    ("win free money", "spam"),
    ("claim free prize", "spam"),
    ("win cash now", "spam"),
    ("hello how are you", "normal"),
    ("see you tomorrow", "normal"),
    ("are you coming today", "normal")
]


# 2. WORD COUNTERS

spam_words = {}
normal_words = {}


# 3. COUNT WORDS

for message, label in dataset:

    words = message.split()

    for word in words:

        if label == "spam":
            spam_words[word] = spam_words.get(word, 0) + 1

        else:
            normal_words[word] = normal_words.get(word, 0) + 1


# 4. COUNT MESSAGES

spam_count = 3
normal_count = 3
total = spam_count + normal_count

p_spam = spam_count / total
p_normal = normal_count / total


# 5. PREDICT A NEW MESSAGE

message = "win free prize"
words = message.split()

spam_score = p_spam
normal_score = p_normal

for word in words:

    spam_score *= (spam_words.get(word, 0) + 1) / 12
    normal_score *= (normal_words.get(word, 0) + 1) / 12


# 6. FINAL PREDICTION

if spam_score > normal_score:
    print("SPAM")
else:
    print("NORMAL")