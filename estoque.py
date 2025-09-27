# Sistema de Estoque para Varejo - Exemplo Python

class Estoque:
    def __init__(self):
        # Estrutura: {codigo: {"nome": str, "quantidade": int, "preco": float}}
        self.produtos = {}

    def adicionar_produto(self, codigo, nome, quantidade, preco):
        if codigo in self.produtos:
            print(f"Produto com código {codigo} já existe.")
            return
        self.produtos[codigo] = {"nome": nome, "quantidade": quantidade, "preco": preco}
        print(f"Produto '{nome}' adicionado com sucesso.")

    def consultar_produto(self, codigo):
        produto = self.produtos.get(codigo)
        if produto:
            print(f"Código: {codigo} | Nome: {produto['nome']} | Quantidade: {produto['quantidade']} | Preço: R${produto['preco']:.2f}")
        else:
            print(f"Produto com código {codigo} não encontrado.")

    def listar_produtos(self):
        if not self.produtos:
            print("Estoque vazio.")
            return
        print("Produtos em estoque:")
        for codigo, produto in self.produtos.items():
            print(f"- Código: {codigo} | Nome: {produto['nome']} | Quantidade: {produto['quantidade']} | Preço: R${produto['preco']:.2f}")

    def atualizar_produto(self, codigo, nome=None, quantidade=None, preco=None):
        produto = self.produtos.get(codigo)
        if not produto:
            print(f"Produto com código {codigo} não encontrado.")
            return
        if nome: produto['nome'] = nome
        if quantidade is not None: produto['quantidade'] = quantidade
        if preco is not None: produto['preco'] = preco
        print(f"Produto com código {codigo} atualizado.")

    def remover_produto(self, codigo):
        if codigo in self.produtos:
            del self.produtos[codigo]
            print(f"Produto com código {codigo} removido.")
        else:
            print(f"Produto com código {codigo} não encontrado.")

# Exemplo de uso
if __name__ == '__main__':
    estoque = Estoque()
    # Adicionando produtos
    estoque.adicionar_produto(1001, "Camiseta", 50, 39.90)
    estoque.adicionar_produto(1002, "Calça Jeans", 30, 99.90)

    # Listando produtos
    estoque.listar_produtos()

    # Consultando produto específico
    estoque.consultar_produto(1001)

    # Atualizando produto
    estoque.atualizar_produto(1002, quantidade=25)

    # Removendo produto
    estoque.remover_produto(1001)

    # Listando novamente
    estoque.listar_produtos()