

def char_frequency(s):
    frequency = {}

    for char in s:
        if char != " ":
            if char in frequency:
                frequency[char] += 1
            else:
                frequency[char] = 1

    return frequency


print(char_frequency("hello world"))