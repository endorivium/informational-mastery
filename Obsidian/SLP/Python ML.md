[fit() vs transform() vs fit_transform()](https://www.geeksforgeeks.org/python/what-is-the-difference-between-transform-and-fit_transform-in-sklearn-python/) are commonly used while preprocessing data. Uses transformers such as *scaling, encoding, feature selection and dimensionality reduction*.
- fit() learns params required for transformer algo
- transform() applies the transformation using the params learned during fit()
- fit_transform() is a combined sequential operation of the previous two in one

```
from sklearn.preprocessing import StandardScaler
data = [[1, 10],
        [2, 20],
        [3, 30]]
scaler = StandardScaler()

scaler.fit(data)
transformed_data = scaler.transform(data)

## transformed_data = scaler.fit_transform(data)

print(transformed_data)`
```

