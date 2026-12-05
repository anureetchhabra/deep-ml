def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    a = len(movie)
    sum = 0
    for i in range(a):
        sum+= taste[i] * movie[i]

    return (sum) 
