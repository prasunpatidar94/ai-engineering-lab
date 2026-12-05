from  langchain_voyageai import VoyageAIEmbeddings
from dotenv import load_dotenv
import os 
load_dotenv()

# KEY FROM : with sunpatidar94 :  https://dashboard.voyageai.com/organization/api-keys
emdebbings =  VoyageAIEmbeddings(
    model="voyage-4-lite",
    output_dimension=256,
     voyage_api_key=os.getenv("VOYAGE_API_KEY")
)

vector = emdebbings.embed_query("HI I AM PRASUN")

print(vector)
