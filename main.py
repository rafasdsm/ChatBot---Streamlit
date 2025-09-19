from json import loads,dumps
import os
import streamlit as st
import ollama

bot = "gemma3n"

prev_messages = []

if os.path.exists("localdata.json"):
    with open("localdata.json",'r') as f:
        prev_messages = loads(f.read())
    f.close()

prompt = st.chat_input(placeholder="/limpar para limpar a conversa",accept_file=False)

with st.sidebar:
    modelo = st.selectbox(
        "Modelos",
        [
            "Gemma 3N",
            "Deepseek-R1",
            "LLama3.1"
        ],
        accept_new_options=False,
        disabled=True
    )
    clean_conv = st.button(
        "Limpar conversa"
    )

if clean_conv:
    prev_messages = []
    with open("localdata.json",'w') as f:
        f.write(dumps(prev_messages))
    f.close()
    st.rerun()

if prev_messages:
    for c in prev_messages:
        if c["role"] == "user":
            with st.chat_message('user'):
                st.write(f"Usuário: {c['content']}")
        else:
            with st.chat_message('ai'):
                st.write(f"Gemma 3N: {c['content']}")

if prompt:
    if prompt == '/clear' or prompt == '/limpar':
        prev_messages = []
        with open("localdata.json",'w') as f:
            f.write(dumps(prev_messages))
        f.close()
        st.rerun()
        
    else:
        prev_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write("Usuário: "+str(prompt))
        response = ollama.chat(model=bot,messages=[{
            "role":"user",
            "content":prompt
        }])
        response = response.message.content
        with st.chat_message("ai"):
            st.write("Gemma 3N: "+str(response))
        prev_messages.append({"role": "assistant", "content": response})

        with open("localdata.json",'w') as f:
            f.write(dumps(prev_messages))
        f.close()

