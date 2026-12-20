from sqlalchemy.types import TypeDecorator, Text


class EncryptedText(TypeDecorator):
    """
    Совместимый тип для учебного проекта.
    Хранит строку как обычный текст, чтобы не требовать внешних криптобиблиотек.
    """
    impl = Text
    cache_ok = True

    def process_bind_param(self, value, dialect):
        return value

    def process_result_value(self, value, dialect):
        return value
