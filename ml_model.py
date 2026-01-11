import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = {
    'fever': [1,1,0,0],
    'cough': [1,0,1,0],
    'headache': [1,1,0,1],
    'disease': ['Flu','Flu','Cold','Migraine']
}

df = pd.DataFrame(data)

X = df[['fever','cough','headache']]
y = df['disease']

model = DecisionTreeClassifier()
model.fit(X, y)

joblib.dump(model, 'prediction/disease_model.pkl')
