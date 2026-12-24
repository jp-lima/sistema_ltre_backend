import json
from fastapi import UploadFile
from modules.charts.exceptions import InvalidChartDataError, InvalidFileTypeError
from modules.charts.schemas import ChartConfig, ChartFormInput
from modules.charts.services import ChartService


def _parse_float_list(raw: str, field_name: str) -> list[str]:
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise InvalidChartDataError(
            f"{field_name} deve ser um JSON de lista válido, ex: [0, 1, 2]"
        ) from exc

    if not isinstance(parsed, list) or not all(
        isinstance(v, (int, float)) and not isinstance(v, bool) for v in parsed
    ):
        raise InvalidChartDataError(f"{field_name} deve conter apenas números")

    return [str(v) for v in parsed]


class ChartController:
    def __init__(self, service: ChartService) -> None:
        self.service = service

    async def create_chart(self, chart_input: ChartFormInput, file: UploadFile | None):
        x_values = _parse_float_list(chart_input.x_input, "x_input")
        y_values = _parse_float_list(chart_input.y_input, "y_input")

        if len(x_values) != len(y_values):
            raise InvalidChartDataError("x_input e y_input devem ter o mesmo tamanho")

        config = ChartConfig(
            chart_type=chart_input.chart_type,
            chart_direction_vertical=chart_input.chart_direction_vertical,
            chart_growing=chart_input.chart_growing,
            file_name=chart_input.file_name,
            chart_title=chart_input.chart_title,
            x_label=chart_input.x_label,
            y_label=chart_input.y_label,
            x_input=x_values,
            y_input=y_values,
        )

        if file != None:
            print(file.content_type)
            if file.content_type == "text/csv":
                raise InvalidFileTypeError("Aceitamos apenas csv")

            config.y_input, config.x_input = await self.service.transform_csv_to_lists(file)

        return  self.service.generate_chart(config)








