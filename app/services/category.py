from sqlalchemy.orm import Session

from app.repositories.category import CategoryRepository
from app.schemas.category import CategorySchema, CategoryCreateSchema, CategoryUpdateSchema

class CategoryNotFoundError(Exception):
    """Исключение, вызываемое, когда категория не найдена в базе данных"""

class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_repository = CategoryRepository(db)

    def list_categories(self) -> list[CategorySchema]:
        categories_orms = self.category_repository.get_all()
        return [CategorySchema.model_validate(category) for category in categories_orms]

    def create_category(self, category_create: CategoryCreateSchema) -> CategorySchema:
        category_orm = self.category_repository.create(name=category_create.name)
        self.db.commit()
        return CategorySchema.model_validate(category_orm)

    def update_category(self, category_id: str, category_update: CategoryUpdateSchema) -> CategorySchema:
        category_for_update = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_update:
            raise CategoryNotFoundError(f"Category with id {category_id} not found")
        if category_update.name:
            category_for_update.name = category_update.name
        self.db.commit()
        return CategorySchema.model_validate(category_for_update)

    def delete_category(self, category_id: str) -> CategorySchema:
        category_for_delete = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_delete:
            raise CategoryNotFoundError(f"Category with id {category_id} not found")
        self.category_repository.delete(category_for_delete)
        self.db.commit()
