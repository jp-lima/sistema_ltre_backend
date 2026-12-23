from pydantic import BaseModel 

class FirstOrderLinarModelRequest(BaseModel):
    t: list[int]
    a: list[float] 
    b: float  


class ElovichModelInput(BaseModel):
    q_t: list[float]
    t: list[int]




