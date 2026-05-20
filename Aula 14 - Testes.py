def sobreNomeNaOrdem(nome, sobrenome1, sobrenome2 ):
    if len(sobrenome2) > len(sobrenome1):
        return nome + ' ' + sobrenome1 + ' ' + sobrenome2
    else:
        return nome + ' ' + sobrenome2 + ' ' + sobrenome1

print(sobreNomeNaOrdem("Jose", 'Dias', 'Saraiva'))
print(sobreNomeNaOrdem("Joao", 'Madureira', 'Silva'))