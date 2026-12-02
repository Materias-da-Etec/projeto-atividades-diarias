from flask import Flask, request, render_template, redirect, url_for, session
from sqlalchemy import create_engine, text

app = Flask(__name__)
engine = create_engine("mysql+pymysql://root:mm214161@localhost:3306/Atividades_diarias")

app.secret_key = 'a2343'

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/cadastro", methods=["POST","GET"])
def teste():
    if request.method=="POST":
        session['email']=request.form['form_email']
        session['senha']=request.form['form_senha']

        try:
            with engine.begin() as conexao:
                   conexao.execute(text(
                    """INSERT INTO tb_usuario VALUES(:email,:senha)"""
                    ),{
                    'email': session.get('email'),
                    'senha': session.get('senha')  
                    })
        except:
            return redirect(url_for('informar_dados'))
    return render_template('cadastro.html')     
    
    

@app.route("/dados",methods=["POST","GET"])
def informar_dados():
    if request.method=="POST":
        dados_nota=request.form['form_notas']
        with engine.begin() as conexao:

            conexao.execute(text(
            """
                INSERT INTO tb_notas(nt_nota,usu_email) VALUES(:nota,:email)
            """
            ),{
                'nota': dados_nota,
                'email': session.get('email')
            })
            return redirect(url_for('mostrar_dados'))
    else:
        return render_template('dados.html')

@app.route("/listagem_dados", methods=["GET","POST"])
def mostrar_dados():
    with engine.begin() as conexao:
        resultado=conexao.execute(text(
            """SELECT nt_nota FROM tb_notas where usu_email = :email """
        ),{
            'email': session.get('email')
        })
        dados= resultado.fetchall()
        return f"<p>{dados}</p>"

    
    return render_template('listar.html')

app.run(host="localhost",port=5000)