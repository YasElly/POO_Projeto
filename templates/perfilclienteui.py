import streamlit as st
from service import Service
import time

class PerfilClienteUI:
    def main():
        st.header("Meus Dados")
        op = Service.cliente_listar_id(st.session_state["usuario_id"])
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        fone = st.text_input("Informe o novo fone", op.get_fone())
        senha = st.text_input("Informe a nova senha", op.get_senha(), type="password")
        foto = st.file_uploader(
            "ESCOLHA UMA NOVA FOTO",
            type=["jpg", "jpeg", "png"],
            key="foto_cliente_atualizar")
        if foto:
            st.image(foto, width=150)
        elif op.get_foto():
            st.image(op.get_foto(), width=150)
        else:
            st.write("Você ainda não possui uma foto cadastrada.")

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
                        