import streamlit as st
import pandas as pd
from service import Service

class MostrarAgendaSemanaUI:
    def main():
        st.header("Agenda da Semana")
        horarios = Service.horario_agenda_semana()
        if len(horarios) == 0:
            st.write("Nenhum horário agendado para os próximos sete dias")
        else:
            df = pd.DataFrame(horarios)
            st.subheader("Horários agendados")
            st.dataframe(df)