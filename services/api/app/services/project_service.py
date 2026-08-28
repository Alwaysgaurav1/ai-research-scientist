import uuid
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.schemas.common import PaginatedResponse
from app.utils.pagination import paginate

class ProjectService:
    @staticmethod
    async def create_project(db: AsyncSession, data: ProjectCreate, user_id: Optional[uuid.UUID] = None) -> Project:
        db_project = Project(
            user_id=user_id,
            title=data.title,
            research_question=data.research_question,
            description=data.description,
            settings=data.settings
        )
        db.add(db_project)
        await db.commit()
        await db.refresh(db_project)
        return db_project

    @staticmethod
    async def get_project(db: AsyncSession, project_id: uuid.UUID) -> Optional[Project]:
        result = await db.execute(select(Project).where(Project.id == project_id))
        return result.scalars().first()

    @staticmethod
    async def list_projects(db: AsyncSession, user_id: Optional[uuid.UUID], page: int, page_size: int) -> PaginatedResponse:
        query = select(Project)
        if user_id:
            query = query.where(Project.user_id == user_id)
            
        total_result = await db.execute(select(func.count()).select_from(query.subquery()))
        total = total_result.scalar() or 0
        
        query = query.order_by(desc(Project.created_at)).offset((page - 1) * page_size).limit(page_size)
        result = await db.execute(query)
        items = result.scalars().all()
        
        for item in items:
            item.paper_count = 0
            item.hypothesis_count = 0
            
        return paginate(list(items), total, page, page_size)

    @staticmethod
    async def update_project(db: AsyncSession, project_id: uuid.UUID, data: ProjectUpdate) -> Optional[Project]:
        project = await ProjectService.get_project(db, project_id)
        if not project:
            return None
            
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(project, key, value)
            
        await db.commit()
        await db.refresh(project)
        return project

    @staticmethod
    async def delete_project(db: AsyncSession, project_id: uuid.UUID) -> bool:
        project = await ProjectService.get_project(db, project_id)
        if not project:
            return False
            
        await db.delete(project)
        await db.commit()
        return True