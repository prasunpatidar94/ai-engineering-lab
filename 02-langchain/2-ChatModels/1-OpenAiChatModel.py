from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

chatModel=  ChatOpenAI(model="gtp-4", temperature=0.0, max_completion_tokens=10)
# max_completion_tokens:
# it is also another type off the perams in method to get the respose  in this max limit of tokens 
# it will help us to get reduce the cost of the model use 
# as of now we  for example one token = one word that means   current example we will get the response in under the 10 words 
# but in reallty tokens are calusted on verius perametors it is internal calulation in AI models.
# it will help us to manage the our cost of tokens amount...

# temperature:
# 0.0 to 0.3  is best range to get the more acurate  responce if you are woking on methometics 
# 0.5 to 0.7 id good rang to get little bit more divercyfy reponce best for explaintion test gentarion etc
# 0.9 to 1.0 is fine rang to get random  reponces fine for joks and fun.
# 1.5 to 1.6+ is not   recommended to used because it will give unusefull responces.

# that means  the rang is live b/w 0 to 2 but we should use correct rang to get batter reponce form lower side 

result = chatModel.invoke("what is apple?")

print(result)





