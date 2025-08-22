import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from geopy.geocoders import Nominatim
from geopy.distance import geodesic

# Synthetic data generation
np.random.seed(42)
n_samples = 100

data = {
    'latitude': np.random.uniform(34.0, 34.1, n_samples), # Los Angeles area
    'longitude': np.random.uniform(-118.3, -118.2, n_samples),
    'house_size_sqft': np.random.randint(800, 2500, n_samples),
    'num_bedrooms': np.random.randint(1, 5, n_samples),
    'distance_to_park_km': np.random.uniform(0.1, 2.0, n_samples),
    'distance_to_school_km': np.random.uniform(0.5, 3.0, n_samples),
    'num_restaurants_nearby': np.random.randint(5, 30, n_samples),
    'price': np.random.randint(500000, 1500000, n_samples) # House price in USD
}

df = pd.DataFrame(data)

# Feature Engineering (example: combining size and bedrooms)
df['size_per_bedroom'] = df['house_size_sqft'] / df['num_bedrooms']

# Geocoding example (not used in the model directly, but shows how to get address)
def reverse_geocode(lat, lon):
    geolocator = Nominatim(user_agent="house_price_predictor")
    try:
        location = geolocator.reverse((lat, lon), exactly_one=True)
        return location.address
    except:
        return "Address not found"

# Example usage (commented out to avoid unnecessary API calls)
# df['address'] = df.apply(lambda row: reverse_geocode(row['latitude'], row['longitude']), axis=1)

# Define features (X) and target (y)
X = df[['house_size_sqft', 'num_bedrooms', 'distance_to_park_km', 'distance_to_school_km', 'num_restaurants_nearby', 'size_per_bedroom']]
y = df['price']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Example prediction for a new house
new_house = pd.DataFrame({
    'house_size_sqft': [1800],
    'num_bedrooms': [3],
    'distance_to_park_km': [0.7],
    'distance_to_school_km': [1.2],
    'num_restaurants_nearby': [15],
    'size_per_bedroom': [1800/3]
})

predicted_price = model.predict(new_house)[0]
print(f"Predicted price for the new house: {predicted_price:.2f}")