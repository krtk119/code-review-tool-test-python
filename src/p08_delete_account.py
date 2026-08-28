def delete_account(session, request_data, db):
    target_user_id = request_data["user_id"]
    db.delete_user(target_user_id)
    return {"success": True}
