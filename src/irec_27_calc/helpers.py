def plot_against_time(df, y=None):
    time = "Time (s)"
    if y is None:
        y = df.columns.drop(time).tolist()
    
    df.plot(x=time, y=y)
    plt.axhline(y=343, color="red", linestyle=":", label="Speed of sound (m/s)")
    plt.legend()
    plt.show()