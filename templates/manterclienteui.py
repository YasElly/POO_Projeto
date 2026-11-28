import streamlit as st
import pandas as pd
import time
from service import Service

class ManterClienteUI:
    def main():
        st.header("Cadastro de Clientes")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterClienteUI.listar()
        with tab2: ManterClienteUI.inserir()
        with tab3: ManterClienteUI.atualizar()
        with tab4: ManterClienteUI.excluir()
    def listar():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            list_dic = []
            for obj in clientes: list_dic.append(obj.to_dict())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        foto = st.file_uploader("Escolha a foto do cliente",
            type=["jpg", "jpeg", "png"],
            key="foto_cliente_novo")
        if foto:
            st.image(foto, width=150)
        if st.button("Inserir"):
            try:
                imagem = foto.getvalue() if foto else None
                Service.cliente_inserir(nome, email, fone, senha, imagem)
                st.success("Cliente inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))
    def atualizar():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            op = st.selectbox("Atualização de Clientes", clientes)
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Nova senha", op.get_senha(), type="password")
            foto = st.file_uploader("Escolha uma nova foto",
            type=["jpg", "jpeg", "png"],
            key="foto_cliente_atualizar")
            if foto:
                st.image(foto, width=150)
            elif op.get_foto():
                st.write("Nome:", op.get_nome())
                st.write("E-mail:", op.get_email())
                st.write("Senha:", op.get_senha())
                st.image(op.get_foto(), width=150)
            else:
                st.write("Nenhuma foto cadastrada.")

            if st.button("Atualizar"):
                try:
                    imagem = foto.getvalue() if foto else None
                    id = op.get_id()
                    Service.cliente_atualizar(id, nome, email, fone, senha, imagem)
                    st.success("Cliente atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))                
    def excluir():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            op = st.selectbox("Exclusão de Clientes", clientes)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.cliente_excluir(id)
                    st.success("Cliente excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))                  