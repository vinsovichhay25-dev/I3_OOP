class Patient:
    def __init__(self, patient_name, patient_id):
        self.patient_name = patient_name
        self.patient_id = patient_id

    def __str__(self):
        return f"{self.patient_name} - ID({self.patient_id})"


class Doctor:
    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization
        self.is_available = True

    def __str__(self):
        return f"{self.doctor_id} - {self.specialization}"


class Appointment:
    def __init__(self, patient, doctor, date=None, time=None):
        # Object Interaction: connects Patient and Doctor
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
        self.status = "Pending"

    def book_appointment(self, date, time):
        # Object Interaction: checks and updates Doctor availability
        if not self.doctor.is_available:
            print(f"Doctor {self.doctor.doctor_id} is busy right now.")
            return False

        self.doctor.is_available = False
        self.date = date
        self.time = time
        self.status = "Booked"
        return True

    def cancel_appointment(self):
        if self.status != "Booked":
            print("Appointment is not booked.")
            return

        # Object Interaction: frees Doctor for other patients
        self.doctor.is_available = True
        self.status = "Cancelled"
        print(f"Cancelled appointment for {self.patient.patient_name}.")

    def show_info(self):
        print(f"Patient : {self.patient}")
        print(f"Doctor  : {self.doctor}")
        print(f"Schedule: {self.date} at {self.time} [{self.status}]")


class Hospital:
    def __init__(self, name):
        self.name = name
        # Composition: Hospital owns its Appointments
        self.appointments = []

    def schedule_appointment(self, patient, doctor, date, time):
        # Composition: Hospital creates the Appointment inside itself
        appointment = Appointment(patient, doctor)
        if appointment.book_appointment(date, time):
            self.appointments.append(appointment)
            return appointment
        return None

    def cancel_appointment(self, appointment):
        if appointment in self.appointments:
            appointment.cancel_appointment()
            # Composition: removes owned Appointment from Hospital
            self.appointments.remove(appointment)

    def show_all_appointments(self):
        print(f"\n===== {self.name} - Appointments =====")
        if not self.appointments:
            print("No appointments scheduled.")
        else:
            for appt in self.appointments:
                print("-----------------------------")
                appt.show_info()


# Test data
p1 = Patient("Bopha Lim", "P01")
p2 = Patient("Vichea Keo", "P02")
d1 = Doctor("D01", "Cardiology")

hospital = Hospital("Calmette Hospital")

# Composition & Object Interaction: Hospital creates and books Appointment
a1 = hospital.schedule_appointment(p1, d1, "2026-12-20", "09:00 AM")

# Object Interaction: fails because d1 is busy
a2 = hospital.schedule_appointment(p2, d1, "2026-12-20", "10:00 AM")

hospital.show_all_appointments()

# Object Interaction: cancelling frees d1 so p2 can book
hospital.cancel_appointment(a1)
a2 = hospital.schedule_appointment(p2, d1, "2026-12-20", "10:00 AM")

hospital.show_all_appointments()
