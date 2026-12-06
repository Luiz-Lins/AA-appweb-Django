# AA-appweb-Django

O Objetivo desse repositório é o desenvolvimento de uma aplicação web com Django para conclusão da Atividade Ativa da matéria de construção de Backend.

# 🥖 Sistema Web - Padaria da Maria (Django)

Projeto desenvolvido para a disciplina de Construção de backend, utilizando Python e o framework Django (arquitetura MTV). A aplicação tem como objetivo digitalizar o atendimento da padaria, reduzindo filas presenciais e permitindo que os clientes visualizem o cardápio e realizem pedidos online, enquanto a gestão acompanha tudo pelo painel administrativo.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Django 6.1**
- **SQLite3** (Banco de dados padrão para desenvolvimento)
- **HTML5 / CSS3**

---

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:

- [Git](https://git-scm.com/)
- [Python 3.10+](https://www.python.org/)

---

## 🚀 Passo a Passo para Executar o Projeto

### 1. Clonar o Repositório

Abra o terminal e clone este projeto para sua máquina local:

````bash
git clone <https://github.com/Luiz-Lins/AA-appweb-Django.git>
cd AA-appweb-Django

### 3. Instalar as Dependências
Com o ambiente virtual ativo, instale o Django e os demais pacotes listados no arquivo `requirements.txt`:
```bash
pip install -r requirements.txt

### 4. Aplicar as Migrações do Banco de Dados
Crie as tabelas necessárias no banco de dados SQLite local executando:
```bash
python manage.py migrate

### 5. Criar um Superusuário (Para Acesso ao Painel Administrativo)
Para cadastrar novos produtos (pães, bolos, etc.) e gerenciar os pedidos recebidos, crie uma conta de administrador:
```bash
python manage.py createsuperuser

### 6. Iniciar o Servidor de Desenvolvimento
Inicie a aplicação localmente:
```bash
python manage.py runserver


````
