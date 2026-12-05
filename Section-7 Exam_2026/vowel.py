def count_num_vowel(text):
    vowel = 'a', 'e', 'i', 'o', 'u'
    count = 0

    for i in text.lower():
        if i in vowel:
            count += 1

    return count


text = input("Enter a text: ")
count = count_num_vowel(text)
print("Total vowels:", count)