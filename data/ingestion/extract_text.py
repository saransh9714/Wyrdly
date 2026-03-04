import os

def extract_markdown(folder):
    pages = []
    for root, dirs, files in os.walk(folder):
        for file in files:

            if file.endswith(".md"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
                page_title = file.replace(".md", "")
                pages.append({
                    "title": page_title,
                    "text": text
                })
    return pages


def save_combined_text(pages):

    combined = ""

    for page in pages:

        combined += f"\n\n# {page['title']}\n\n"
        combined += page["text"]

    with open("../wiki_text.txt", "w", encoding="utf-8") as f:
        f.write(combined)

pages = extract_markdown("../notion_export")
save_combined_text(pages)