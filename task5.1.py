import re


def is_ukrainian(word):
    return re.search(r'[а-щА-ЩЬьЮюЯяЄєІіЇїҐґ]', word) is not None



def custom_sort(words):
    return sorted(words, key=lambda w: (
        0 if is_ukrainian(w) else 1,  
        w.lower()                     
    ))



with open("text1.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("=== ОРИГІНАЛ ===")
print(text)


words = re.findall(r'\b[\w_]+\b', text)


sorted_words = custom_sort(words)

print("\n=== ВІДСОРТОВАНО ===")
print(sorted_words)