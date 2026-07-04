from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class TaskLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTaskLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    due_date_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    due_date_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    theme: Optional[str]=None
    notifications_enabled: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    list_id: Optional[int]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    due_date_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    due_date_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=50)
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskListsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=50)
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskListsIdQueryParams(BaseModel):
    """Query parameter validation for get_task_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
