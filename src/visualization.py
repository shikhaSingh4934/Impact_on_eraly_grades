import matplotlib.pyplot as plt

def plot_choropleth(gdf, column, title):
    gdf.plot(
        column=column,
        cmap="OrRd",
        legend=True,
        figsize=(10, 8),
        edgecolor="black"
    )
    plt.title(title)
    plt.axis("off")
    plt.show()
