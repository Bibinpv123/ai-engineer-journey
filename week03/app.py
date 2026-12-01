# week03/app.py
import contextvars
import hashlib
import hmac
import json
import logging
import os
import time
import uuid
from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import BackgroundTasks, Depends, FastAPI, Header, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select
from starlette.exceptions import HTTPException as StarletteHTTPException
from week03.db import get_session, init_db
from week03.models import Customer, CustomerCreate, Product, ProductCreate, Ticket, TicketCreate, TicketUpdate
from week03.auth import issue_token, require_scope


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Support Tickets API", lifespan=lifespan)

request_id = contextvars.ContextVar("request_id", default="-")


class RequestIdFilter(logging.Filter):
    def filter(self, record):
        record.request_id = request_id.get()
        return True


logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s [%(request_id)s] %(message)s")
for handler in logging.getLogger().handlers:
    handler.addFilter(RequestIdFilter())
log = logging.getLogger("support")


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    rid = request.headers.get("x-request-id", uuid.uuid4().hex[:8])
    request_id.set(rid)
    log.info("%s %s", request.method, request.url.path)
    response = await call_next(request)
    response.headers["x-request-id"] = rid
    return response

SessionDep = Annotated[Session, Depends(get_session)]
READ = [Depends(require_scope("tickets:read"))]
WRITE = [Depends(require_scope("tickets:write"))]

app.post("/token")(issue_token)

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "whsec-dev").encode()


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return JSONResponse(status_code=exc.status_code,
                        content={"error": exc.status_code, "message": exc.detail})


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    fields = [".".join(str(p) for p in e["loc"][1:]) + ": " + e["msg"] for e in exc.errors()]
    return JSONResponse(status_code=422,
                        content={"error": 422, "message": "Invalid request", "fields": fields})


@app.exception_handler(IntegrityError)
async def integrity_error(request: Request, exc: IntegrityError):
    return JSONResponse(status_code=409,
                        content={"error": 409, "message": "Conflicts with existing data"})


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tickets", status_code=201, response_model=Ticket, dependencies=WRITE)
def create_ticket(body: TicketCreate, session: SessionDep):
    ticket = Ticket.model_validate(body)
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


@app.get("/tickets", response_model=list[Ticket], operation_id="list_tickets", dependencies=READ)
def list_tickets(session: SessionDep,
                 status: str | None = None,
                 limit: int = Query(20, ge=1, le=100),
                 offset: int = Query(0, ge=0)):
    """List support tickets, newest first. Filter by status (open or closed)."""
    stmt = select(Ticket).order_by(Ticket.created_at.desc())
    if status:
        stmt = stmt.where(Ticket.status == status)
    return session.exec(stmt.offset(offset).limit(limit)).all()


@app.get("/tickets/{ticket_id}", response_model=Ticket, dependencies=READ)
def get_ticket(ticket_id: int, session: SessionDep):
    ticket = session.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(404, "Ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=Ticket, dependencies=WRITE)
def update_ticket(ticket_id: int, body: TicketUpdate, session: SessionDep):
    ticket = get_ticket(ticket_id, session)
    ticket.sqlmodel_update(body.model_dump(exclude_unset=True))
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


@app.post("/customers", status_code=201, response_model=Customer, dependencies=WRITE)
def create_customer(body: CustomerCreate, session: SessionDep):
    customer = Customer.model_validate(body)
    session.add(customer); session.commit(); session.refresh(customer)
    return customer


@app.get("/customers", response_model=list[Customer], dependencies=READ)
def list_customers(session: SessionDep):
    return session.exec(select(Customer)).all()


@app.get("/customers/{customer_id}/tickets", response_model=list[Ticket], dependencies=READ)
def customer_tickets(customer_id: int, session: SessionDep):
    if not session.get(Customer, customer_id):
        raise HTTPException(404, "Customer not found")
    return session.exec(select(Ticket).where(Ticket.customer_id == customer_id)).all()


@app.post("/products", status_code=201, response_model=Product, dependencies=WRITE)
def create_product(body: ProductCreate, session: SessionDep):
    product = Product.model_validate(body)
    session.add(product); session.commit(); session.refresh(product)
    return product


@app.get("/products", response_model=list[Product], dependencies=READ)
def list_products(session: SessionDep):
    return session.exec(select(Product)).all()


def process_event(event: dict) -> None:
    time.sleep(3)    # pretend this calls an LLM or another API
    log.info("processed event %s for case %s", event["event"], event["case_id"])


@app.post("/webhooks/crm")
async def crm_webhook(request: Request, background: BackgroundTasks,
                      x_signature: str = Header()):
    body = await request.body()
    expected = hmac.new(WEBHOOK_SECRET, body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_signature):
        raise HTTPException(401, "bad signature")
    background.add_task(process_event, json.loads(body))
    return {"received": True}

# run: uv run fastapi dev week03/app.py   → test in /docs
