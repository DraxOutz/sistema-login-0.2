from flask import Flask, render_template, request, session
from datetime import datetime, timedelta
import os

base_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, '..', 'front-end'),  # aponta para front-end
    static_folder=os.path.join(base_dir, '..', 'static')        # aponta para static
)

app.secret_key = 'sua-chave-secreta'  # ESSENCIAL para session funcionar

tentativas_restantes = 5

@app.route('/')

def PaginaDoBanco():
    return render_template('login.html')

def home():
    return render_template('login.html')

mensagens = {
    0: "Senha deve conter pelo menos 8 caracteres, uma letra maiúscula, uma minúscula e um número.",
    1: "Usuário já existe.",
    2: "As senhas não coincidem.",
    3: "Usuário registrado com sucesso!",
    4: "Esse usuário não existe.",
    5: f"Senha incorreta, tente novamente, tentativas restantes:",
    6: "Senha correta",
    7: "CPF inválido",
    8: "O usuário precisa ser maior de 18 anos",

    # Pode adicionar outras mensagens aqui
}

from login_utils import LoginPrincipal,RegistroPrincipal, CriarUsuario

@app.route('/registrar', methods=['GET', 'POST'])
def pagina_registro():
    if request.method == 'POST':
        
        nome = request.form['cpf']
        senha = request.form['senha']
        senha2 = request.form['senha2']
        data = request.form['dataNascimento']

        # Aqui você pode fazer validações (senha igual, etc.)
        # return render_template('login.html', Erro="Mensagem de erro")

        can = RegistroPrincipal(nome,senha,senha2,data)
        erro_msg = mensagens.get(can, "Erro desconhecido") 
        
        print(can) 

        if can != 3:
          print("Erro")
          return render_template('registrar.html', Erro=erro_msg)
        elif can == 3:
         CriarUsuario(nome,senha)
         PaginaDoBanco()
         print('Sucesso')

    # Se for GET (abrir a página)
    return render_template('registrar.html')


@app.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():

    nome = request.form['cpf']
    senha = request.form['senha']
    print(nome,senha) #Receber os dados no terminal
  
    can = LoginPrincipal(nome,senha)
    erro_msg = mensagens.get(can, "Erro desconhecido")

    print(can)

    if 'tentativas_restantes' not in session:
        session['tentativas_restantes'] = 5  # Inicializa

    if session['tentativas_restantes'] <= 0:
     session['bloqueado_ate'] = (datetime.now() + timedelta(minutes=30)).isoformat()
     return render_template('login.html', Erro="Limite de tentativas excedido. Tente novamente em 30 minutos.")
    
    if can ==5:
         session['tentativas_restantes'] -= 1
         tentativas = session['tentativas_restantes']
         erro_msg = f"Senha incorreta, tente novamente. Tentativas restantes: {tentativas}"
         return render_template('login.html', Erro=erro_msg)

    if can != 6:
          print("Erro")
          return render_template('login.html', Erro=erro_msg)
    elif can == 6:
         PaginaDoBanco()
         return render_template('centro.html')
         print('Sucesso')
         

if __name__ == '__main__':
    app.run(debug=True)
