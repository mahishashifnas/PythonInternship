def count_words(filename):
    word_count ={}
    with open(filename,'r')as file:
        for line in file:
            words=line.lower().split()
            for word in words:
                word = word.strip(".,!?()[]{}\"'").lower()
                word_count[word]=word_count.get(word,0)+1
            for word in sorted(word_count):
                print(f"{word}:{word_count[word]}")
file_name=input("enter the name of the text file:")
count_words(file_name)