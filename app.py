from flask import Flask, request, render_template, redirect, url_for, session
from sqlalchemy import create_engine, text

app = Flask(__name__)
engine = create_engine("mysql+pymysql://root:mm214161@localhost:3306/Atividades_diarias")

app.secret_key = 'a2343'

def UsuarioRegistrado():
    with engine.begin() as conexao:
        usuario=conexao.execute(text(
            """
            select usu_email from tb_usuario where usu_email=:email
            """
        ),{
            'email':session.get('email')
        })
        email_usado=conexao.execute(text(
            """
            select usu_email from tb_usuario where usu_senha=:senha
            """
        ),{
            'senha':session.get('senha')
        })
        email=usuario.fetchone()
        listEmailUsado=email_usado.fetchall()
        if email==None:
            return False
        elif email!=None:
            for i in range(len(listEmailUsado)):
                if email == listEmailUsado[i]:
                    return True
                else: 
                    return True
            return "SenhaInvalida"
    return True


@app.route('/')
def Inicio():
    return render_template('index.html')


@app.route("/cadastro", methods=["POST","GET"])
def RegistrarUsuario():
    if request.method=="POST":
        session['email']=request.form['form_email']
        session['senha']=request.form['form_senha']
        valores_registrados = UsuarioRegistrado()
        print(valores_registrados,flush=True)
        if valores_registrados==False:
            with engine.begin() as conexao:
                conexao.execute(text(
                    """INSERT INTO tb_usuario VALUES(:email,:senha)"""
                    ),{
                    'email': session.get('email'),
                    'senha': session.get('senha')  
        
                    })
        elif valores_registrados=="SenhaInvalida":
            print("Email em uso")
            return render_template('cadastrar.html')
        else:
            return redirect(url_for('InformarNotas'))
                
    return render_template('cadastrar.html')     
    
    

@app.route("/notas_diarias",methods=["POST","GET"])
def InformarNotas():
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
            return redirect(url_for('ImprimirNotas'))
    else:
        return render_template('registro_notas.html')

@app.route("/impressao_notas", methods=["GET","POST"])
def ImprimirNotas():
    with engine.begin() as conexao:
        resultado=conexao.execute(text(
            """SELECT nt_nota FROM tb_notas where usu_email = :email """
        ),{
            'email': session.get('email')
        })
        dados=resultado.scalars().all()
        impressao=list()
        for i in range(len(dados)):
            impressao.append(dados[i])
        return render_template('imprimir_notas.html',notas=impressao)

    
    return render_template('listar.html')

app.run(host="localhost",port=5000)