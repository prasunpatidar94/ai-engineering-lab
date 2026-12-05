from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from typing import TypedDict, Annotated,Optional, Literal

load_dotenv()

model= ChatAnthropic(model_name= 'claude-haiku-5-5')

user_input= """
I have been using the iPhone 12, and overall, it has been a great experience. The phone has a premium design, excellent display quality, and smooth performance. The camera takes beautiful pictures, and iOS provides a clean and user-friendly experience.

Battery life is decent, but it could be better. Overall, it's a good smartphone for everyday use, photography, and entertainment.

Pros:

Premium design and lightweight feel.

Excellent Super Retina XDR OLED display.

Great camera quality with impressive photos and videos.

Smooth performance with the A14 Bionic chip.

Good iOS experience and software optimization.

Supports 5G connectivity.

Cons:

Battery life could be better.

No charger included in the box.

No 120Hz refresh rate.

Storage is not expandable.

Can get warm during heavy usage.

Final Verdict: A stylish and reliable smartphone with excellent performance and camera quality. Still a good choice for basic everyday use, provided the price is reasonable.

"""
## TypedDict

# TypedDict is good for representing structured data, but it does not provide runtime validation. For example, if an attribute is defined with an `int` type, it can still accept a `str` value at runtime because TypedDict does not enforce type validation.

# # Pydantic

# To overcome this limitation, we can use a Pydantic class (BaseModel), which provides runtime data validation and helps us maintain better-structured and validated output in Python.

# way : 01 ----
# class Review(TypedDict):
#     summary : str
#     sentiment : str

# way : 02 - well difined code ---
class Review(TypedDict):
    summary: Annotated[str, "A concise summary of the overall product review."] # Annotated help Ai to understan the dicription of perticual attribute so Ai  will not helusnate it ar the results predication 
    sentiment: Annotated[Literal["pos","neg","ntl"], "Overall product review sentiment: Positive, Negative, or Neutral."] # Literal : help us to get output valsue of attribute in ore defination foermate 
    pros: Annotated[list[str], "List of positive product features and advantages."]
    cons: Annotated[list[str], "List of negative product features and disadvantages."]
    rating: Annotated[float, "Overall product rating out of 5.0"]
    name: Annotated[Optional[str], "Name of the person who wrote the product review"] # Optional it help  Ai to geive out put if preent if not then  it will not include  it in structure it self


structured_output = model.with_structured_output(Review)

result = structured_output.invoke(user_input)

print(result)




# {'pros': ['Premium design and lightweight feel', 'Excellent Super Retina XDR OLED display', 'Great camera quality with impressive photos and videos', 'Smooth performance with the A14 Bionic chip', 'Good iOS experience and software optimization', 'Supports 5G connectivity'],
#   'cons': ['Battery life could be better', 'No charger included in the box', 'No 120Hz refresh rate', 'Storage is not expandable', 'Can get warm during heavy usage'], 
#   'sentiment': 'Positive',
#     'summary': 'A stylish and reliable smartphone with excellent performance and camera quality. Good for everyday use, photography, and entertainment, though battery life is only decent and the price should be reasonable.',
#       'rating': 4}
