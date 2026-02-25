from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from modelscope import snapshot_download


# 初始化向量数据库
def initialize_db():
    # 下载模型
    model_dir = snapshot_download('AI-ModelScope/all-MiniLM-L6-v2')

    # 加载文本数据
    loader = TextLoader('myapp/rag/data.txt', encoding='utf-8')
    documents = loader.load()

    # 分割文本
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(documents)

    # 创建嵌入函数
    embedding_function = SentenceTransformerEmbeddings(model_name=model_dir)

    # 构建向量数据库
    db = Chroma.from_documents(texts, embedding_function, persist_directory="./chroma_db")
    return db

# 定义自定义检索器
def custom_retriever(db, query, k=4):
    return db.similarity_search(query, k=k)

# 定义 RAG 系统
def rag_system(query, db, llm, prompt, k=4):
    relevant_docs = custom_retriever(db, query, k)
    context = "\n".join([doc.page_content for doc in relevant_docs])
    input_data = f"Context: {context}\nQuestion: {query}\nAnswer:"
    response = ""
    for chunk in llm.stream(prompt.format(input=input_data)):
        response += chunk
    return response

# 初始化向量数据库并导出
db = initialize_db()