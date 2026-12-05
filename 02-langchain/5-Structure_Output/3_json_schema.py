import json_structured
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from typing import Optional, Literal
from pydantic import BaseModel, Field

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
Review = json_structured.json_structure_obj
structured_output = model.with_structured_output(Review)

result = structured_output.invoke(user_input)

print(result)


