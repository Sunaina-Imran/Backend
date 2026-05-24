from fastapi import APIRouter, HTTPException
from models.request_models import PostRequest
from services.post_generator import generate_post
from database import SessionLocal
from models.DB_model import Post

router = APIRouter()


@router.post("/generate-post")
async def generate_linkedin_post(request: PostRequest):
    try:
        result = generate_post(
            topic=request.topic,
            length=request.length.capitalize(),
            language=request.language.capitalize()
        )
        return {
            "success": True,
            "post": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/save-post")
async def save_post(request: PostRequest):
    db = SessionLocal()
    try:
        word_count = len(request.post.split()) if request.post else 0
        new_post = Post(
            title=request.topic,
            tone=request.tone,
            language=request.language,
            content=request.post,
            word_count=word_count
        )

        db.add(new_post)
        db.commit()
        db.refresh(new_post)

        return {
            "success": True,
            "id": new_post.id
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()


@router.get("/get-posts")
async def get_posts():
    db = SessionLocal()
    try:
        posts = db.query(Post).order_by(Post.created_at.desc()).limit(5).all()

        return {
            "success": True,
            "posts": [
                {
                    "id": p.id,
                    "title": p.title,
                    "tone": p.tone,
                    "language": p.language,
                    "content": p.content,
                    "word_count": p.word_count,
                    "created_at": p.created_at
                }
                for p in posts
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()
        