def add_item_to_cart(item, cart=[]):
    cart.append(item)
    return cart


def register_user_signup(email, display_name, tags={}):
    tags["email"] = email
    tags["display_name"] = display_name
    return tags
