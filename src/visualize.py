import matplotlib.pyplot as plt
import seaborn as sns

def plot_trend(df, title, output_path):
    plt.figure(figsize=(10,5))
    sns.lineplot(data=df, x='Date', y='Estimated Unemployment Rate (%)')
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate (%)")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

