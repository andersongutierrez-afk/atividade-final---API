from conexao import conectar_banco

#Função de adicionar produtos
def cadastrar_produto(nome, categoria, preco, quantidade):
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("""
                INSERT INTO produtos(nome, categoria, preco, quantidade) VALUES (%s, %s, %s, %s)
                           """, (nome, categoria, preco, quantidade))
            conexao.commit()
            print(f"Produto '{nome}' cadastrado com sucesso!")
            cursor.close()
        except Exception as erro:
            print(f"Erro ao cadastrar o produto {erro}")
        finally:
            conexao.close()

#Função de listar tudo
def listar_todos():
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute(
                """SELECT * FROM produtos"""
            )
            resultado = cursor.fetchall()
            return resultado
        except Exception as erro:
            print(f"Erro ao listar {erro}")
        finally:
            conexao.close()


#Função de atualizar preço e quantidade

def atualizar_preço_e_quantidade(id_produto, novo_preço=None, nova_quantidade=None):
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()

            #atualizar apenas o preço
            if novo_preço is not None:
                cursor.execute(""" UPDATE produto set preço= ? WHERE id = ? """, (novo_preço, id_produto))

            #atualizar apenas a quantidade
            if nova_quantidade is not None:
                cursor.execute("""UPDATE produtos SET quantidade = ?  WHERE id = ?""", (nova_quantidade, id_produto))

            conexao.commit()
            print("produto atualizado com sucesso!")

        except Exception as erro:
            print(f"Erro ao atualizar: {erro}")

        finally:
            conexao.close()


#função de exluir produto
def excluir_produto(id_produto):
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("""DELETE FROM produtos WHERE id = ? """, (id_produto))

            conexao.commit()

            #verificar se algo foi apagado
            if cursor.rowcount > 0:
                print("produto excluido com sucesso!")
            else:
                print("nenhum produto encontrado com esse id.")

        except Exception as erro:
            print(f"erro ao excluir: {erro} ")

        finally:
            conexao.close()

#Função de Mostrar valor total em estoque
def valor_total():
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("""
                SELECT SUM (preco * quantidade) FROM produtos
            """)
            total = cursor.fetchall()[0]
            return total
        except Exception as erro:
            return f"Não é possivel mostrar o valor total"
        finally:
            conexao.close()

#print(valor_total())          

