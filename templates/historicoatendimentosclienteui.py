import streamlit as st
import pandas as pd
from service import Service

class HistoricoAtendimentosClienteUI:
    def main():
        st.header("Histórico de Atendimentos")
        atendimentos = Service.atendimento_listar_cliente(
            st.session_state["usuario_id"]
        )
        if len(atendimentos) == 0:
            st.write("Nenhum atendimento registrado")
        else:
            dic = []
            for obj in atendimentos:
                horario = Service.horario_listar_id(obj.get_id_horario())
                servico = Service.servico_listar_id(horario.get_id_servico())
                profissional = Service.profissional_listar_id(horario.get_id_profissional())
                dic.append({
                    "Data": obj.get_data().strftime("%d/%m/%Y"),
                    "Serviço": servico.get_descricao() if servico != None else "Não encontrado",
                    "Profissional": profissional.get_nome() if profissional != None else "Não encontrado"
                })
            df = pd.DataFrame(dic)
            st.dataframe(df)#, hide_index=True
            op = st.selectbox(
                "Selecione um atendimento",
                atendimentos,
                format_func=lambda obj: (
                    obj.get_data().strftime("%d/%m/%Y") +
                    " - " +
                    Service.servico_listar_id(
                        Service.horario_listar_id(
                            obj.get_id_horario()
                        ).get_id_servico()
                    ).get_descricao()
                )
            )
            st.subheader("Detalhes do atendimento")
            st.write("**Queixa principal**")
            st.write(op.get_queixa_principal())
            st.write("**Avaliação**")
            st.write(op.get_avaliacao())
            st.write("**Prescrição / Recomendações**")
            st.write(op.get_prescricao())