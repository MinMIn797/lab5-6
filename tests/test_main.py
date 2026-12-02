from my_app.main import UserData
def test_user_validation():
    raw_json = '{"id": 101, "username": "student_dev"}'
    user = UserData.model_validate_json(raw_json)
    assert user.id == 101
    assert user.username == "student_dev"
    assert user.is_active is True