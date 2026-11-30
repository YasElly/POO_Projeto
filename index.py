from templates.manterclienteui import ManterClienteUI
from templates.manterservicoui import ManterServicoUI
from templates.manterhorarioui import ManterHorarioUI
from templates.manterprofissionalui import ManterProfissionalUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilprofissionalui import PerfilProfissionalUI
from templates.agendarservicoui import AgendarServicoUI
from templates.abrirminhaagendaui import AbrirMinhaAgendaUI
from templates.minhaagendaui import MinhaAgendaUI
from templates.meusservicosui import MeusServicosUI
from templates.confirmarservicoui import ConfirmarServicoUI
from templates.alterarsenhaui import AlterarSenhaUI
from templates.listarhorariosnaoconfirmadoshojeui import ListarHorariosNaoConfirmadosHojeUI
from templates.mostraragendasemanaui import MostrarAgendaSemanaUI
from templates.listaragendaclienteui import ListarAgendaClienteUI
from templates.registraratendimentoui import RegistrarAtendimentoUI
from templates.totalizaratendimentosprofissionaisui import TotalizarAtendimentosProfissionaisUI
from templates.totalizarmeusatendimentosui import TotalizarMeusAtendimentosUI
from templates.historicoatendimentosclienteui import HistoricoAtendimentosClienteUI
from service import Service
import streamlit as st
from dao_sql.database import Database

class IndexUI:

    def menu_visitante():
        op = st.sidebar.selectbox(
            "Menu",
            ["Entrar no Sistema", "Abrir Conta"]
        )

        if op == "Entrar no Sistema":
            LoginUI.main()

        if op == "Abrir Conta":
            AbrirContaUI.main()

    def menu_cliente():
        op = st.sidebar.selectbox(
            "Menu",
            ["Meus Dados", "Agendar Serviço", "Meus Serviços", "Histórico de Atendimentos Realizados", "Alterar Senha"]
        )

        if op == "Meus Dados":
            PerfilClienteUI.main()

        if op == "Agendar Serviço":
            AgendarServicoUI.main()

        if op == "Meus Serviços":
            MeusServicosUI.main()
            
        if op == "Histórico de Atendimentos Realizados":
            HistoricoAtendimentosClienteUI.main()
        
        if op == "Alterar Senha":
            AlterarSenhaUI.main()


    def menu_profissional():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Meus Dados",
                "Abrir Minha Agenda",
                "Minha Agenda",
                "Confirmar Serviço",
                "Registrar Atendimento",
                "Totalizar Meus Atendimentos",
                "Alterar Senha"
            ]
        )

        if op == "Meus Dados":
            PerfilProfissionalUI.main()

        if op == "Abrir Minha Agenda":
            AbrirMinhaAgendaUI.main()

        if op == "Minha Agenda":
            MinhaAgendaUI.main()

        if op == "Confirmar Serviço":
            ConfirmarServicoUI.main()

        if op == "Registrar Atendimento":
            RegistrarAtendimentoUI.main()

        if op == "Totalizar Meus Atendimentos":
            TotalizarMeusAtendimentosUI.main()

        if op == "Alterar Senha":
            AlterarSenhaUI.main()

    def menu_admin():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Clientes",
                "Serviços",
                "Horários",
                "Profissionais",
                "Horários não confirmados de hoje",
                "Agenda da Semana",
                "Agenda de Cliente",
                "Totalizar atendimentos dos profissionais",
                "Alterar Senha"
            ]
        )

        if op == "Clientes":
            ManterClienteUI.main()

        if op == "Serviços":
            ManterServicoUI.main()

        if op == "Horários":
            ManterHorarioUI.main()

        if op == "Profissionais":
            ManterProfissionalUI.main()

        if op == "Horários não confirmados de hoje":
            ListarHorariosNaoConfirmadosHojeUI.main()

        if op == "Agenda da Semana":
            MostrarAgendaSemanaUI.main()

        if op == "Agenda de Cliente":
            ListarAgendaClienteUI.main()

        if op == "Totalizar atendimentos dos profissionais":
            TotalizarAtendimentosProfissionaisUI.main()

        if op == "Alterar Senha":
            AlterarSenhaUI.main()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            del st.session_state["usuario_tipo"]

            st.rerun()

    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()

        else:
            admin = st.session_state["usuario_nome"] == "admin"


            st.sidebar.write(
                "Bem-vindo(a), " +
                st.session_state["usuario_nome"]
            )

            if admin:
                IndexUI.menu_admin()

            else:
                if st.session_state["usuario_tipo"] == "cliente":
                    IndexUI.menu_cliente()

                else:
                    IndexUI.menu_profissional()

            IndexUI.sair_do_sistema()

    def main():
        Database.inicializar()  
        Service.cliente_criar_admin()
        IndexUI.sidebar()


IndexUI.main()