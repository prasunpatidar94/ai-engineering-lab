from langchain_community.document_loaders import CSVLoader 

lodder = CSVLoader(
    file_path= '9-DocumentLoader/CSV/products-100.csv'
)


csvData = lodder.load()

print(len(csvData))
print(csvData[10].page_content)
print(csvData[10].metadata)