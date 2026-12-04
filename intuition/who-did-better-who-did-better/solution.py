import numpy as np
def standout(score, class_scores):
    class_scores = np.array(class_scores)
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    class_mean = np.mean(class_scores)
    class_std = np.std(class_scores)

    if (class_mean == score):
        return 0
    else:
        return (score - class_mean)/ class_std
    # else:
    #     return class_mean - score
