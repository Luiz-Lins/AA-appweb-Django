from django.shortcuts import render, redirect
from .models import Produto, Pedido, ItemPedido

def cardapio_view(request):
    # Se o método for POST, o cliente enviou o formulário de pedido
    if request.method == 'POST':
        cliente_nome = request.POST.get('cliente_nome')
        telefone = request.POST.get('telefone')
        
        # Cria o pedido principal
        pedido = Pedido.objects.create(cliente_nome=cliente_nome, telefone=telefone)
        
        # Pega os produtos e quantidades enviados pelo formulário
        produtos_ids = request.POST.getlist('produto_id')
        
        for p_id in produtos_ids:
            quantidade = int(request.POST.get(f'qtd_{p_id}', 1))
            if quantidade > 0:
                produto = Produto.objects.get(id=p_id)
                # Cria a classe associativa ItemPedido ligando o produto ao pedido
                ItemPedido.objects.create(
                    pedido=pedido,
                    produto=produto,
                    quantidade=quantidade,
                    preco_unitario=produto.preco
                )
        
        return render(request, 'core/sucesso.html', {'pedido': pedido})

    # Se for GET, apenas exibe os produtos disponíveis
    produtos = Produto.objects.filter(disponivel=True)
    return render(request, 'core/cardapio.html', {'produtos': produtos})