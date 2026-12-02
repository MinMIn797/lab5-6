from loguru import logger
from pydantic import BaseModel, ValidationError


class UserData(BaseModel):
    id: int
    username: str
    is_active: bool = True


def run():
    logger.info("Запуск приложения")
    raw_json = '{"id": 101, "username": "student_dev"}'

    try:
        user = UserData.model_validate_json(raw_json)
        logger.success(f"Данные валидированы: {user.model_dump()}")
    except ValidationError as exc:
        logger.error(f"Ошибка валидации: {exc}")

    input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    run()