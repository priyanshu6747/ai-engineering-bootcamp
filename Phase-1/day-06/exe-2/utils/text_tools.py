def word_count(sentence):
    counts = {}                                # 1. empty dict to hold the counts
    for word in sentence.lower().split():      # 2. go through each word
        counts[word] = counts.get(word, 0) + 1 # 3. add 1 to that word's count
    return counts                              # 4. give the dict back

def letter_count(word):
    counts = {}
    for letter in word:
        counts[letter] = counts.get(letter,0) + 1
    return counts