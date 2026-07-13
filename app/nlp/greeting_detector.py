GREETINGS = [

    "hello",

    "hi",

    "good morning",

    "good afternoon",

    "good evening",

    "namaste",

]


def is_greeting(text: str):

    text = text.lower().strip()

    return any(
        greeting in text
        for greeting in GREETINGS
    )