sequence = [[0, 1, 0, 1, 0], [0, 1, 0, 1, 0],]

#verifica se tinha um termo ao lado e desmarca se sim.
list_leng = len(sequence[1])

for i in sequence:
    if len[i] == list_leng:
        ram_term = i

    else:
        print(f'lista inválida, o tamanho do termo {sequence.index(i)} difere do tamanho inicial.')
    

#os robôs podem ficar parados?