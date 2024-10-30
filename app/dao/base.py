"""DAO Abstract Base Class."""

from abc import ABC
from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union

from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.base_class import Base

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class BaseDAO(ABC, Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """Abstract base DAO with CRUD actions."""

    def __init__(self, model: Type[ModelType], create_schema: Type[CreateSchemaType]):
        """
        DAO object with default methods to Create, Read, Update, Delete (CRUD).

        **Parameters**

        * `model`: A SQLAlchemy model class
        * `schema`: A Pydantic model (schema) class
        """
        self.model = model
        self.create_schema = create_schema

    def find_one(self, db: Session, id: Any) -> Optional[ModelType]:
        """Get entity by id.

        Args:
            db (Session): Database session.
            id (Any): Entity identifier in database.

        Returns:
            Optional[ModelType]: Found entity, else None.
        """
        return db.query(self.model).filter(self.model.id == id).first()

    def find_all(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        """Find all entitie.

        Args:
            db (Session): Database session.
            skip (int, optional): Number of records to skip. Defaults to 0.
            limit (int, optional): Maximal number of records to select. Defaults to 100.

        Returns:
            List[ModelType]: List of all entities in range (skip, limit).
        """
        return db.query(self.model).offset(skip).limit(limit).all()

    def create(self, db: Session, *, obj_in: CreateSchemaType) -> ModelType:
        """Create an entity.

        Args:
            db (Session): Database session.
            obj_in (CreateSchemaType): Input object.

        Returns:
            ModelType: Created entity.
        """
        obj_in_data = jsonable_encoder(obj_in)
        db_obj = self.model(**obj_in_data)  # type: ignore
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: ModelType,
        obj_in: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ModelType:
        """Update an entity.

        Args:
            db (Session): Database session.
            db_obj (ModelType): The entity to update in database.
            obj_in (Union[UpdateSchemaType, Dict[str, Any]]): Input object with fields to update.

        Returns:
            ModelType: Updated model.
        """
        obj_data = jsonable_encoder(db_obj, custom_encoder={bytes: lambda x: None})
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.model_dump(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def upsert(self, db: Session, objects: list[dict]):
        """Update or Insert JSON objects.

        Args:
            db (Session): Database session.
            objects (list[dict]): The dicts of entities to persist in database.

        Returns:
            int: Number of entity persisted.
        """
        # Create a dictionnary mapping each id to its obj instance.
        objs_dict: dict[int, ModelType] = {}
        for obj in objects:
            obj_in_data = jsonable_encoder(self.create_schema(**obj))
            objs_dict[obj["id"]] = self.model(**obj_in_data)  # type: ignore

        # Only merge those jobs which already exist in the database
        for saved_obj in (
            db.query(self.model).filter(self.model.id.in_(objs_dict.keys())).all()
        ):
            db.merge(objs_dict.pop(saved_obj.id))
        # Only add the objects which did not exist in the database
        new_objs = objs_dict.values()
        db.add_all(new_objs)
        db.commit()
        return len(new_objs)

    def remove(self, db: Session, *, id: int) -> Optional[ModelType]:
        """Delete an entity.

        Args:
            db (Session): Database session.
            id (int): Entity identifier in database.

        Returns:
            ModelType: Deleted model.
        """
        obj = self.find_one(db, id)
        db.delete(obj)
        db.commit()
        return obj
