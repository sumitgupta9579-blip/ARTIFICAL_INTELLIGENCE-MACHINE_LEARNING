def maximum_word(string):
    words = string.split()

    freq = {}

    for i in words:
        freq[i] = len(i)

    return max(freq, key=freq.get)

# print(maximum_word("Sumit is a good guy"))
print(maximum_word("python makes problem solving easier"))