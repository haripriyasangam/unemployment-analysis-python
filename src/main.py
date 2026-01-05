from pathlib import Path
from data_loader import load_data
from preprocess import preprocess
from analyze import compute_trends
from visualize import plot_trend

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / "data" / "Unemployment.csv"

df = load_data(csv_path)

df_clean = preprocess(df)

pre_covid, during_covid = compute_trends(df_clean)

output_dir = BASE_DIR / "outputs" / "figures"
output_dir.mkdir(parents=True, exist_ok=True)

plot_trend(pre_covid, "Pre-COVID Unemployment Trend", output_dir / "pre_covid.png")
plot_trend(during_covid, "During COVID Unemployment Trend", output_dir / "during_covid.png")

print("Analysis complete! Figures saved.")

