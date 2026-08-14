from models.chamado import Chamado
from database import db

class ChamadoRepository():
    @staticmethod
    def consulta_tudo():
        return Chamado.query.order_by(Chamado.titulo).all()

    @staticmethod
    def consulta_um(chamado_id):
        return Chamado.query.filter(id = chamado_id).first()

    @staticmethod
    def cadastrar_chamado(dados):
        chamado = Chamado(
            titulo=dados['titulo'],
            descricao=dados['descricao'],
            prioridade=dados['prioridade'],
            status=dados['status'],
            tecnico=dados['tecnico'],
            data_abertura=dados['data_abertura'],
            usuario_id=dados['usuario_id'],
        )
        db.session.add(chamado)
        db.session.commit()
        return chamado

    @staticmethod
    def atualizar_usuario(id, dados):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        chamado.titulo = dados['titulo']
        chamado.descricao = dados['descricao']
        chamado.prioridade = dados['prioridade']
        chamado.status = dados['status']
        chamado.tecnico = dados['tecnico']
        chamado.data_abertura = dados['data_abertura']
        chamado.usuario_id = dados['usuario_id']
        db.session.commit()
        return chamado
    
    @staticmethod
    def excluir_usuario(id):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        db.session.delete(chamado)
        db.session.commit()
        return chamado