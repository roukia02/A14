from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
appointments = []

class Patient(BaseModel):
    name: str
    age: int

class Treatment(BaseModel):
    service_name: str
    cost: float

class Appointment(BaseModel):
    patient: Patient
    treatments: list[Treatment]
    insurance_coverage: float = Field(default=0.0)

@app.post("/book-appointment")
def book_appointment(appointment: Appointment):
    subtotal = sum(t.cost for t in appointment.treatments)
    discount = subtotal * appointment.insurance_coverage
    total_to_pay = subtotal - discount
    appointments.append(appointment)
    return {
        "message": "Appointment booked successfully!",
        "total_to_pay": total_to_pay,
        "appointment": appointment
    }

@app.get("/appointments")
def get_appointments():
    return appointments
