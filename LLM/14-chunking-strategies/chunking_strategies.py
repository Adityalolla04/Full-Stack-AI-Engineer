# Chunking Strategies
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
    MarkdownHeaderTextSplitter,
)

doc = """# Section 4: Income Verification
Lenders must verify income using two years of W-2s or tax returns.
Self-employed borrowers must also provide a profit and loss statement.

# Section 5: Debt-to-Income Limits
The maximum debt-to-income ratio is 43% for qualified mortgages.
Exceptions require written approval from a senior underwriter.
"""

# 1) Fixed-size: blindly cuts every 80 characters
fixed = CharacterTextSplitter(separator="", chunk_size=80, chunk_overlap=0)
print("FIXED:")
for c in fixed.split_text(doc):
    print("  |", c.replace("\n", " "))

# 2) Recursive: paragraph, then line, then sentence, then word
recursive = RecursiveCharacterTextSplitter(
    chunk_size=120, chunk_overlap=20,
    separators=["\n\n", "\n", ". ", " "],
)
print("\nRECURSIVE:")
for c in recursive.split_text(doc):
    print("  |", c.replace("\n", " "))

# 3) Structure-aware: split by headings and keep them as metadata
md = MarkdownHeaderTextSplitter(headers_to_split_on=[("#", "section")])
print("\nSTRUCTURE-AWARE:")
for d in md.split_text(doc):
    print("  |", d.metadata, "->", d.page_content.replace("\n", " "))
    