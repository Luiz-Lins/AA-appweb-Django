from django.contrib import admin
from .models import Produto, Pedido, ItemPedido

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'preco', 'disponivel')
    list_filter = ('disponivel',)
    search_fields = ('nome',)


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 1  # Linhas em branco para adicionar produtos ao pedido


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente_nome', 'telefone', 'data_pedido', 'status')
    list_filter = ('status', 'data_pedido')
    search_fields = ('cliente_nome', 'telefone')
    inlines = [ItemPedidoInline]