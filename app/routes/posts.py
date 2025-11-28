from flask import Blueprint, render_template, redirect, url_for
from ..extensions import db
from ..forms import AddPostForm
from ..models import Post, User, Tag


posts_bp = Blueprint("posts", __name__)


@posts_bp.route("/add_post", methods=["GET", "POST"])
def add_post():
    form = AddPostForm()

    # Динамічно заповнюємо select options
    form.user_id.choices = [(u.id, u.username) for u in User.query.all()]
    form.tags.choices = [(t.id, t.name) for t in Tag.query.all()]

    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            user_id=form.user_id.data
        )

        selected_tags = Tag.query.filter(Tag.id.in_(form.tags.data)).all()
        post.tags.extend(selected_tags)

        db.session.add(post)
        db.session.commit()

        return redirect(url_for("posts.post_view", post_id=post.id))

    return render_template("add_post.html", form=form)


@posts_bp.route("/posts/<int:post_id>")
def post_view(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template("post_view.html", post=post)

