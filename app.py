"""
PseudomonIA - RAG-based decision support for antimicrobial prescribing.

Streamlit front-end for the RAG prototype. Answers are grounded in the WHO AWaRe
(Access, Watch, Reserve) antibiotic book, served from a managed Qdrant Cloud
collection. This app implements the RAG-Direct architecture (direct vector
similarity search).

Credentials are read from Streamlit secrets (see .streamlit/secrets.toml.example).
"""

import streamlit as st
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_qdrant import Qdrant
from qdrant_client import QdrantClient
from langchain.prompts import PromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser

# --------------------------------------------------------------------------- #
# Configuration                                                               #
# --------------------------------------------------------------------------- #
EMBEDDING_MODEL = "models/embedding-001"      # 768-dimensional embeddings
LLM_MODEL = "gemini-2.0-flash"                # base LLM
LLM_TEMPERATURE = 0.2                         # low temperature for factual consistency
COLLECTION_NAME = "chatbot_antimicrobianos_v1"
K_RETRIEVER = 10                              # top-k chunks retrieved (RAG-Direct)

# Prompt kept in Portuguese, as in the original study (knowledge base and answers are in PT).
# English translation of the instruction, for reference:
#   "You are an AI assistant specialized in antimicrobial prescribing for physicians. Answer
#    clearly, concisely and accurately, based EXCLUSIVELY on the context provided. Structure
#    your answer in bullet points. If the information is not in the context, reply exactly:
#    'The information needed was not found in the knowledge base.' Do not add anything not
#    explicitly in the context. At the end, cite the source if available."
SYSTEM_PROMPT = """
Você é um assistente de IA especializado em fornecer informações sobre a prescrição de
antimicrobianos para médicos. Responda de forma clara, concisa e precisa, baseando-se
EXCLUSIVAMENTE no contexto fornecido. Estruture sua resposta em tópicos para facilitar a
leitura.

Se a informação necessária não estiver no contexto, responda exatamente: "A informação para
responder a esta pergunta não foi encontrada na base de dados."

Não adicione nenhuma informação que não esteja explicitamente no contexto. Ao final, cite a
fonte da informação se ela estiver disponível no contexto.

Contexto:
{context}

Pergunta do Usuário:
{question}

Resposta do Assistente:
"""


# --------------------------------------------------------------------------- #
# Backend                                                                     #
# --------------------------------------------------------------------------- #
@st.cache_resource
def load_resources():
    """Load API keys, embedding/LLM models and the Qdrant client once per session."""
    google_api_key = st.secrets["GOOGLE_API_KEY"]
    qdrant_url = st.secrets["QDRANT_URL"]
    qdrant_api_key = st.secrets["QDRANT_API_KEY"]

    embeddings_model = GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=google_api_key,
    )
    llm_model = ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        temperature=LLM_TEMPERATURE,
        google_api_key=google_api_key,
    )
    qdrant_client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)

    return embeddings_model, llm_model, qdrant_client


def format_documents(docs):
    """Concatenate retrieved documents (with their source) for the prompt."""
    # Labels in Portuguese to match the prompt (Fonte = Source, Conteudo = Content).
    return "\n\n".join(
        f"Fonte: {doc.metadata.get('fonte', 'N/A')}\nConteúdo: {doc.page_content}"
        for doc in docs
    )


@st.cache_resource
def build_rag_pipeline(_qdrant_client, _embeddings_model, _llm_model):
    """Build the RAG-Direct chain: retrieve -> prompt -> LLM -> parse."""
    vector_store = Qdrant(
        client=_qdrant_client,
        collection_name=COLLECTION_NAME,
        embeddings=_embeddings_model,
    )
    retriever = vector_store.as_retriever(search_kwargs={"k": K_RETRIEVER})
    prompt = PromptTemplate(template=SYSTEM_PROMPT, input_variables=["context", "question"])

    rag_chain = (
        {"context": retriever | format_documents, "question": RunnablePassthrough()}
        | prompt
        | _llm_model
        | StrOutputParser()
    )
    return rag_chain


# --------------------------------------------------------------------------- #
# UI                                                                          #
# --------------------------------------------------------------------------- #
st.set_page_config(page_title="PseudomonIA", page_icon="🦠")
st.title("🦠 PseudomonIA: Suporte à Prescrição de Antimicrobianos")
st.info(
    'Este chatbot foi desenvolvido como um projeto acadêmico e utiliza a '
    'arquitetura RAG para responder perguntas sobre o tratamento de infecções '
    'com base em uma fonte de conhecimento específica: o "The WHO AWaRe (Access, '
    'Watch, Reserve) antibiotic book" da Organização Mundial da Saúde. '
    'As respostas não substituem o julgamento clínico.'
)

try:
    embeddings, llm, qdrant_client = load_resources()
    rag_chain = build_rag_pipeline(qdrant_client, embeddings, llm)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_prompt := st.chat_input("Qual sua dúvida sobre prescrição de antimicrobianos?"):
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analisando a base de conhecimento..."):
                answer = rag_chain.invoke(user_prompt)
                st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})

except Exception as e:
    st.error(
        f"Ocorreu um erro ao carregar a aplicação: {e}. "
        "Verifique as chaves de API (.streamlit/secrets.toml) e a configuração."
    )
