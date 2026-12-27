original_phrase = 'съешь же ещё этих мягких французских булок да выпей чаю'
uniq_chars = set(original_phrase)
uniq_chars.discard(' ')
uniq_chars_count = len(uniq_chars)

print(uniq_chars_count)
