import pandas as pd
import matplotlib.pyplot as plt
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GDPC1"
df = pd.read_csv(url, index_col=0, parse_dates=True)
growth = df["GDPC1"].pct_change(4, fill_method=None)*100
growth.plot(title="US real GDP: year-on-year growth", ylabel="Percent")
plt.show()
