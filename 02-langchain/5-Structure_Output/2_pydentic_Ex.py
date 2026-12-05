from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Emp(BaseModel):
    name:str ="Rina"  # set the defalst value " ="Rina""
    age:Optional[int] = None #set optional in it may be none or actual value
    email:EmailStr  # help us to valdate the email using the  lib : email-validator
    score: float  = Field(
        gt=0,
          lt=10,
            default= 2,
              description="  this is decimal valsue wich is help us to add the emp score " ,
               pattern="" ) # we can us ues the function  and params as par the aoutr resuirent
new_emp= {"name":'Prasun',
          "age":"32",
        #   "score":9,
          "email": 'abd@look.com'} # in some cases pydentic supported type casing autometicaly if possible .!

emp = Emp(**new_emp)

print(emp.score)
print(type(emp))
print(dict( emp))
print (emp.model_dump_json())
print (emp.model_dump())