from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua_chave_secreta_aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///marmitaria_web.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelos do banco de dados
class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    preco_custo = db.Column(db.Float, nullable=False)
    preco_venda = db.Column(db.Float, nullable=False)
    quantidade_estoque = db.Column(db.Integer, default=0)
    
    @property
    def lucro_unitario(self):
        return self.preco_venda - self.preco_custo

class Venda(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    produto_id = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Float, nullable=False)
    data_venda = db.Column(db.DateTime, default=datetime.utcnow)
    
    produto = db.relationship('Produto', backref='vendas')

class Compra(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    produto_id = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Float, nullable=False)
    data_compra = db.Column(db.DateTime, default=datetime.utcnow)
    
    produto = db.relationship('Produto', backref='compras')

# Criar banco de dados
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
def dashboard():
    # Estatísticas gerais
    total_produtos = Produto.query.count()
    
    # Valor total em estoque
    produtos = Produto.query.all()
    valor_estoque = sum(p.quantidade_estoque * p.preco_custo for p in produtos)
    
    # Vendas de hoje
    hoje = datetime.now().date()
    vendas_hoje = Venda.query.filter(
        db.func.date(Venda.data_venda) == hoje
    ).all()
    total_vendas_hoje = sum(v.quantidade * v.preco_unitario for v in vendas_hoje)
    
    # Lucro de hoje
    lucro_hoje = 0
    for venda in vendas_hoje:
        produto = venda.produto
        lucro_hoje += venda.quantidade * (venda.preco_unitario - produto.preco_custo)
    
    # Produtos com baixo estoque
    produtos_baixo_estoque = Produto.query.filter(Produto.quantidade_estoque < 10).all()
    
    return render_template('dashboard.html',
                         total_produtos=total_produtos,
                         valor_estoque=valor_estoque,
                         total_vendas_hoje=total_vendas_hoje,
                         lucro_hoje=lucro_hoje,
                         produtos_baixo_estoque=produtos_baixo_estoque)

@app.route('/produtos')
def produtos():
    produtos = Produto.query.all()
    return render_template('produtos.html', produtos=produtos)

@app.route('/produtos/adicionar', methods=['GET', 'POST'])
def adicionar_produto():
    if request.method == 'POST':
        nome = request.form['nome']
        preco_custo = float(request.form['preco_custo'])
        preco_venda = float(request.form['preco_venda'])
        quantidade = int(request.form['quantidade'])
        
        produto = Produto(
            nome=nome,
            preco_custo=preco_custo,
            preco_venda=preco_venda,
            quantidade_estoque=quantidade
        )
        
        db.session.add(produto)
        db.session.commit()
        flash('Marmita adicionada com sucesso!', 'success')
        return redirect(url_for('produtos'))
    
    return render_template('adicionar_produto.html')

@app.route('/produtos/editar/<int:id>', methods=['GET', 'POST'])
def editar_produto(id):
    produto = Produto.query.get_or_404(id)
    
    if request.method == 'POST':
        produto.nome = request.form['nome']
        produto.preco_custo = float(request.form['preco_custo'])
        produto.preco_venda = float(request.form['preco_venda'])
        produto.quantidade_estoque = int(request.form['quantidade'])
        
        db.session.commit()
        flash('Marmita atualizada com sucesso!', 'success')
        return redirect(url_for('produtos'))
    
    return render_template('editar_produto.html', produto=produto)

@app.route('/produtos/excluir/<int:id>')
def excluir_produto(id):
    produto = Produto.query.get_or_404(id)
    db.session.delete(produto)
    db.session.commit()
    flash('Marmita excluída com sucesso!', 'success')
    return redirect(url_for('produtos'))

@app.route('/vendas')
def vendas():
    vendas = Venda.query.order_by(Venda.data_venda.desc()).all()
    produtos = Produto.query.all()
    return render_template('vendas.html', vendas=vendas, produtos=produtos)

@app.route('/vendas/adicionar', methods=['GET', 'POST'])
def adicionar_venda():
    if request.method == 'POST':
        produto_id = int(request.form['produto_id'])
        quantidade = int(request.form['quantidade'])
        preco_unitario = float(request.form['preco_unitario'])
        
        produto = Produto.query.get(produto_id)
        if produto.quantidade_estoque < quantidade:
            flash('Quantidade insuficiente em estoque!', 'error')
            return redirect(url_for('adicionar_venda'))
        
        venda = Venda(
            produto_id=produto_id,
            quantidade=quantidade,
            preco_unitario=preco_unitario
        )
        
        # Atualizar estoque
        produto.quantidade_estoque -= quantidade
        
        db.session.add(venda)
        db.session.commit()
        flash('Venda registrada com sucesso!', 'success')
        return redirect(url_for('vendas'))
    
    produtos = Produto.query.all()
    return render_template('adicionar_venda.html', produtos=produtos)

@app.route('/compras')
def compras():
    compras = Compra.query.order_by(Compra.data_compra.desc()).all()
    produtos = Produto.query.all()
    return render_template('compras.html', compras=compras, produtos=produtos)

@app.route('/compras/adicionar', methods=['GET', 'POST'])
def adicionar_compra():
    if request.method == 'POST':
        produto_id = int(request.form['produto_id'])
        quantidade = int(request.form['quantidade'])
        preco_unitario = float(request.form['preco_unitario'])
        
        compra = Compra(
            produto_id=produto_id,
            quantidade=quantidade,
            preco_unitario=preco_unitario
        )
        
        # Atualizar estoque
        produto = Produto.query.get(produto_id)
        produto.quantidade_estoque += quantidade
        
        db.session.add(compra)
        db.session.commit()
        flash('Compra registrada com sucesso!', 'success')
        return redirect(url_for('compras'))
    
    produtos = Produto.query.all()
    return render_template('adicionar_compra.html', produtos=produtos)

@app.route('/relatorios')
def relatorios():
    # Estatísticas gerais
    total_produtos = Produto.query.count()
    produtos = Produto.query.all()
    valor_estoque = sum(p.quantidade_estoque * p.preco_custo for p in produtos)
    
    # Vendas e lucro do mês
    mes_atual = datetime.now().month
    ano_atual = datetime.now().year
    
    vendas_mes = Venda.query.filter(
        db.extract('month', Venda.data_venda) == mes_atual,
        db.extract('year', Venda.data_venda) == ano_atual
    ).all()
    
    total_vendas_mes = sum(v.quantidade * v.preco_unitario for v in vendas_mes)
    lucro_mes = 0
    for venda in vendas_mes:
        produto = venda.produto
        lucro_mes += venda.quantidade * (venda.preco_unitario - produto.preco_custo)
    
    # Produtos mais vendidos
    produtos_vendidos = db.session.query(
        Produto.nome,
        db.func.sum(Venda.quantidade).label('total_vendido')
    ).join(Venda).group_by(Produto.id).order_by(
        db.func.sum(Venda.quantidade).desc()
    ).limit(5).all()
    
    return render_template('relatorios.html',
                         total_produtos=total_produtos,
                         valor_estoque=valor_estoque,
                         total_vendas_mes=total_vendas_mes,
                         lucro_mes=lucro_mes,
                         produtos_vendidos=produtos_vendidos)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 