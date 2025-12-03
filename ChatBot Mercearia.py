opcao = -1
#Menu Principal
while opcao != 0:
    opcao = int(input('\n🛒 Mercearia NB agradece seu contato!''\nEscolha uma opção:'
                      '\n1 - 📝 Pedidos'
                      '\n2 - 🚚 Informações sobre entregas'
                      '\n3 - 📱💬 Receber promoções'
                      '\n0 - ❌ Sair\n'))
    if opcao == 0:
        print("Agradecemos o contato!")
        break
    if opcao not in [1,2,3]:
        print("❌ Opção Invalida! Escolha uma opção válida")
        continue

    #1-Pedidos
    if opcao == 1:
        print("📝 Pedidos")
        nome = input("Olá! Qual o seu nome?\n")
        telefone = input("Qual o seu telefone?\n")

        #1-Pedidos-Entrega ou Retirada
        print("😃 Bem-Vindo(a)", nome)
        data = -1
        while data not in [0,1,2]:
            data = int(input("🚚 O seu pedido será para:\n1-Entrega\n2-Retirada\n0-🛒 Voltar ao Menu\n"))
            if data == 0:
                break
            elif data != 1 and data != 2 and data != 0:
                print("❌ Opção Invalida")
                continue
            # Escolheu entrega
            if data == 1:
                entrega = -1
                voltar_menu = False
                endereco = input("📍 Qual o seu endereco?\n")
                while entrega not in [0, 1, 2]:
                    entrega = int(input("📅 Escolha quando entregar:\n1-Hoje\n2-Agendar\n0-🛒 Voltar ao Menu\n"))
                    if entrega == 0:
                        voltar_menu = True #Flag para voltar ao menu
                        break
                    if entrega == 1:
                        print(f"✅ Combinado {nome}! Vamos te entregar hoje!\n")
                        break
                    elif entrega == 2:
                        agendamento = input("📅 Escolha a data: (dd/mm)\n")
                        print(f"✅ Perfeito!{nome}! \n📅 O seu pedido será entregue no dia {agendamento}")
                        break
                    elif entrega != 1 and entrega != 2:
                        print("❌ Opção Invalida")
                        continue
                if voltar_menu: #ativando a flag
                    break
            # Escolheu retirar
            elif data == 2:
                print(f"✅ Perfeito!{nome}\nVocê pode retirar seu pedido até as 20:00."
                      f"\nEnviaremos uma mensagem no número:📞 {telefone} para te avisar.\n")
            # Fazendo os Pedidos no caso de Retirada e Entrega
            if (data == 1) or (data == 2):
                pedidos = [] #criando lista dos pedidos
                valorfinalacougue = 0
                valorfinalpadaria = 0
                valorfinalmercearia = 0
                opcao1 = -1
                voltar_menu = False
                valorcarne = 0
                print("Setores de Compras 🏬")
                while True:
                    opcao1 = int(input('🏬 Qual setor deseja fazer o pedido:'
                                          '\n1 - 🥩 Açougue' 
                                          '\n2 - 🥖 Padaria'
                                          '\n3 - 🛍️ Mercearia'
                                          '\n0 - 🛒 Voltar ao Menu\n'))
                    if opcao1 == 0:
                        voltar_menu = True
                        break
                    if opcao1 !=1 and opcao1 !=2 and opcao1 !=3:
                        print("❌ Opção Invalida")
                        continue
                    #Setor Açougue
                    if opcao1 == 1:
                        acougue = -1
                        valorproduto = 0
                        print("Você escolheu o setor de Açougue 🥩")
                        #Carnes Disponiveis
                        acougue = int(input(
                                'Qual carne deseja:\n'
                                '\n1-Picanha 500g - 29,99bdj'
                                '\n2-Contra File 500g - 21,99bdj'
                                '\n3-Acem 500g - 16,99bdj'
                                '\n4-Cupim 500g - 24,99bdj'
                                '\n5-Alcatra 500g - 21,99bdj'
                                '\n0-Voltar ao setores\n'))

                        if acougue not in [0, 1, 2, 3, 4, 5]:
                            print("❌ Opção Invalida!\n🏬 Voltando ao Setores")
                            continue
                        if acougue == 0:
                            continue
                        #Atribuindo os valores as carnes - Nome e Preço
                        if acougue == 1:
                            carne = 'Picanha - Bandeja de 500g'
                            valorcarne = 29.99
                        if acougue == 2:
                            carne = 'Contra-File - Bandeja de 500g'
                            valorcarne = 21.99
                        if acougue == 3:
                            carne = 'Acem - Bandeja de 500g'
                            valorcarne = 16.99
                        if acougue == 4:
                            carne = 'Cupim - Bandeja de 500g'
                            valorcarne = 24.99
                        if acougue == 5:
                            carne = 'Alcatra - Bandeja de 500g'
                            valorcarne = 21.99

                        #Atribuindo os cortes as carnes
                        corte = 0
                        while corte not in [1, 2, 3]:
                            corte = int(input("Como deseja cortar:\n"
                                              "1-Bife\n"
                                              "2-Bife para grelha\n"
                                              "3-Picado em cubo\n"))
                            if corte == 1:
                                cortenome = 'Bife'
                            if corte == 2:
                                cortenome = 'Bife para Grelha'
                            if corte == 3:
                                cortenome = 'Picado'
                        #Quantidade de carne
                        quantCarne = int(input("Informe a quantidade (digite somente numeros): \n"))

                        # calcula o valor de um item multiplicado pela quantidade
                        valorproduto = valorcarne * quantCarne
                        # valor acumulado da Açougue
                        valorfinalacougue = valorfinalacougue + valorproduto
                        # Lista Açougue#
                        pedido = {
                                    "setor": "Açougue",
                                    "carne": carne,
                                    "corte": cortenome,
                                    "quantidade": quantCarne,
                                    "valor unitario": valorcarne,
                                    "valor total": valorproduto,
                                    "valor final": valorfinalacougue
                        }
                        pedidos.append(pedido)
                        #Setor Padaria
                    elif opcao1 == 2:
                        valorquitanda = 0
                        print("Você escolheu o setor de Padaria 🥖")
                        #Produtos disponiveis na padaria
                        padaria = int(input("Qual produto deseja:\n"
                                            "1-Pão Frances - 0,60und\n"
                                            "2-Bolo - 5,00und\n"
                                            "3-Salgados - 6,00und\n"
                                            "0-Voltar aos Setores\n"))

                        if padaria == 0:
                            continue
                        if padaria not in [1,2,3]:
                            print("❌ Opção Invalida!\nVoltando ao Setores")
                            continue
                        #Atribuindo os nome e preços e as quantidades individualmente dos produtos
                        if padaria == 1:
                            produto = 'Pão Francês'
                            valorquitanda = 0.60
                            saborproduto = 'Pão'

                        elif padaria == 2:
                            produto = 'Bolo'
                            valorquitanda = 5.00
                            sabor = int(input("Qual sabor:\n"
                                              "1-Coco\n"
                                              "2-Chocolate\n"
                                              "3-Laranja\n"))
                            if sabor == 1:
                                saborproduto = 'Coco'
                            if sabor == 2:
                                saborproduto = 'Chocolate'
                            if sabor == 3:
                                saborproduto = 'Laranja'

                        elif padaria == 3:
                            produto = 'Salgados'
                            valorquitanda = 6.00
                            salgado = int(input("Escolha o salgado:\n"
                                                "1-Americano Presuno e Queijo\n"
                                                "2-Americano Salsicha\n"
                                                "3-Hamburguer\n"
                                                "4-Empada Frango\n"))
                            if salgado == 1:
                                saborproduto = 'Americano Presunto e Queijo'
                            if salgado == 2:
                                saborproduto = 'Americano Salsicha'
                            if salgado == 3:
                                saborproduto = 'Hamburguer'
                            if salgado == 4:
                                saborproduto = 'Empada Frango'
                        quant = int(input("Informe a quantidade (digite somente numeros): \n"))
                        valorproduto = valorquitanda * quant
                        #valor acumalado da padaria
                        valorfinalpadaria = valorfinalpadaria + valorproduto
                        # Lista Padaria#
                        pedido = {
                                "setor": "Padaria",
                                "produto": produto,
                                "sabor": saborproduto,
                                "quantidade": quant,
                                "valor unitario": valorquitanda,
                                "valor total": valorproduto,
                                "valor final": valorfinalpadaria
                        }
                        pedidos.append(pedido)
                    #Setor Mercearia
                    if opcao1 == 3:
                        mercearia = -1
                        valormercearia = 0
                        valorproduto = 0
                        #Produtos disponiveis na Mercearia
                        print("Você escolheu o setor de Mercearia 🛍️")
                        mercearia = int(input("Qual produto deseja:\n"
                                              "1-Arroz\n"
                                              "2-Feijão\n"
                                              "3-Óleo de Soja\n"
                                              "4-Açucar\n"
                                              "0-🏬 Voltar aos Setores\n"))
                        if mercearia == 0:
                            continue
                        if mercearia not in [1, 2, 3,4]:
                            print("❌ Opção Invalida!\n🏬 Voltando ao Setores")
                            continue
                        #Atribuindo os nome e preços e as quantidades individualmente dos produtos
                        elif mercearia == 1:
                            produto = 'Arroz'
                            marca = int(input("Qual a marca:\n"
                                              "1-Cristal 5Kg - 29,99\n"
                                              "2-Califórnia 5Kg - 24,99\n"
                                              "3-Safra 5Kg - 14,99\n"))
                            if marca == 1:
                                marcaproduto = 'Cristal 5Kg'
                                valormercearia = 29.99
                            if marca == 2:
                                marcaproduto = 'Califórnia 5Kg'
                                valormercearia = 24.99
                            if marca == 3:
                                marcaproduto = 'Safra 5Kg'
                                valormercearia = 14.99
                            quant = int(input("Informe a quantidade (digite somente numeros): \n"))

                        elif mercearia == 2:
                            produto = 'Feijão'
                            marca = int(input("Qual a marca:\n"
                                              "1-Cristal 1Kg - 9,99\n"
                                              "2-Califórnia 1Kg - 6,99\n"
                                              "3-Barão 1kg - 8,99\n"))
                            if marca == 1:
                                marcaproduto = 'Cristal 1Kg'
                                valormercearia = 9.99
                            if marca == 2:
                                marcaproduto = 'Califórnia 1Kg'
                                valormercearia = 6.99
                            if marca == 3:
                                marcaproduto = 'Barão 1Kg'
                                valormercearia = 8.99
                            quant = int(input("Informe a quantidade (digite somente numeros): \n"))

                        elif mercearia == 3:
                            produto = 'Óleo de Soja'
                            marca = int(input("Qual a marca:\n"
                                              "1-Soya 900ml - 6,99\n"
                                              "2-Vila Velha 900ml - 7,99\n"
                                              "3-Liza 900ml - 8,99\n"))
                            if marca == 1:
                                marcaproduto = 'Soya 900ml'
                                valormercearia = 6.99
                            if marca == 2:
                                marcaproduto = 'Vila Velha 900ml'
                                valormercearia = 7.99
                            if marca == 3:
                                marcaproduto = 'Liza 900ml'
                                valormercearia = 8.99
                            quant = int(input("Informe a quantidade (digite somente numeros): \n"))


                        elif mercearia == 4:
                            produto = 'Açucar'
                            marca = int(input("Qual a marca:\n"
                                              "1-Íbia 1Kg - 3,99\n"
                                              "2-Íbia 2Kg - 7,99\n"
                                              "3-Íbia 5kg - 14,99\n"))
                            if marca == 1:
                                marcaproduto = 'Íbia 1Kg'
                                valormercearia = 3.99
                            if marca == 2:
                                marcaproduto = 'Íbia 2Kg'
                                valormercearia = 7.99
                            if marca == 3:
                                marcaproduto = 'Íbia 5Kg'
                                valormercearia = 14.99
                            quant = int(input("Informe a quantidade (digite somente numeros): \n"))
                        valorproduto = valormercearia * quant
                        #valor acumulado da Mercearia
                        valorfinalmercearia = valorfinalmercearia + valorproduto
                        # Lista Padaria#
                        pedido = {
                            "setor": "Mercearia",
                            "produto": produto,
                            "marca": marcaproduto,
                            "quantidade": quant,
                            "valor unitario":valormercearia,
                            "valor total": valorproduto,
                            "valor final": valorfinalmercearia
                        }
                        pedidos.append(pedido)
                    #Subtotal geral do pedido
                    for item in pedidos:
                        if item["setor"] == "Açougue":
                            print(
                                f" 🥩 {item['setor']} - {item['carne']} ({item['corte']}) - {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                        elif item["setor"] == "Padaria":
                            print(
                                f"🥖 {item['setor']} - {item['produto']} - {item['sabor']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                        elif item["setor"] == "Mercearia":
                            print(
                                f"🛍️ {item['setor']} - {item['produto']} - {item['marca']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")
                    print(f"Subtotal: R$ {valorfinalpadaria+valorfinalacougue+valorfinalmercearia:.2f}")
                    #Opção para adicionar outro item ou finalizar

                    continuar = input("\n➕ Deseja adicionar outro item? (s/n): ").lower()
                    if continuar != "s":
                        break
            if voltar_menu:  # se a flag foi ativada
                break
            while True:
                # Dicionário dos Pedidos#
                print("\n🏷️ Resumo do seu pedido:")
                for i, item in enumerate(pedidos, start=1):
                    if item["setor"] == "Açougue":
                        print(
                            f" {i} - {item['setor']} - {item['carne']} ({item['corte']}) - {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                    elif item["setor"] == "Padaria":
                        print(
                            f" {i} - {item['setor']} - {item['produto']} - {item['sabor']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                    elif item["setor"] == "Mercearia":
                        print(
                            f" {i} - {item['setor']} - {item['produto']} - {item['marca']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")
                valorTotal = sum(item['valor total'] for item in pedidos)
                print(f"\n💵 Valor Final: R$ {valorTotal:.2f}")

                #Remover Item
                while True:
                    opcaoRemover = input("\n❌ Deseja remover um item? (s/n): ").lower()
                    if opcaoRemover == "s":
                        remover = int(input("Digite o número do item que deseja remover: "))
                        if 1 <= remover <= len(pedidos):
                            itemRemovido = pedidos.pop(remover-1)
                            print("❌ Produto excluído do pedido")
                            valorTotal = sum(item["valor total"] for item in pedidos)
                            print("\n🏷️ Resumo do seu pedido:")
                            for i, item in enumerate(pedidos, start=1):
                                if item["setor"] == "Açougue":
                                    print(
                                        f" {i} - {item['setor']} - {item['carne']} ({item['corte']}) - {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                                elif item["setor"] == "Padaria":
                                    print(
                                        f" {i} - {item['setor']} - {item['produto']} - {item['sabor']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")

                                elif item["setor"] == "Mercearia":
                                    print(
                                        f" {i} - {item['setor']} - {item['produto']} - {item['marca']} -  {item['quantidade']} - {item['valor unitario']:.2f} - {item['valor total']:.2f}")
                            valorTotal = sum(item['valor total'] for item in pedidos)
                            print(f"\n💵 Valor Atualizado: R$ {valorTotal:.2f}")
                            if not pedidos:  # Se todos os itens forem removidos
                                print("\nSeu pedido ficou vazio.")
                                break
                        else:
                            print("❌ Produto não existe, tente novamente.")
                    elif opcaoRemover == "n":
                        print("\n✅ Pedido Confirmado!")
                        break
                    else:
                        print("❌ Opção inválida, digite 's' ou 'n'.")

                            # Sai do while externo se já confirmou
                if opcaoRemover == "n" or not pedidos:
                    break
            sair_programa = False
            if data == 1:  # entrega

                print(f"📍 Entrega no endereço: {endereco}")
                pagamento = int(input("Escolha uma forma de pagamento: \n1-💵 Dinheiro\n2-🟢 Pix\n3-💳 Cartão\n0-❌ Cancelar\n"))

                if pagamento == 0:
                    print("❌ Pedido cancelado.")
                    continue  # volta pro resumo de pedidos
                elif pagamento == 1:
                    print(f"💵 Valor Total:{valorTotal:.2f}")
                    dinheiro = float(input("💵 Digite o valor em dinheiro: "))
                    while dinheiro < valorTotal:
                        print("❌ Valor insuficiente! Pedido não concluído.")
                        dinheiro = float(input("💵 Digite o valor em dinheiro: "))
                        continue  # volta pro resumo de pedidos
                    else:
                        troco = dinheiro - valorTotal
                        print(f"💵 Seu troco será: R$ {troco:.2f}")
                        print("✅ Pedido concluído com sucesso!\nAgradecemos a preferência!")
                        sair_programa = True
                        break  # finaliza de vez
                elif pagamento == 2:
                    print("🟢 Pix: 04740432\nFavor enviar o comprovante para finalizar pedido\nAgradecemos a preferência!")
                    sair_programa = True
                    break
                elif pagamento == 3:
                    print("💳 Perfeito, levaremos a máquina até você\nAgradecemos a preferência!")
                    sair_programa = True
                    break
                else:
                    print("❌ Opção inválida!")
                    continue

            elif data == 2:
                print("✅ Pedido concluído com sucesso!\nLogo estará disponível para retirada\nAgradecemos a preferência!")
                sair_programa = True
                break
        if sair_programa:
            break

    if opcao == 2:
        sair_programa = False
        while True:
            print('🚚 Informações sobre entregas')
            print("Confira nossos horarios de entregas:\n"
                "⏰ Segunda a sexta: 09:00 as 17:00\n"
                "⏰ Sabádo: 08:00 as 13:00\n")
            voltar = input("Voltar ao Menu Principal? (s/n): ").lower()
            if voltar == "s":
                break
            if voltar == "n":
                print("Agradecemos o contato!")
                sair_programa = True
                break
        if sair_programa:
            break

    if opcao == 3:
        print("3 - 📱💬 Receber promoções")
        sair_programa = False
        voltar_menu = False
        while True:
            print("📱💬 Enviamos promoções todos os dias via Whatsapp\n"
                  "Deixe seu número que nos o incluiremos na nossa lista de transmissão")
            cadastrarTelefone = input("Cadastrar Telefone? (s/n): ").lower()

            if cadastrarTelefone == "s":
                telefone = input("Digite o telefone: ")
                print("📱 Número cadastrado com sucesso!")

            elif cadastrarTelefone == "n":
                print("Ok, sem problemas!")

            else:
                print("Opção inválida, digite 's' ou 'n'")
                continue  # volta para perguntar de novo

            # Pergunta se volta ao menu ou encerra
            voltar = input("Voltar ao Menu Principal? (s/n): ").lower()
            if voltar == "s":
                break  # sai do while voltar
            elif voltar == "n":
                print("Agradecemos o contato!")
                sair_programa = True
                break
            else:
                print("Opção inválida, digite 's' ou 'n'")

        if sair_programa:
            break  # sai do programa

