from random import randint

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import delete, select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import Order, OrderItem, User
from ..schemas import OrderCreateRequest, OrderItemOut, OrderListResponse, OrderOut
from ..services import track_event

router = APIRouter(prefix="/api/orders", tags=["Orders"])


def _order_response(order: Order) -> OrderOut:
    return OrderOut(
        id=order.id,
        public_number=order.public_number,
        user_id=order.user_id,
        customer_name=order.customer_name,
        phone=order.phone,
        address=order.address,
        entrance=order.entrance,
        floor=order.floor,
        comment=order.comment,
        payment_method=order.payment_method,
        total_amount=order.total_amount,
        risk_summary=order.risk_summary,
        status=order.status,
        created_at=order.created_at,
        items=[
            OrderItemOut(
                id=item.id,
                dish_id=item.dish_id,
                dish_name=item.dish_name,
                restaurant_name=item.restaurant_name,
                quantity=item.quantity,
                unit_price=item.unit_price,
                line_total=item.line_total,
                safety_label=item.safety_label,
                is_risky=item.is_risky,
            )
            for item in order.items
        ],
    )


def _new_public_number(db: Session) -> str:
    for _ in range(20):
        number = str(randint(1000, 9999))
        exists = db.scalar(select(Order.id).where(Order.public_number == number))
        if not exists:
            return number
    raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not allocate order number")


@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreateRequest, db: Session = Depends(get_db)) -> OrderOut:
    user = db.scalar(select(User).where(User.id == payload.user_id))
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    order = Order(
        public_number=_new_public_number(db),
        user_id=user.id,
        customer_name=payload.customer_name,
        phone=payload.phone,
        address=payload.address,
        entrance=payload.entrance,
        floor=payload.floor,
        comment=payload.comment,
        payment_method=payload.payment_method,
        risk_summary=payload.risk_summary,
        status="created",
    )
    db.add(order)
    db.flush()

    total = 0
    for item in payload.items:
        line_total = item.unit_price * item.quantity
        total += line_total
        db.add(
            OrderItem(
                order_id=order.id,
                dish_id=item.dish_id,
                dish_name=item.dish_name,
                restaurant_name=item.restaurant_name,
                quantity=item.quantity,
                unit_price=item.unit_price,
                line_total=line_total,
                safety_label=item.safety_label,
                is_risky=item.is_risky,
            )
        )

    order.total_amount = total
    track_event(
        db,
        event_name="order_created",
        user_id=user.id,
        payload={
            "order_id": order.id,
            "public_number": order.public_number,
            "total_amount": total,
            "payment_method": order.payment_method,
            "items_count": len(payload.items),
        },
    )
    db.commit()

    saved = db.scalar(
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.id == order.id)
    )
    return _order_response(saved)


@router.get("", response_model=OrderListResponse)
def list_orders(
    user_id: int = Query(..., ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> OrderListResponse:
    user_exists = db.scalar(select(User.id).where(User.id == user_id))
    if not user_exists:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    orders = list(
        db.scalars(
            select(Order)
            .options(selectinload(Order.items))
            .where(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
            .limit(limit)
        ).all()
    )
    return OrderListResponse(user_id=user_id, total=len(orders), items=[_order_response(order) for order in orders])


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
def clear_orders(user_id: int = Query(..., ge=1), db: Session = Depends(get_db)) -> None:
    user_exists = db.scalar(select(User.id).where(User.id == user_id))
    if not user_exists:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    order_ids = select(Order.id).where(Order.user_id == user_id)
    db.execute(delete(OrderItem).where(OrderItem.order_id.in_(order_ids)))
    db.execute(delete(Order).where(Order.user_id == user_id))
    track_event(db, event_name="orders_cleared", user_id=user_id, payload={})
    db.commit()
