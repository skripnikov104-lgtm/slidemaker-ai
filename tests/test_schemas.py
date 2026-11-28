from schemas.presentation import Presentation, Slide


def test_create_slide():
    slide = Slide(
        title="Введение",
        slide_type="content",
        content=["Первый тезис", "Второй тезис"],
    )

    assert slide.title == "Введение"
    assert len(slide.content) == 2


def test_create_presentation():
    presentation = Presentation(
        title="Искусственный интеллект",
        topic="Развитие искусственного интеллекта",
        template="minimal",
        slides=[
            Slide(
                title="Введение",
                slide_type="title",
            ),
            Slide(
                title="Основная часть",
                slide_type="content",
            ),
        ],
    )

    assert len(presentation.slides) == 2
    assert presentation.template == "minimal"
