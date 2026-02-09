import strawberry
from strawberry.fastapi import GraphQLRouter
from fastapi import FastAPI, HTTPException
from db import User, Post, engine
from sqlmodel import Session
from typing import List

@strawberry.type
class PostType:
  id:int
  title: str
  content: str
  author: "UserType"

@strawberry.type
class UserType:
  id: int
  name: str
  email: str
  posts: List[PostType]


@strawberry.type
class Query:
  @strawberry.field
  def get_user(self, id: int) -> UserType:
    with Session(engine) as session:
      user = session.get(User, id)
      if not user:
        raise HTTPException(status_code=404, detail="User not found")
      return UserType(id=user.id, name=user.name, email=user.email,posts=user.posts)

  @strawberry.field
  def get_posts(self, id: int) -> PostType:
    with Session(engine) as session:
      post = session.get(Post, id)
      if not post:
        raise HTTPException(status_code=404, detail="Post not found")
      return PostType(id=post.id, title=post.title, content=post.content, author=post.author)

@strawberry.type
class Mutation:
  @strawberry.mutation
  def create_user(self, name: str, email: str) -> UserType:
    with Session(engine) as session:
      new_user = User(name=name, email=email)
      session.add(new_user)
      session.commit()
      session.refresh(new_user)
      return UserType(id=new_user.id, name=new_user.name, email=new_user.email, posts = [])

  @strawberry.mutation
  def create_post(self, title: str, content: str, author_id: int) -> PostType:
    with Session(engine) as session:
      new_post = Post(title=title, content=content, author_id=author_id)
      session.add(new_post)
      session.commit()
      session.refresh(new_post)
      return PostType(id=new_post.id, title=new_post.title, content=new_post.content)

schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(schema)

app = FastAPI()

app.include_router(graphql_app, prefix="/graphql")