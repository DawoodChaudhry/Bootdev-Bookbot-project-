def count_words(text):
    words = text.split()
    return len(words)

def ct(text):
    answer = {}
    for char in text.lower():
        if char in answer:
            answer[char] += 1
        else:
            answer[char] = 1
    return answer


def helper_function(thelist):
    return thelist["num"]

def sorteddict(char_counts):
    sortedlist = []
    for key in char_counts:
        if key.isalpha():  # Consider only alphabetic characters
            sortedlist.append({"char" : key, "num" : char_counts[key]})
    sortedlist.sort(reverse =True, key=helper_function)
    return sortedlist
