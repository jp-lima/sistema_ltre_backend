from pydantic import BaseModel
from typing import Literal
from fastapi import UploadFile


class ChartFormInput(BaseModel):
    chart_type: Literal["LINE", "BAR"]
    chart_direction_vertical: bool
    chart_growing: bool
    file_name: str
    chart_title: str
    x_label: str
    y_label: str
    y_input: str
    x_input: str

class ChartConfig(BaseModel): 
    chart_type: Literal["LINE", "BAR"]
    chart_direction_vertical: bool
    chart_growing: bool  # <- se chart_growing estiver false o grafico fica em ordem decrescente
    file_name: str
    chart_title: str
    x_label: str
    y_label: str
    y_input: list[float]
    x_input: list[float]


