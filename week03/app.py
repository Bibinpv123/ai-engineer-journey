# week03/app.py
from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlmodel import Session, select
from starlette.exceptions import HTTPException as StarletteHTTPException
from week03.db import get_session, init_db
from week03.models import Ticket, TicketCreate, TicketUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Support Tickets API", lifespan=lifespan)
SessionDep = Annotated[Session, Depends(get_session)]


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return JSONResponse(status_code=exc.status_code,
                        content={"error": exc.status_code, "message": exc.detail})


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    fields = [".".join(str(p) for p in e["loc"][1:]) + ": " + e["msg"] for e in exc.errors()]
    return JSONResponse(status_code=422,
                        content={"error": 422, "message": "Invalid request", "fields": fields})


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tickets", status_code=201, response_model=Ticket)
def create_ticket(body: TicketCreate, session: SessionDep):
    ticket = Ticket.model_validate(body)
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


@app.get("/tickets", response_model=list[Ticket], operation_id="list_tickets")
def list_tickets(session: SessionDep,
                 status: str | None = None,
                 limit: int = Query(20, ge=1, le=100),
                 offset: int = Query(0, ge=0)):
    """List support tickets, newest first. Filter by status (open or closed)."""
    stmt = select(Ticket).order_by(Ticket.created_at.desc())
    if status:
        stmt = stmt.where(Ticket.status == status)
    return session.exec(stmt.offset(offset).limit(limit)).all()


@app.get("/tickets/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int, session: SessionDep):
    ticket = session.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(404, "Ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=Ticket)
def update_ticket(ticket_id: int, body: TicketUpdate, session: SessionDep):
    ticket = get_ticket(ticket_id, session)
    ticket.sqlmodel_update(body.model_dump(exclude_unset=True))
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket

# run: uv run fastapi dev week03/app.py   → test in /docs
