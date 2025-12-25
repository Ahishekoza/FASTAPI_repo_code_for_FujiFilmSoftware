from passlib.context import CryptContext # type: ignore

pw_context =  CryptContext(schemes=["argon2"]) # pyright: ignore[reportUndefinedVariable]

def hash_password(plainpassword:str)->str:
    #--convert plain password in to hashed password
    hashed_password = pw_context.hash(plainpassword)
    return hashed_password

def verify_password(hashed_password:str,user_entered_password:str)->bool:
    #--verify the existing password present in the db and user entered password
    return pw_context.verify(user_entered_password,hashed_password)