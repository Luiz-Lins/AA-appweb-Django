from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Produto")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço (R$)")
    disponivel = models.BooleanField(default=True, verbose_name="Disponível para Venda")

    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"


class Pedido(models.Model):
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('PREPARANDO', 'Preparando na Cozinha'),
        ('PRONTO', 'Pronto para Retirada / Entrega'),
        ('CONCLUIDO', 'Concluído'),
    ]

    cliente_nome = models.CharField(max_length=150, verbose_name="Nome do Cliente")
    telefone = models.CharField(max_length=20, verbose_name="Telefone / WhatsApp")
    data_pedido = models.DateTimeField(auto_now_add=True, verbose_name="Data do Pedido")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDENTE', verbose_name="Status")
    
  
    produtos = models.ManyToManyField(Produto, through='ItemPedido', verbose_name="Produtos")

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente_nome} ({self.status})"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, verbose_name="Pedido")
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, verbose_name="Produto")
    quantidade = models.PositiveIntegerField(default=1, verbose_name="Quantidade")
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço Unitário")

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome} (Pedido #{self.pedido.id})"