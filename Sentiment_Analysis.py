# <Aidyn Somerville>
# <Sentiment_Analysis.py>

# Shared function so txt file is just opened in one place, make readlines list.
#  Parameter: string --> Output: list
def readFile(movieReviews):
    infile = open(movieReviews, "r")
    lst = infile.readlines()
    return lst



# Conditionals to return an english word with number score.
#  Parameter: float --> Output: string
def sentiment(value):
    if value >= 0 and value < 1.5:
        return("negative")
    elif value >= 1.5 and value < 2.3:
        return("neutral")
    elif value >= 2.3 and value <= 4:
        return("positive")



# Score that takes a single word and hands a number to
#   sentiment and the function that called sentimentScore.
#  Parameter: list of strings, and a word (string) --> Output: float
def sentimentScore(lines,word):
    wordScores = []
    for line in lines:
        splitLine = line.split()
        for w in splitLine:
            w = w.lower()
            word = word.lower()
            if w == word:
                wordScores.append(float(splitLine[0]))
# Divide the sum of numbers included in word's sentence then divide by list len
#  store numbers in a list to edit them as one variable later.
    x = sum(wordScores)
    y = len(wordScores)
    if x==0 or y ==0:
        return float(0.0)
    else:
        avg = x / y
        return avg



# input 1 - receives one word + passes that word to sentimentScore (at a time).
def askUserForWord(reviewFileName):
    word = input("Enter a word: ")
    lst = readFile(reviewFileName)
    avg = sentimentScore(lst, word)
    sen = sentiment(avg)
    print(f"{word}: {avg}\nThis is a {sen} sentiment!")



# input 2 - receives multiple words, separates them so that it can
#   pass one word to sentimentScore (at a time).
def askUserForSentence(reviewFileName):
    sentenceInput = (input("Enter a sentence: "))
    sentence = sentenceInput.split()
    lst = readFile(reviewFileName)
    for i in range(len(sentence)):
        avg = sentimentScore(lst, sentence[i])
        sen = sentiment(avg)
        print("\n", sentence[i], ": ", avg, "\nThis is a ", sen,"sentiment!\n")
        


# Input 3 - receives a txt file, loop to line by line then nested word by word
#  so it can pass one word to sentimentScore (at a time).
def sentimentFromFile(reviewFileName):
    inFileName = input("What's your input file name? ")
    inFile = open(inFileName, 'r')
    outFileName = "fileSentiment.txt"
    outFile = open(outFileName, 'w')
    lst = readFile(reviewFileName)
    for lines in inFile:
        splitLine = lines.split()
        for word in splitLine:
            avg = sentimentScore(lst, word)
            sen = sentiment(avg)
            print("\n", word, ": ", avg, "\nThis is a ", sen,"sentiment!\n", file = outFile)



# Simple print statement that gives info to reader.
def programExplanation():
    print("\nWelcome to Movie Sentiment Analysis! <3", end="\n")
    
    print("__________________________________________________________________")

    print("\nThis program checks data from review on Rotten Tomatoes", end="\n")
    print("to provide a sentiment analysis of words based on the data.")
    
    print("__________________________________________________________________")

    print("\nThe program can get the sentiment in two ways: ", end="\n")
    
    print("\t1. The user can enter a single word to find the", end="\n")
    print("\t   sentiment of that word.\n")

    print("\t2. The user can enter a sentence to find the", end="\n")
    print("\t   sentiment of that sentence.\n")

    print("\t3. The user can enter a filename that contains a", end="\n")
    print("\t   sentiment (one word per line) and the", end="\n")
    print("\t   program will write that file's", end="\n")
    print("\t   sentiment analysis to a seperate file.\n")

    print("__________________________________________________________________")



# Leading function.
def menu():
    print("\n\nWhat would you like to do?", end="\n")
    one = print("\t1. Get the score of a word", end="\n")
    two = print("\t2. Get the score of a sentence", end="\n")
    three = print("\t3. Get the score of words in a file", end="\n")
    four = print("\t4. Exit the program", end="\n")

    num = int(input("\nEnter a number 1-4: "))

    if num == 1:
        askUserForWord("movieReviews.txt")
    elif num == 2:
        askUserForSentence("movieReviews.txt")
    elif num == 3:
        sentimentFromFile("movieReviews.txt")
    elif num == 4:
        exit()
        
    
# Driver that calls all functions in the code.
def main():
    programExplanation()
    menu()

main()

def test():
    programExplanation()
    menu()
    readFile("movieReviews.txt")
    lst = readFile("movieReviews.txt")
    sentimentScore(lst, "best")
    sentiment(2.0)
    askUserForWord("movieReviews.txt")
    askUserForSentence("movieReviews.txt")
    sentimentFromFile("movieReviews.txt")
    
