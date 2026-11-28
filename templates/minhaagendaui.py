import streamlit as st
import pandas as pd
from service import Service

class MinhaAgendaUI:
    def main():
        st.header("Minha Agenda")
        horarios = Service.horario_listar_profissional(st.session_state["usuario_id"])
        if len(horarios) == 0: st.write("Nenhum horário cadastrado")
        else:
            dic = []
            for obj in horarios:
                cliente = Service.cliente_listar_id(obj.get_id_cliente())
                servico = Service.servico_listar_id(obj.get_id_servico())
                profissional = Service.profissional_listar_id(obj.get_id_profissional())
                if cliente != None: cliente = cliente.get_nome()
                if servico != None: servico = servico.get_descricao()
                if profissional != None: profissional = profissional.get_nome()
                dic.append({"id" : obj.get_id(), "data" : obj.get_data(),
                "situacao": (
                    "Confirmado" if obj.get_confirmado()
                    else "Aguardando confirmação" if obj.get_id_cliente() not in [None, 0]
                    else "Livre"
                ),
                "cliente" : cliente,
                "serviço" : servico, "profissional" : profissional})
            df = pd.DataFrame(dic)
            st.dataframe(df)