class Doctor:
    def __init__(self, name, department, contact_info):
        self.name = name
        self.department = department
        self.contact_info = contact_info
        self.available = True


class Patient:
    def __init__(self, name, age, contact_info, reason, priority="not emergency"):
        self.name = name
        self.age = age
        self.contact_info = contact_info
        self.reason = reason
        self.priority = priority.lower()


class Appointment:
    def __init__(self, patient, doctor, status="rescheduled"):
        self.patient = patient
        self.doctor = doctor
        self.status = status


class HospitalApp:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []
        self.queues = {}

    def registered_doctor(self, name, department, contact_info):
        new_doctor = Doctor(name, department, contact_info)
        self.doctors.append(new_doctor)
        self.queues[name] = []
        return f"Doctor {name} registered"

    def registered_patient(self, name, age, contact_info, reason, priority="not emergency"):
        new_patient = Patient(name, age, contact_info, reason, priority)
        self.patients.append(new_patient)
        return f"Patient {name} registered"
