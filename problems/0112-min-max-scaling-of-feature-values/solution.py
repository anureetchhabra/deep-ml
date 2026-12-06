def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    mini = min(x)
    # maxi = max(x)
    diff = max(x) - mini
    # return (x - min(x))/( max(x) - min(x))
    return [(i-mini)/(diff) for i in x]