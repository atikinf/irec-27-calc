import matplotlib.pyplot as plt

def plot_against_time(df, y=None, hlines={}):
    time = "Time (s)"
    if y is None:
        y = df.columns.drop(time).tolist()
    
    df.plot(x=time, y=y)
    for val, label in hlines.items():
        plt.axhline(y=val, color="red", linestyle=":", label=label)
    plt.legend()
    plt.show()