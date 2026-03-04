import streamlit as st
import chromadb
from retrieval.query_engine import retrieve_context, generate_answer

st.set_page_config(page_title="Wyrd Assistant", layout="wide")


col1, col2 = st.columns([1,8])
#Logo
with col1:
    st.image("wyrd_logo.jpg", width=60)

with col2:
    st.title("Wyrdly - See The Threads")

client = chromadb.Client()
collection = client.get_or_create_collection(name="wyrd_wiki")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
query = st.chat_input("Ask something about Wyrd...")

if query:

    st.session_state.messages.append({"role": "user", "content": query})

    with st.chat_message("user"):
        st.write(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            context, metadata = retrieve_context(query, collection)
            answer = generate_answer(query, context)
        st.write(answer)

        # Sources
        with st.expander("Sources"):

            seen = set()

            for m in metadata:

                section = m["section"].replace("#", "").strip()

                # Duplicates
                if section not in seen:
                    st.markdown(f"- {section}")
                    seen.add(section)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )