from sqlalchemy.orm import Session
from models.ticket_model import SupportTicket


# 1. Get all tickets
def GetAllTickets(db: Session):
    return db.query(SupportTicket).all()


# 2. Get ticket by ID
def GetTicketById(db: Session, ticketId: int):
    return db.query(SupportTicket).filter(
        SupportTicket.TicketId == ticketId
    ).first()


# 3. Add ticket
def AddTicket(db: Session, ticket):
    new_ticket = SupportTicket(**ticket.model_dump())

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket


# 4. Delete ticket
def DeleteTicket(db: Session, ticketId: int):
    ticket = GetTicketById(db, ticketId)

    if ticket is None:
        return None

    db.delete(ticket)
    db.commit()

    return ticket


# 5. Update ticket
def UpdateTicket(db: Session, ticketId: int, ticket):
    existing_ticket = GetTicketById(db, ticketId)

    if existing_ticket is None:
        return None

    existing_ticket.EmployeeName = ticket.EmployeeName
    existing_ticket.IssueTitle = ticket.IssueTitle
    existing_ticket.IssueDescription = ticket.IssueDescription
    existing_ticket.Priority = ticket.Priority
    existing_ticket.Status = ticket.Status

    db.commit()
    db.refresh(existing_ticket)

    return existing_ticket


# 6. Get all High Priority tickets
def GetHighPriorityTickets(db: Session):
    return db.query(SupportTicket).filter(
        SupportTicket.Priority == "High"
    ).all()