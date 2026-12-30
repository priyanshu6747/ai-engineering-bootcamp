# [x] folder utils/ with an empty __init__.py
# [x] utils/number_tools.py contains your get_number() from Day 5
# [x] utils/text_tools.py contains word_count(sentence) returning a dict
# [x] main2.py imports both and uses them

from utils.number_tools import get_number
from utils import text_tools

print(get_number("enter a number: "))
print(text_tools.word_count("hello my name is name is my haha"))
print(text_tools.letter_count("banana"))