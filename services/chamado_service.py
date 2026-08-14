from repositories.chamado_repository import ChamadoRepository

class ChamadoServices():
    @staticmethod
    def consulta_chamado():
        chamados = ChamadoRepository.consulta_tudo()

        resultado = []

        for chamado in chamados:
            resultado.append({
                "id": chamado.id,
                "titulo": chamado.titulo,
                "descricao": chamado.descricao,
                "prioridade": chamado.prioridade,
                "status": chamado.status,
                "tecnico": chamado.tecnico,
                "data_abertura": chamado.data_abertura,
                "usuario_id": chamado.usuario_id,
            })
        return resultado

    @staticmethod
    def cadastra_chamado(**kwargs):
        chamado = ChamadoRepository.cadastra_chamado(kwargs)
        return chamado

    @staticmethod
    def atualiza_chamado(id, **kwargs):
        chamado = ChamadoRepository.atualiza_chamado(id, kwargs)
        return chamado

    @staticmethod
    def exclui_chamado(id):
        chamado = ChamadoRepository.excluir_chamado(id)
        return chamado

    @staticmethod
    def gera_estatisticas():
        total = UsuarioRepository.conta_total_alunos()
        inativos = total - ativos
        cursos = AlunoRepository.conta_cursos()
        estatisticas = {
            "total_alunos": total,
            "alunos_ativos": ativos,
            "alunos_inativos": inativos,
            "total_cursos": cursos
        }
        return estatisticas