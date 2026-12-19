# LangChain and Workflow Frameworks
import re
from typing import Literal
from typing_extensions import NotRequired, TypedDict

from langchain_core.documents import Document
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langgraph.graph import END, START, StateGraph


NOTES = [
    Document(
        page_content="The Python quiz moved to Thursday.",
        metadata={"source_id": "A", "keywords": ["python", "quiz"]},
    ),
    Document(
        page_content="The SQL lab is due Friday.",
        metadata={"source_id": "B", "keywords": ["sql", "lab"]},
    ),
]

UNKNOWN = "I don't know from these notes."

def find_notes(question: str) -> list[Document]:
    words = set(re.findall(r"\b\w+\b", question.lower()))
    return [
        note
        for note in NOTES
        if words.intersection(note.metadata["keywords"])]

def format_notes(documents: list[Document]) -> str:
    return "\n".join(
        f"[{doc.metadata['source_id']}] {doc.page_content}"
        for doc in documents
    )

# Langchain componets
retriever = RunnableLambda(find_notes)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer using the notes below. Cite source IDs in brackets. "
        "Say you don't know if the notes lack the answer.\n\nNotes:\n{context}",
    ),
    ("human", "{question}"),
])

model = FakeListChatModel(
    responses=["The Python quiz moved to Thursday [A]."]
)
answer_chain = prompt | model | StrOutputParser()

#Langgraph chaina nd workflows
class State(TypedDict):
    question:str
    documents: NotRequired[list[Document]]
    answer: NotRequired[str]

def retrieve(state:State):
    return {"documents": retriever.invoke(state["question"])}

def choose_route(state:State) ->Literal["answer", "abstain"]:
    return "answer" if state.get("documents") else "abstain"

def answer(state:State):
    text =  answer_chain.invoke({
        "question": state["question"],
        "context": format_notes(state.get("documents"))
    })
    return {"answer": text}

def abstain(state:State):
    if state.get("documents"):
        raise RuntimeError("The workflow routed to abstain despite finding notes.")
    return {"answer": UNKNOWN}

builder = StateGraph(State)
builder.add_node("retrieve", retrieve)
builder.add_node("answer", answer)
builder.add_node("abstain", abstain)

builder.add_edge(START, "retrieve")
builder.add_conditional_edges("retrieve", choose_route)
builder.add_edge("answer", END)
builder.add_edge("abstain", END)

workflow = builder.compile()

if __name__ == "__main__":
    known = "When is the Python quiz?"
    unknown = "Who teaches calculus?"

    for question in (known, unknown):
        print(f"\nQuestion: {question}")
        for update in workflow.stream(
            {"question": question}, stream_mode="updates"
        ):
            for node, fields in update.items():
                print("  Step:", node)
                if "answer" in fields:
                    print("  Answer:", fields["answer"])

    result = workflow.invoke({"question": known})
    assert result["answer"] == "The Python quiz moved to Thursday [A]."
    assert [doc.metadata["source_id"] for doc in result["documents"]] == ["A"]
    assert workflow.invoke({"question": unknown})["answer"] == UNKNOWN

    print("\nBoth workflow checks passed.")   