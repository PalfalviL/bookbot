def get_book_text(filepath):
    with open(filepath) as f:
        fstring = f.read()  
    return fstring



def word_counter(string):
    splitted_list = string.split()
    nu_words = len(splitted_list)
    return nu_words

def char_counter(filepath):

    szotar = {}
    with open(filepath) as f:
        fstring = f.read()
    text = fstring.lower()

    for i in text:
        if not i in szotar:
            szotar[i] =1
        else:
            szotar[i]+=1  
        
    return szotar

def dic_sorter(dictonary):
    eredmeny = {}
    lista = {}
    result = {k:v for k, v in sorted (dictonary.items(),key=lambda item: item[1], reverse = True)}
    for char, value in result.items():
        if char.isalpha():
            eredmeny["char"] = char
            eredmeny["num"] = value
            print(f"{char}: {value}")    
    return 
       

        