
from stats import word_counter
from stats import get_book_text
from stats import char_counter
from stats import dic_sorter
import sys


def main ():
    print("Usage: python3 main.py <path_to_book>")
    print(f"Found {word_counter(get_book_text(sys.argv[1]))} total words")
    
    
    print (dic_sorter(char_counter(sys.argv[1])))
        
    

main() 