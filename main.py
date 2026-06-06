import click
from rag_engine import RAGEngine

engine = RAGEngine()


@click.group()
def cli():
    """Personal Document Q&A System (RAG)"""
    pass


@cli.command()
@click.argument("filepath")
def upload(filepath):
    """Upload a document"""
    engine.upload_document(filepath)
    print("Document uploaded successfully.")


@cli.command()
@click.argument("question")
def ask(question):
    """Ask a question"""
    answer = engine.ask_question(question)
    print("\nAnswer:\n")
    print(answer)


@cli.command()
def list_docs():
    """List uploaded documents"""
    docs = engine.list_documents()
    if docs:
        for doc in docs:
            print("-", doc)
    else:
        print("No documents uploaded.")


if __name__ == "__main__":
    cli()