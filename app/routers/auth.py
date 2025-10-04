from fastapi import status, HTTPException, Response, Depends, APIRouter
from .. import models, schemas, utils, oauth2
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    tags = ["Authentication"]
)

@router.post("/login")
def login(user_credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    user_query = db.query(models.User).filter(models.User.email == user_credentials.email)
    user = user_query.first()
    print(user)

    if user == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Invalid Credentials!")
    
    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Invalid Credentials")
    access_token = oauth2.create_access_token(data= {"user_id": user.id})
    return {"token": access_token, "token_type": "bearer"}