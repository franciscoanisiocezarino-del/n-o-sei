meme_dict = {
            "cringe": "algo vergonhoso ou constrangedor",
            "brainrot": "alguam coisa sem sentido que crianças acham graça" ,
            "67": "para ser sincero, nem eu sei como descrever isso",
            "ohio": "naverdade ohio é um estado dos estados unidos, se referindo q é um lugar sobrenaturau"
            }

word = input ("digite uma palavra moderna que não saiba oque significa(tudo em letra minuscola")

if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict [word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print("não existe esta palavra, tente outra!")
