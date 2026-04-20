import urllib.parse
import pyperclip


url_encoded = input("Введи посилання: ")


url_decoded = urllib.parse.unquote(url_encoded)


print("\nРезультат:")
print(url_decoded)


pyperclip.copy(url_decoded)

print("\nСкопійовано в буфер обміну ✅")