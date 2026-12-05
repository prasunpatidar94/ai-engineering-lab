from langchain_community.document_loaders import WebBaseLoader

lodder = WebBaseLoader(
    web_path='https://www.amazon.in/dp/B0C7LBWW29?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1'
)

webData =  lodder.load()

print(len(webData))
print(webData[0].page_content.replace(' ', ''))
print(webData[0].metadata)