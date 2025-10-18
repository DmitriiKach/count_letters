def count_letter(words, letter):
    count = 0
    for word in words:
        if letter.lower() in word.lower():
            count += 1
    return count


words = ['python', 'C', 'C#', 'C++', 'Java Script']
letter = 'c'

result = count_letter(words, letter)
print(result)