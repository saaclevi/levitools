from docx import Document

with open("filename.md", "r", encoding="utf-8") as f:
    markdown_text = f.readlines()
doc = Document()

# aqui mapeia os titulos e paragrafos do markdown
for line in markdown_text:
    line = line.strip()
    
    if not line:  # Ignora linhas vazias
        continue  

    if line.startswith("# "):
        doc.add_heading(line[2:], level=1)
    elif line.startswith("## "):
        doc.add_heading(line[3:], level=2)
    elif line.startswith("### "):
        doc.add_heading(line[4:], level=3)
    elif line.startswith("#### "):
        doc.add_heading(line[5:], level=4)
    else:
        doc.add_paragraph(line)

doc.save("output.docx")
print("conversao deu certo: arquivo salvo como 'output.docx'.")
