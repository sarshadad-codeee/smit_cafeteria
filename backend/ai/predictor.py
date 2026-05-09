from sklearn.linear_model import LinearRegression
import numpy as np

def predict_demand():
    X = np.array([[1],[2],[3],[4]])
    y = np.array([50,60,70,90])
    model = LinearRegression()
    model.fit(X,y)
    return int(model.predict([[5]])[0])
