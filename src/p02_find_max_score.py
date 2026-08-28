def find_max_score(scores):
    max_score = scores[0]

    for i in range(len(scores) + 1):
        if scores[i] > max_score:
            max_score = scores[i]

    return max_score
