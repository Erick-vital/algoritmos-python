
def convertidor_numero_romano(numero):

    valor_romano = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500
    }

    if numero in valor_romano:
        print(valor_romano[numero])


convertidor_numero_romano('II')

