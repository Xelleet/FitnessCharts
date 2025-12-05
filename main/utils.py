import pandas as pd
import matplotlib.pyplot as plt
import os
from django.conf import settings


def safe_read_csv(file):
    try:
        df = pd.read_csv(file)
        return df, None
    except Exception as e:
        return None, str(e)


def save_chart(fig, name):
    charts_dir = os.path.join(settings.BASE_DIR, "main/static/charts")
    os.makedirs(charts_dir, exist_ok=True)

    path = os.path.join(charts_dir, f"{name}.png")
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)

    return f"/static/charts/{name}.png"  # путь для HTML