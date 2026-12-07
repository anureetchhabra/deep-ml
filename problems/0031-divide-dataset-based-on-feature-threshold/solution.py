import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    low = []
    high = []
    for fi in X:
        if fi[feature_i] >= threshold:
            high.append(fi)
        else:
            low.append(fi)
    return [np.array(high), np.array(low)]