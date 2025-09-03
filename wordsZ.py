meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "XD": "Una forma extraña de reírse",
    "YETS": "Una manera de decir que sí con amigos"
}

word = input("Escribe una palabra que no entiendas: ").upper()

if word in meme_dict.keys():
    print("El significado es:", meme_dict[word])
else:
    print("No se logra encontrar la palabra")
