from modules.charts.schemas import ChartConfig
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO

class ChartService: 
    def __init__(self) -> None:
        pass

    def generate_chart(self,chartConfig:ChartConfig): 

        _gen_chart = plt.plot 
        chart_type = chartConfig.chart_type

        if chart_type == "BAR": 
            _gen_chart = plt.bar
            if not chartConfig.chart_direction_vertical:
                _gen_chart = plt.barh

        plt.figure(figsize=(10, 6))
        _gen_chart(chartConfig.y_input, chartConfig.x_input, color="steelblue")
        plt.xlabel(chartConfig.x_label)
        plt.ylabel(chartConfig.y_label)
        plt.title(chartConfig.chart_title)
        if not chartConfig.chart_growing: 
            plt.gca().invert_yaxis()  
        plt.tight_layout()

        image_buffer = BytesIO()

        plt.savefig(image_buffer, format="png")

        image_buffer.seek(0)

        image_bytes = image_buffer.getvalue()

        plt.close()

        return image_bytes

# Salva o gráfico como imagem
        output_path = "./modules/charts/grafico.png"
        plt.savefig(output_path)
        print(f"Gráfico salvo em: {output_path}")
        print(chartConfig)



if __name__ == "__main__": 
    
    config = ChartConfig(
        chart_type="BAR",
        chart_direction_vertical=True,
        chart_growing=True, 
        file_name="vendas_trimestrais.png",
        chart_title="Crescimento de Vendas no Trimestre",
        x_label="Mês (Número)",
        y_label="Faturamento (R$ mil)",
        x_input=[1.0, 2.0, 3.0],
        y_input=[15.5, 22.0, 31.8]
    )

    generate_chart(config)
