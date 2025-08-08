import json
import re
from criptografia import Criptografia
from datetime import datetime

USUARIOS_ARQUIVO = 'data/usuarios.json'

def idade_valida(data_nascimento_str):
    try:
        data_nasc = datetime.strptime(data_nascimento_str, '%Y-%m-%d').date()
    except ValueError:
        return False
    
    hoje = datetime.today().date()
    idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
    
    return 18 <= idade <= 100

def senha_valida(senha):
    padrao = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$'
    return re.match(padrao, senha) is not None

def validar_cpf(cpf):
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) != 11:
        return False
    if cpf == cpf[0] * 11:
        return False
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito1 = ((soma * 10) % 11) % 10
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito2 = ((soma * 10) % 11) % 10
    return digito1 == int(cpf[9]) and digito2 == int(cpf[10])

def CriarUsuario(nome, senha, data_nascimento):
    try:
        with open(USUARIOS_ARQUIVO, 'r') as f:
            usuarios = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        usuarios = {}

    senha_hash = Criptografia(senha)

    usuarios[nome] = {
        "senha": senha_hash,
        "data_nascimento": data_nascimento,
        "saldo": 0,
        "dividas":0,
    }

    with open(USUARIOS_ARQUIVO, 'w') as f:
        json.dump(usuarios, f, indent=4)

    print(f"Usuário {nome} criado com sucesso!")

def RegistroPrincipal(nome, senha, senha2, data):
    try:
        with open(USUARIOS_ARQUIVO, 'r') as f:
            usuarios = json.load(f)
            print("File found")
    except (FileNotFoundError, json.JSONDecodeError):
        usuarios = {}
        print("File not found")

    print(nome, senha, senha2, data)

    if not validar_cpf(nome):
        return 7  # CPF inválido
    
    if not idade_valida(data):
        return 8  # Menor de 18 anos

    if nome in usuarios:
        return 1  # Usuário já existe

    if senha != senha2:
        return 2  # Senhas não coincidem

    if not senha_valida(senha):
        return 0  # Senha inválida

    # Se passou em tudo, cria usuário
    CriarUsuario(nome, senha, data)
    return 3  # Sucesso

def LoginPrincipal(nome, senha):  
    try:
        with open(USUARIOS_ARQUIVO, 'r') as f:
            usuarios = json.load(f)
            print("File found")
    except (FileNotFoundError, json.JSONDecodeError):
        usuarios = {}
        print("File not found")

    senha_hash = Criptografia(senha)
    print(f"Senha criptografada: {senha_hash}")

    user = usuarios.get(nome)
    if user:
        print("Existe o usuário")
        if user.get("senha") == senha_hash:
            print("Senha correta")
            return 6  # Sucesso
        else:
            print("Senha incorreta")
            return 5  # Senha errada
    else:
        print("Usuário não existe")
        return 4  # Usuário não existe
