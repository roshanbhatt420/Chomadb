import streamlit as st
from response import reponse

# puting title 
st.title("Simple Bot")

if "messages" not in st.session_state:
    st.session_state.message=[]

# showing messages from the previous
for message in st.session_state.message:
    with st.chat_message(message["role"]):
        st.markdwon(message["content"])
# chaning the prompt 
prompt=st.chat_input("Say something")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.message.append({"role":"user", "content":prompt})

# now adding respose 
    response=reponse(prompt)
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.message.append({"role":"assitant","content":response})