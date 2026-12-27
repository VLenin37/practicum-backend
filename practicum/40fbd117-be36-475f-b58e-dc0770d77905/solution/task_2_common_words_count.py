def find_common_words_count(first_string, second_string):
    first_words = set(first_string.split())
    second_words = set(second_string.split())
    common_words = first_words & second_words
    return len(common_words)


phrase_1 = 'кот зол как лев дай мне сыр дай мне суп'
phrase_2 = 'кто ест сыр тот кот кто ест суп тот нет'

common_words_count = find_common_words_count(phrase_1, phrase_2)
print('Общих уникальных слов в предложениях:', common_words_count)
