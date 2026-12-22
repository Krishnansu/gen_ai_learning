def capitalize_words(text):
    length=len(text)
    for i in range(length):
        if i==0 or text[i-1]==" " or text[i-1]=="\n":
            text=text[:i]+text[i].upper()+text[i+1:]
    return text

def reverse_string(text):
    return text[::-1]

def word_count(text):
    words=text.split()
    return len(words)