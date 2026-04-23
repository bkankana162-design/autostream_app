def build_vectorstore():
    return None

def retrieve_context(vectorstore, query, k=2):
    with open("autostream_kb.md.txt", "r", encoding="utf-8") as f:
        return f.read()