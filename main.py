from chamada_llm import analisar_resenha

lista_resenhas = []

with open('resenha_chatgpt.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        lista_resenhas.append(linha.strip())

lista_resenhas_json = []

for resenha in lista_resenhas:
    resenha_dict = analisar_resenha(resenha)
    lista_resenhas_json.append(resenha_dict)


def contar_e_juntar(lista_de_dicionarios):
    total_positiva = 0
    total_negativa = 0
    total_neutra = 0

    for dicionario in lista_de_dicionarios:
        if dicionario['avaliacao'] == 'Positiva':
            total_positiva += 1
        elif dicionario['avaliacao'] == 'Negativa':
            total_negativa += 1
        else:
            total_neutra += 1
    
    textos_unidos = "#####".join(lista_de_dicionarios)

    return total_positiva, total_negativa, total_neutra, textos_unidos
