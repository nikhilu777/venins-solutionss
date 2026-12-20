from flask import render_template, request

from app.blueprints.blog import blog_bp
from app.models import Post


@blog_bp.route("/insights")
def insights():
    category = request.args.get("category", "")
    query = Post.query.filter_by(status="published")
    if category:
        query = query.filter(Post.category.has(name=category))
    posts = query.order_by(Post.published_at.desc()).all()
    return render_template("pages/insights.html", posts=posts, category=category)


@blog_bp.route("/insights/<slug>")
def insight_detail(slug):
    post = Post.query.filter_by(slug=slug, status="published").first()
    if not post:
        return render_template("errors/404.html"), 404
    related = Post.query.filter(Post.status == "published", Post.id != post.id).limit(3).all()
    return render_template("pages/insight_detail.html", post=post, related=related)
