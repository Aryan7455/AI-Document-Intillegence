import pymupdf4llm

text = pymupdf4llm.to_markdown("Charaka-Samhita-Acharya-Charaka.pdf")

with open("output1.md", "w", encoding="utf-8") as f:
    f.write(text)

