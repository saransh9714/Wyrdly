import re
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def split_by_sections(text):
    pattern = r'(#+ .+)'
    parts = re.split(pattern, text)
    sections = []

    for i in range(1, len(parts), 2):

        title = parts[i].strip()
        content = parts[i+1].strip()

        sections.append({
            "section": title,
            "text": content
        })
    return sections


def chunk_sections(sections):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=120
    )

    chunks = []
    for section in sections:
        splits = splitter.split_text(section["text"])
        for s in splits:
            chunks.append({
                "text": s,
                "section": section["section"]
            })
    return chunks

def prepare_chunks():

    text = load_text("wiki_text.txt")
    sections = split_by_sections(text)
    chunks = chunk_sections(sections)

    print("Total sections:", len(sections))
    print("Total chunks:", len(chunks))

    return chunks

if __name__ == "__main__":
    prepare_chunks()