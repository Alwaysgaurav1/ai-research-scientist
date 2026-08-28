from app.schemas.common import PaginatedResponse

def paginate(items: list, total: int, page: int, page_size: int) -> PaginatedResponse:
    total_pages = (total + page_size - 1) // page_size
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )