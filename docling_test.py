from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert_file("C:\Users\d5w05qa\Downloads\CV_Alhammami_19.01.26.pdf")
print(result.document.export_to_markdown())