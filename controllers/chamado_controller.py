from flask import jsonify, request
from services.chamado_service import ChamadoServices

class ChamadoController():

    def valida_dados(dados):
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400
        if len(dados.get("titulo", "")) < 5:
            return jsonify({"erro": "Título inválido"}), 400
        if len(dados.get("descricao", "")) < 10:
            return jsonify({"erro": "Título inválido"}), 400
        usuario_id = dados.get("usuario_id")
        if not usuario_id:
            return jsonify({"erro": "Id de usuário obrigatório"}), 400
        
    @staticmethod
    def index():
        return "Hello World!"
        
    @staticmethod
    def listar():
        resultado = ChamadoServices.consulta_chamado()
        return jsonify(resultado)

    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = ChamadoController.valida_dados(dados)
        if not valida_dados:
            return jsonify({"erro": "Não foi possível validar os dados"}), 400

        chamado = ChamadoServices.cadastra_chamado(
            titulo=dados["titulo"],
            descricao=dados["descricao"],
            prioridade=dados["prioridade"],
            status=dados["status"],
            tecnico=dados["tecnico"],
            data_abertura=dados["data_abertura"],
            usuario_id=dados["usuario_id"],
        )

        return jsonify({
            "mensagem": "Chamado já cadastrado",
            "id": chamado.id 
        })

    def atualizar(id):
        dados = request.json
        valida_dados = ChamadoController.valida_dados(dados)
        if not valida_dados:
            return jsonify({"erro": "Não foi possível validar os dados"}), 400

        chamado = ChamadoServices.atualiza_chamado(
            id=id,
            titulo=dados["titulo"],
            descricao=dados["descricao"],
            prioridade=dados["prioridade"],
            status=dados["status"],
            tecnico=dados["tecnico"],
            data_abertura=dados["data_abertura"],
            usuario_id=dados["usuario_id"],
        )

        if not chamado:
            return jsonify({"erro": "Chamado não encontrado"}), 404

        return jsonify({
            "mensagem": "Chamado atualizado",
            "id": chamado.id
        })

    def excluir(id):
        chamado = ChamadoServices.exclui_chamado(id)
        if not chamado:
            return jsonify({"erro": "Chamado não encontrado"}), 404
        return jsonify({
            "mensagem": "Chamado excluído",
            "id": chamado.id
        })

    def estatisticas():
        estatisticas = ChamadoServices.gera_estatisticas()
        return jsonify(estatisticas)