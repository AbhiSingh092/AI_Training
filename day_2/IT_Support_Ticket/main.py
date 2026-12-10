from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import engine, get_db, Base
from models.ticket_model import SupportTicket

from schemas.ticket_schema import (
    SupportTicketCreate,
    SupportTicketUpdate,
    SupportTicketResponse
)

from services import ticket_service


Base.metadata.create_all(bind=engine)

app = FastAPI(title="IT Support Ticket Management System")


# 1. Get All Tickets
@app.get("/tickets/", response_model=list[SupportTicketResponse])
def GetAllTickets(db: Session = Depends(get_db)):
    return ticket_service.GetAllTickets(db)


# 2. Get High Priority Tickets
@app.get("/tickets/high-priority/", response_model=list[SupportTicketResponse])
def GetHighPriorityTickets(db: Session = Depends(get_db)):
    return ticket_service.GetHighPriorityTickets(db)


# 3. Get Ticket By ID
@app.get("/tickets/{ticketId}", response_model=SupportTicketResponse)
def GetTicketById(ticketId: int, db: Session = Depends(get_db)):

    ticket = ticket_service.GetTicketById(db, ticketId)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


# 4. Add Ticket
@app.post("/tickets/", response_model=SupportTicketResponse)
def AddTicket(
    ticket: SupportTicketCreate,
    db: Session = Depends(get_db)
):
    return ticket_service.AddTicket(db, ticket)


# 5. Delete Ticket
@app.delete("/tickets/{ticketId}")
def DeleteTicket(ticketId: int, db: Session = Depends(get_db)):

    ticket = ticket_service.DeleteTicket(db, ticketId)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return {"message": "Ticket deleted successfully"}


# 6. Update Ticket
@app.put("/tickets/{ticketId}", response_model=SupportTicketResponse)
def UpdateTicket(
    ticketId: int,
    ticket: SupportTicketUpdate,
    db: Session = Depends(get_db)
):

    updated_ticket = ticket_service.UpdateTicket(
        db,
        ticketId,
        ticket
    )

    if updated_ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return updated_ticket