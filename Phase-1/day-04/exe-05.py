#[x] one comprehnsion for each
#[x] squares of 1 to 10
#[x] from the given list of words add only the words which are greater than 3 letters
#[x] a dict {word : len(word)}


words = ["ai","rag","python","llm","fastapi"]
squares =[n*n for n in range(1,11)]
long_words = [w for w in words if len(w)>3]
word_lengths = {w : len(w) for w in words }
print(squares)
print(long_words)
print(word_lengths)