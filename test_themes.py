import seraplot as sp

labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
values = [42,58,73,61,89,97,85,78,91,65,54,70]
chart = sp.bar("Bar", labels=labels, values=values, variant="basic").zoom().crosshair().legend(position="left")
chart.save("bar.html")

chart = sp.bubble("Bubble", x_values=[10, 20, 15, 25, 18], y_values=[10, 20, 15, 25, 18], sizes=[20, 40, 15, 35, 25], labels=["Jan","Feb","Mar","Apr","May"], variant="basic")
chart.save("bubble.html")


chart = sp.scatter("Scatter", x_values=[10, 20, 15, 25, 18], y_values=[10, 20, 15, 25, 18], labels=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], variant="nova")
chart.save("scatter.html")
