'''
This module provides utility functions for string manipulation.
Functions:  
1. capitalize_words(s): Capitalizes the first letter of each word in the string.
2. reverse_string(s): Reverses the given string.
3. word_count(s): Returns the number of words in the string.
'''

def capitalize_words(s):
    return s.title()

def reverse_string(s):
    return s[::-1]

def word_count(s):
    return len(s.split())

if __name__ == "__main__":
    # Test the function
    print("Testing string_utils module:")
    print("Capitalize words: 'hello world' =", capitalize_words("hello world"))
    print("Reverse string: 'hello world' =", reverse_string("hello world"))
    print("Word count: 'hello world' =", word_count("hello world"))