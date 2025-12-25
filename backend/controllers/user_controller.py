from backend.schemas import UserCreate, UserUpdate 
from backend.models import UserModel
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException , UploadFile ,Body
from sqlalchemy.future import select 
from sqlalchemy.orm import selectinload
from backend.utils import hash_password , verify_password
import pandas as pd
from io import BytesIO
from backend.schemas import UserOutWithoutTodos



# --- User Controller Functions ---
# Create a new user
# requirements: db: AsyncSession, user_create: UserCreate
# returns: UserModel

async def create_user(db: AsyncSession, user_create: UserCreate) :
    # Check if username or email already exists
    existing_user = await db.execute(select(UserModel).where(UserModel.email == user_create.email))
    # Raise error if email already exists
    if existing_user.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pw = hash_password(user_create.password)

    new_user = UserModel(
        username= user_create.username, 
        email= user_create.email, 
        password=hashed_pw
    )
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # ---Lazy 
    result = await db.execute(
        select(UserModel)
        .options(selectinload(UserModel.todos))
        .where(UserModel.id == new_user.id)
    )
    user_with_todos = result.scalars().first()
    return {"message": f"User {user_with_todos.email} added successfully"}


# --- create users using excel
async def upload_user_using_excel(db : AsyncSession , file: UploadFile )->str:
  #read content 
  content = await file.read()
  #Convert Bytes to dataFrame
  df = pd.read_excel(BytesIO(content),sheet_name="Sheet2")
  # Appending all the records in the array  
  user_add_all=[]
  # Loop through rows and create a user object which will be added in the data base   
  for _,row in df.iterrows():
     hash_pw = hash_password(str(row["password"]))
     user = UserModel(
         username =  row["username"],
         email = row["email"],
         password = hash_pw
        )
     user_add_all.append(user)
    
  # Adding all ther users at once 
  db.add_all(user_add_all)
  await db.commit()
  return {"message":f"{len(user_add_all)} users added successfully"}


# Get all users 
# requirement : db : AsyncSession
# return list[UserModel]
async def get_all_users(db: AsyncSession , page: int , limit: int )->dict:
   offset = (page - 1) * limit
   result =  await db.execute(select(UserModel).offset(offset).limit(limit))
   users = result.scalars().all()
   totalItems = len(users)
   pages = totalItems / limit
   current_page = page
   
#    -----

   user_list = [UserOutWithoutTodos.model_validate(u) for u in users]
   
   if not users :
       raise HTTPException(status_code=404,detail="Error fetching users")
   return {"users":user_list,"len":totalItems,"pages":pages,"current_page":current_page}

# Get user by ID
# requirements: db: AsyncSession, user_id: int
# returns: UserModel | None
async def get_user_by_id(db: AsyncSession, user_id: int) -> UserModel:
    print("Step 2")
    result = await db.execute(
        select(UserModel)
        .options(selectinload(UserModel.todos)) 
        .where(UserModel.id == user_id)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

#--Update user info
# requirement : db : AsyncSession , user_id:int ,user_data:UserUpdate
# return : UserModel
async def update_user(db:AsyncSession,user_id:int,user_data:UserUpdate)->UserModel:
   result =  await db.execute(select(UserModel).where(UserModel.id == user_id))
   existing_user = result.scalar_one_or_none()
   #--if no user present thow exception
   if not existing_user:
       raise HTTPException(status_code=404,detail="User not found")
   #--update user only non null values
   for key,value in user_data.model_dump(exclude_unset=True).items():
       if key == "password" and value:
           value=hash_password(value)
       setattr(existing_user,key,value)
   # Step 3: Commit the transaction
   await db.commit()
   # Step 4: Refresh the instance to get updated data from DB
   await db.refresh(existing_user)
   
   return existing_user


#---verify the password
async def verify_password_check(db: AsyncSession, user_id: int, password: str ):
   print("Step2")
   user = await db.execute(select(UserModel).where(UserModel.id == user_id))
   existingUser = user.scalar_one_or_none()
   is_valid = verify_password(existingUser.password,password)
   return {"message":f"Entered password matches with the db {is_valid}"}
   

   