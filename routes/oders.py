from fastapi import APIRouter, Depends, HTTPException, Query
from datetime import date, datetime, timezone
from database import get_session
from models import Order, OrderCreate, OrderUpdate, OrderResponse, StatusLog, OrderStatus
from sqlmodel import Session, select


oderRouter = APIRouter(
    prefix="/oders",
    tags=["oders"]
)

# Create a new order
@oderRouter.post("/", response_model=Order)
def create_order(order: OrderCreate, session: Session =Depends(get_session)):
    try:
        db_order = Order(**order.model_dump())
        session.add(db_order)
        session.commit()
        session.refresh(db_order)
        return db_order
    except Exception as e:
        print(f"Error creating order: {e}")
        session.rollback()
        raise HTTPException(
            status_code=500, 
            detail="Internal Server Error"
            )

# Get all orders with optional filtering by status
@oderRouter.get("/", response_model=list[Order])
def list_oders(
    status: OrderStatus | None =  Query(None, description="Filter orders by status"),
    created_date: date | None = Query(None, description="Filter orders by creation date (YYYY-MM-DD)"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=50, description="Maximum number of records to return"),
    session: Session = Depends(get_session)
):

    try:
        query = select(Order)

        if status:
            query = query.where(Order.status == status)

        if created_date:
            start = datetime.combine(created_date, datetime.min.time(), tzinfo=timezone.utc)
            end = datetime.combine(created_date, datetime.max.time(), tzinfo=timezone.utc)
            query = query.where(Order.created_at >= start, Order.created_at <= end)

        query = query.offset(skip).limit(limit)

        return session.exec(query).all()

    except Exception as e:
        print(f"Error listing orders: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Internal Server Error"
            )