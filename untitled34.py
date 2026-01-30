import numpy as np

def run_data_analysis_engine():
    print("<<< Project 1: Numerical Data Analysis Engine >>>")

    data = np.random.normal(loc=25, scale=5, size=50)

    data[10] = 85.0
    data[25] = -15.0

    print(f"Original Data (first 10): {data[:10]}")

    mean_val = np.mean(data)
    median_val = np.median(data)
    std_dev = np.std(data)

    lower_bound = mean_val - 2 * std_dev
    upper_bound = mean_val + 2 * std_dev

    mask = (data >= lower_bound) & (data <= upper_bound)
    filtered_data = data[mask]

    d_min, d_max = filtered_data.min(), filtered_data.max()
    normalized_data = (filtered_data - d_min) / (d_max - d_min)

    print(f"Mean: {mean_val:.2f}")
    print(f"Outliers removed: {len(data) - len(filtered_data)}")
    print(f"Normalized range: {normalized_data.min():.1f} to {normalized_data.max():.1f}")
    print("Insight: Masking allows us to clean data instantly without loops.\n")

def run_stock_analysis():
    print("<<< Project 2: Stock Price Analysis & Simulation >>>")

    daily_returns = np.random.normal(0.001, 0.02, 100)
    price_series = 100 * np.cumprod(1 + daily_returns)

    changes = np.diff(price_series) / price_series[:-1]

    moving_avg = np.array([np.mean(price_series[i:i+5]) for i in range(len(price_series)-5)])

    last_price = price_series[-1]
    volatility = np.std(daily_returns)

    simulated_returns = np.random.normal(0.001, volatility, (5, 10))
    simulated_prices = last_price * np.cumprod(1 + simulated_returns, axis=1)

    print(f"Current Stock Price: ${last_price:.2f}")
    print(f"Historical Volatility: {volatility:.4f}")
    print(f"Simulated price in 10 days (5 paths): {simulated_prices[:, -1]}")
    print("Insight: Random simulations help us visualize potential risk.\n")

def run_image_processing():
    print("<<< Project 3: Image Processing with NumPy >>>")


    image = np.zeros((10, 10))
    image[2:8, 2:8] = 150  # Draw a gray square in the middle
    image[4:6, 4:6] = 255  # Draw a white center

    print("Original Image Array (Center 4x4):")
    print(image[3:7, 3:7])

    brighter_image = np.clip(image + 50, 0, 255)

    inverted_image = 255 - image

    vertical_edges = np.diff(image, axis=0)
    horizontal_edges = np.diff(image, axis=1)
    img_norm = image / 255.0

    print("\nInverted Image (Center 4x4):")
    print(inverted_image[3:7, 3:7])
    print("\nVertical Edge Detection (Row differences):")
    print(vertical_edges[1:4, 1:4])
    print("\nInsight: In NumPy, an image is just a matrix. Filters are just math on that matrix.")


# Main Execution
if __name__ == "__main__":
    run_data_analysis_engine()
    run_stock_analysis()
    run_image_processing()