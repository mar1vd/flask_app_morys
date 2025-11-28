from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, ForeignKey
from ..extensions import db

post_tag = db.Table(
    "post_tag",
    db.Column("post_id", Integer, ForeignKey("posts.id"), primary_key=True),
    db.Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True)
)

class Post(db.Model):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))

    author = relationship("User", back_populates="posts")

    tags = relationship("Tag", secondary=post_tag, back_populates="posts")
