from django.shortcuts import render
from .utils import safe_read_csv, save_chart
import matplotlib.pyplot as plt


def upload_file(request):
    return render(request, "upload.html")


def analyze(request):
    if request.method != "POST":
        return render(request, "upload.html")

    file = request.FILES.get("file")

    if not file:
        return render(request, "upload.html", {"error": "Файл не выбран"})

    df, err = safe_read_csv(file)
    if err:
        return render(request, "upload.html", {"error": err})

    context = {
        "shape": df.shape,
        "dtypes": df.dtypes.to_dict(),
        "describe": df.describe(include="all").to_html(classes="table"),
        "table": df.head(50).to_html(classes="table"),
    }
    if "intensity" in df.columns:
        fig, ax = plt.subplots()
        df["intensity"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            explode=[0.05] * df["intensity"].nunique()
        )
        ax.set_ylabel("")
        context["intensity_chart"] = save_chart(fig, "intensity")

    if "sleep_group" in df.columns:
        fig, ax = plt.subplots()
        df["sleep_group"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            explode=[0.05] * df["sleep_group"].nunique()
        )
        ax.set_ylabel("")
        context["sleep_group_chart"] = save_chart(fig, "sleep_group")

    if "sleep_group" in df.columns:
        fig, ax = plt.subplots()
        df.groupby("sleep_group")["Average_Pulse"].mean().plot(kind="bar")
        plt.xlabel("Группа сна")
        plt.ylabel("Средний пульс")
        context["pulse_by_sleep"] = save_chart(fig, "pulse_by_sleep")

    if "Hours_Sleep" in df.columns and "efficiency" in df.columns:
        fig, ax = plt.subplots()
        df.groupby("Hours_Sleep")["efficiency"].mean().plot(kind="bar")
        plt.xlabel("Часы сна")
        plt.ylabel("Средняя эффективность")
        context["sleep_eff"] = save_chart(fig, "sleep_eff")

    return render(request, "result.html", context)
