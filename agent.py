from tools import load_data, analyze_trend, generate_insight

def run_agent(file):
    df = load_data(file)
    trend = analyze_trend(df)
    insight = generate_insight(trend)

    return df, trend, insight