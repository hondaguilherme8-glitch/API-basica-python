from flask import Flask, jsonify, request

app =Flask(__name__)

usuarios = [
    {"id": 1, "nome": "joao"},
    {"id": 2, "nome": "maria"}
]

@app.route("/usuarios", methods=[GET])
def listar_usuarios():
    return jsonify(usuarios)

@app.route("/usuarios<int:id>", methods=[GET])
def listar_usuario(id):
    for usuario in usuarios:
        if usuario["id"] == id:
            return jsonify(usuario)
        
    return jsonify ({"erro": "Usuario nao encontrado"})

@app.route("/usuarios", methods=[POST])
def criar_usuarios():
    dados = request.get_json()
    
    novo_usuario = {
        "id": len(usuarios) + 1,
        "nome": dados["nome"]
    } 
    
    usuarios.append(novo_usuario)
    
    return jsonify(novo_usuario), 201
    
@app.route("/usuarios<int:id", methods=[PUT])
def atualizar_usuarios(id):
    dados = request.get_json()
    
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario["nome"] = dados ["dados"]
            
            return jsonify(usuario)
        
    return jsonify ({"erro": "usuario não encontrado"}), 404

@app.route("/usuarios<int:id", methods=[DELETE])
def deletar_usuarios(id):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario.remove(usuario)
            
            return jsonify({"mensagem": "Usuario deletado com sucesso"})
        
    return jsonify({"erro": "Usuario não encontrado"}), 404

app.run(debug=True)