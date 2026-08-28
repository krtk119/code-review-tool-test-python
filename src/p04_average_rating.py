def get_average_rating(reviews):
    total = sum(review["rating"] for review in reviews)
    return total / len(reviews)


def format_rating_label(reviews):
    avg = get_average_rating(reviews)
    return f"{avg:.1f} out of 5"
