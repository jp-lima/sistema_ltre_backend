from typing import Annotated, Literal
from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, Response, status
from modules.charts.controller import ChartController
from modules.charts.exceptions import InvalidChartDataError, InvalidFileTypeError
from modules.charts.schemas import ChartFormInput
from modules.charts.services import ChartService

chart_routes = APIRouter(tags=["chart"])
_service = ChartService()


def get_controller() -> ChartController:
    return ChartController(service=_service)


@chart_routes.post("/chart")
async def create_chart(
    chart_type: Annotated[Literal["LINE", "BAR"], Form()],
    chart_direction_vertical: Annotated[bool, Form()],
    chart_growing: Annotated[bool, Form()],
    file_name: Annotated[str, Form()],
    chart_title: Annotated[str, Form()],
    x_label: Annotated[str, Form()],
    y_label: Annotated[str, Form()],
    y_input: Annotated[str, Form()],
    x_input: Annotated[str, Form()],
    file: Annotated[UploadFile | None, File(...)] = None,
    controller: ChartController = Depends(get_controller),
):
    chart_input = ChartFormInput(
        chart_type=chart_type,
        chart_direction_vertical=chart_direction_vertical,
        chart_growing=chart_growing,
        file_name=file_name,
        chart_title=chart_title,
        x_label=x_label,
        y_label=y_label,
        y_input=y_input,
        x_input=x_input,
    )

    try:
        image_bytes = await controller.create_chart(chart_input=chart_input, file=file)

        return Response(
            content=image_bytes,
            media_type="image/png"
        )
    except InvalidChartDataError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

    except InvalidFileTypeError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc







