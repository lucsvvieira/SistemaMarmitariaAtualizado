# �� Sistema Marmitaria

Sistema web completo para gerenciamento de marmitaria, desenvolvido em Flask com interface moderna e responsiva.

## ✨ Funcionalidades

- **📦 Gerenciamento de Marmitas**: Cadastro, edição e exclusão de marmitas
- **🛒 Controle de Vendas**: Registro de vendas com controle automático de estoque
- **📦 Controle de Compras**: Registro de reposição de estoque
- **📊 Relatórios**: Dashboard com estatísticas e gráficos
- **💰 Cálculo de Lucros**: Cálculo automático de lucros por venda
- **📱 Interface Responsiva**: Design moderno e adaptável a diferentes dispositivos

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7+
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/sistema-marmitaria.git
cd sistema-marmitaria
```

2. **Instale as dependências**
```bash
pip install -r requirements_web.txt
```

3. **Execute o sistema**
```bash
python app.py
```

4. **Acesse no navegador**
```
http://localhost:5000
```

## 📁 Estrutura do Projeto

```
sistema-marmitaria/
├── app.py                 # Aplicação principal Flask
├── requirements_web.txt   # Dependências do projeto
├── README.md             # Documentação
├── .gitignore            # Arquivos ignorados pelo Git
├── templates/            # Templates HTML
│   ├── base.html         # Template base
│   ├── dashboard.html    # Dashboard principal
│   ├── produtos.html     # Lista de marmitas
│   ├── adicionar_produto.html
│   ├── editar_produto.html
│   ├── vendas.html       # Lista de vendas
│   ├── adicionar_venda.html
│   ├── compras.html      # Lista de compras
│   ├── adicionar_compra.html
│   └── relatorios.html   # Relatórios
└── instance/             # Banco de dados SQLite
    └── marmitaria_web.db
```

## 🛠️ Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Banco de Dados**: SQLite com SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **Framework CSS**: Bootstrap 5
- **Ícones**: Font Awesome
- **Gráficos**: Chart.js

## 📊 Funcionalidades Detalhadas

### Dashboard
- Estatísticas em tempo real
- Total de marmitas cadastradas
- Valor total em estoque
- Vendas e lucro do dia
- Alertas de baixo estoque

### Gerenciamento de Marmitas
- Cadastro com nome, preço de custo e venda
- Controle de quantidade em estoque
- Cálculo automático de lucro unitário
- Edição e exclusão de marmitas

### Controle de Vendas
- Registro de vendas por marmita
- Controle automático de estoque
- Histórico completo de vendas
- Cálculo de totais e lucros

### Controle de Compras
- Registro de reposição de estoque
- Histórico de compras
- Atualização automática do estoque

### Relatórios
- Estatísticas mensais
- Marmitas mais vendidas
- Gráficos de vendas vs lucro
- Ações rápidas para navegação

## 🔧 Configuração

O sistema utiliza SQLite como banco de dados, que é criado automaticamente na primeira execução. Não é necessária configuração adicional.

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

Desenvolvido por [Seu Nome]

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

---

⭐ Se este projeto te ajudou, considere dar uma estrela no repositório! 