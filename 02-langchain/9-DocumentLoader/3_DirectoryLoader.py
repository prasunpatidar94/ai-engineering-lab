from langchain_community.document_loaders import DirectoryLoader , PyPDFLoader

loader = DirectoryLoader(
    path="9-DocumentLoader/pdf-books",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

# pdfData = loader.load()
pdfData = loader.lazy_load()

for data in pdfData:
    print(data.metadata)