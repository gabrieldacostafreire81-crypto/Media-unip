np1 = float(input('Nota da NP1: '))
np2 = float(input('Nota da NP2: '))
pim = float(input('Nota do PIM: '))

media = ((np1 * 4) + (np2 * 4) + (pim * 2)) / 10
print(f'Média da Disciplina (MD): {media:.2f}')

# Arredondamento da MD
if 6.7 <= media < 7:
    media = 7.0
    print(f'MD arredondada para: {media}')

# Se MD ≥ 7 → aprovado direto
if media >= 7:
    print('Aprovado sem exame.')
    quit()

print('Você está de exame.')

exame = float(input('Nota do Exame: '))
mf = (media + exame) / 2
print(f'Média Final (MF): {mf:.2f}')

# Arredondamento da MF
if 4.75 <= mf < 5:
    mf = 5.0
    print(f'MF arredondada para: {mf}')

# Resultado final
if mf >= 5:
    print('Aprovado no exame.')
else:
    print('Reprovado.')
