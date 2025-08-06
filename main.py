import pandas as pd
from sklearn.linear_model import LinearRegression

try:
    df=pd.read_csv('data.csv')
except FileNotFoundError:
    print('csv not found')
    exit()

features=['square_feet','num_bedrooms']
target='price'

X=df[features]
y=df[target]

model=LinearRegression()
model.fit(X,y)

new_house = pd.DataFrame([[2500,4]],columns=features)
predicted_price = model.predict(new_house)

print("model trained successfully!")
print(f"Features of the new house:{new_house.values[0]}")
print(f"Predicted price: ${predicted_price[0]:,.2f}")