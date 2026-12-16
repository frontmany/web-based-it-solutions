from datetime import datetime

from blog.comment import Comment
from blog.person.name import Name
from blog.person.person import Person
from blog.post import Post


def main() -> None:
    author = Person(Name("Иван", "Иванов"), datetime.now())
    reader = Person(Name("Анна", "Петрова"), datetime.now())
    post = Post(author, "Сегодня открыл блог.")
    comment = Comment(reader, post, "Поздравляю с первым постом!")
    print(post)
    print(comment)


if __name__ == "__main__":
    main()
