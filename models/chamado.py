from database import db
from datetime import datetime

class Chamado(db.Model):
    __tablename__ = 'chamado'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120))
    descricao = db.Column(db.String(120))
    prioridade = db.Column(db.String(120))
    status = db.Column(db.String(120))
    tecnico = db.Column(db.String(120))
    data_abertura = db.Column(db.DateTime, default=datetime.now)
    usuario_id = db.Column(db.ForeignKey('usuario.id'))

    usuario = db.Relationship('Usuario')