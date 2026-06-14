while True:
    try:
        comando = str(input("Digite qual função quer utilizar, help para uma lista de comandos e break para parar: "))

    except ValueError:
        print ("Escreva um comando válido ou help para uma lista de comandos.")

    if  comando == "criptografar":
        
        usuario_frases = []

        print ("colocar aqui uma lista de criptografias. ")

        criptografia = input("Escolha seu tipo de criptografia deseajda: ")

        if criptografia == "separar letras em variáveis":
            print("a")

        if criptografia == "escolher frase":
            try:
                nova_frase = str(input("digite uma frase que ela será adicionada a sua lista de frases do usuário: ")) 
                usuario_frases.append(nova_frase)

                print(usuario_frases)

            except ValueError:
                print("Erro, por favor digite uma frase ou palavra válida.")

        if criptografia == 'pass':
            pass


            
    if comando == "help":
        print()
    if comando == "break":
        break