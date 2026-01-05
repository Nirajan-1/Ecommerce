from fastapi import Depends, HTTPException, status
from backend.app.dependencies.auth import get_current_user
from backend.app.models.users import User

def require_role(*allowed_roles: str):
    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(status_code=402, detail="Access Denied")
        
        return current_user
    
    return role_checker

