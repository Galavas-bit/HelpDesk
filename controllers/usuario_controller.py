from flask import jsonify, request
from services.usuario_service import UsuarioServices

class UsuarioController():

    def valida_dados(dados):
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400
        if len(dados.get("nome", "")) < 3:
            return jsonify({"erro": "Nome inválido"}), 400
        email = dados.get("email")
        if not email:
            return jsonify({"erro": "Email obrigatório"}), 400
        if "@" not in email:
            return jsonify({"erro": "Email inválido"}), 400
        setor = dados.get("setor")
        if not setor:
            return jsonify({"erro": "Setor obrigatório"}), 400
        
    @staticmethod
    def index():
        return "Hello World!"
        
    @staticmethod
    def listar():
        resultado = UsuarioServices.consulta_usuario()
        return jsonify(resultado)

    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = UsuarioController.valida_dados(dados)


        usuario = UsuarioServices.cadastra_usuario(
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"],
        )

        return jsonify({
            "mensagem": "Usuario já cadastrado",
            "id": usuario.id 
        })

    def atualizar(id):
        dados = request.json
        valida_dados = UsuarioController.valida_dados(dados)
        if not valida_dados:
            return jsonify({"erro": "Não foi possível validar os dados"}), 400

        usuario = UsuarioServices.atualiza_usuario(
            id=id,
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"],
        )

        if not usuario:
            return jsonify({"erro": "Usuário não encontrado"}), 404

        return jsonify({
            "mensagem": "Usuário atualizado",
            "id": usuario.id
        })

    def excluir(id):
        usuario = UsuarioServices.exclui_usuario(id)
        if not usuario:
            return jsonify({"erro": "Usuário não encontrado"}), 404
        return jsonify({
            "mensagem": "Usuário excluído",
            "id": usuario.id
        })

    def estatisticas():
        estatisticas = UsuarioServices.gera_estatisticas()
        return jsonify(estatisticas)