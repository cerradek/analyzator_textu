texts = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.''' 
]

user = input("username:")
password = input("password:")
users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

if user in users and users[user] == password:
    texts_len = len(texts)
    print("-"*40,"\n" + "Welcoome to the app., " + user + "\n"
        "We have " + str(texts_len) + " texts to be analyzed.\n" + "-"*40)
    
    text_number = input("Enter a number btw. 1 and " + str(texts_len) + " to select: ")
    
    if not text_number.isdigit():
        print("Invalid selection, terminating the program.")
        
    else:
        numbers = int(text_number)
        if not 1 <= numbers <= texts_len:        
            print("Invalid selection, terminating the program.")
            
        else:    
            print("-"*40)
                
            words = len(texts[int(text_number)-1].split())
            print("There are", words, "words in the selected text.")
        
            words_title = []
            for word in texts[int(text_number)-1].split():
                if word.istitle():
                    words_title.append(word)
            print("There are", len(words_title), "titlecase words.")

            words_upper = []
            for word in texts[int(text_number)-1].split():
                if word.isupper():
                    words_upper.append(word)
            print("There are", len(words_upper), "uppercase words.")

            words_lower = []
            for word in texts[int(text_number)-1].split():
                if word.islower():
                    words_lower.append(word)
            print("There are", len(words_lower), "lowercase words.")

            words_numeric = []
            for word in texts[int(text_number)-1].split():
                if word.isnumeric():
                    words_numeric.append(word)
            print("There are", len(words_numeric), "numeric strings.")

            sum_numeric = []
            for word in texts[int(text_number)-1].split():
                if word.isnumeric():
                    sum_numeric.append(int(word))            
            print("The sum of all the numbers", sum(sum_numeric))
            print("-"*40)
            print(f"{'LEN':>3}| {'OCURRENCES':<21}| {'NR.'}")
            print("-"*40)

            word_lengths = {}
            for word in texts[int(text_number)-1].split():
                word = word.strip(".,")
                word_len = len(word)
                if word_len in word_lengths:
                    word_lengths[word_len] = word_lengths[word_len] + 1
                else:
                    word_lengths[word_len] = 1     
            
            for lengths,number in sorted(word_lengths.items()):
                print(f"{lengths:>3}| {'*' * number:<20} | {number}")
            
            print("-"*40)
else:
    print("username:" + user + "\n"
        "password:" + password + "\n"
        "unregistered user, terminating the program.") 