class SlideMakerError(Exception):
        """Базовая ошибка SlideMaker AI."""


        class AIServiceError(SlideMakerError):
            """Ошибка работы AI."""


            class ExportError(SlideMakerError):
                """Ошибка создания презентации."""


                class ProjectNotFoundError(SlideMakerError):
                    """Проект не найден."""