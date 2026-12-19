meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное"
            }

for range(5):
    word = input("Введите непонятное слово (большими буквами!): ")
        if word in meme_dict:
            print(meme_dict[word])
        else:
            meaning = input('Введите значение слова')
            meme_dict[word] = meaning
print(meme_dict)
