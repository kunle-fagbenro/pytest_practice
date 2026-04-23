
def time_manager(text):
    word_count = len(text.split())
    print(word_count)
    reading_time = (word_count/200)
    return f"The reading time to read this text is {reading_time} minute(s)"