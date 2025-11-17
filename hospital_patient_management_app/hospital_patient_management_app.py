class Patient:
	def __init__(self, patient_name, patient_age, patient_gender):
		self.patient_name = patient_name
		self.patient_age = patient_age
		self.patient_gender = patient_gender
		self.medical_records = []
		
	def get_medical_history(self, patient_name, patient_age, patient_gender):
		print(f" Medical History\n\n Patient Name: {patient_name}\n Age: {self.patient_age}\n Gender: {self.patient_gender}")
		
	def add_medical_record(self, record):
		self.medical_records.append(record)
		print(f"Medical Record Added: {record}")
		
patient = Patient("John Doe", 30, "Male")
patient.get_medical_history(patient.patient_name, patient.patient_age, patient.patient_gender)

patient.add_medical_record("Blood Pressure: 120/80")
patient.add_medical_record("Temperature: 98.6°F")
patient.add_medical_record("Heart Rate: 72 bpm")

class Doctor:
	def __init__(self, doctor_id, doctor_name, doctor_specialty):
		self.doctor_id = doctor_id
		self.doctor_name = doctor_name
		self.doctor_specialty = doctor_specialty
		self.medical_records = []
		
	def get_doctor_info(self):
		print(f"\n\nDoctor's Information:\nDoctor ID: {self.doctor_id}\nDoctor Name: {self.doctor_name}\nDoctor Specialty: {self.doctor_specialty}")
		
	def add_medical_record(self, record):
		self.medical_records.append(record)
		print(f"Medical Record Added: {record}")
		
doctor = Doctor("1", "Dr. Smith", "Cardiology")
doctor.get_doctor_info()

doctor.add_medical_record("Blood Pressure: 120/80")
doctor.add_medical_record("Temperature: 98.6°F")
doctor.add_medical_record("Heart Rate: 72 bpm")


class Appointment:
	def __init__(self, appointment_id, patient_id, doctor_id, appointment_date, appointment_time):
		self.appointment_id = appointment_id
		self.patient_id = patient_id
		self.doctor_id = doctor_id
		self.appointment_date = appointment_date
		self.appointment_time = appointment_time
		
	def get_appointment_info(self):
		print(f"\n\n\n\n\n\n\n\nAppointment Information:\nAppointment ID: {self.appointment_id}\nPatient ID: {self.patient_id}\nDoctor ID: {self.doctor_id}\nAppointment Date: {self.appointment_date}\nAppointment Time: {self.appointment_time}")
		
appointment = Appointment("A1", "P1", "D1", "2023-01-01", "10:00 AM")
appointment.get_appointment_info()

class TreatmentPlan:
	def __init__(self, treatment_id, patient_id, doctor_id, treatment_date, treatment_time):
		self.treatment_id = treatment_id
		self.patient_id = patient_id
		self.doctor_id = doctor_id
		self.treatment_date = treatment_date
		self.treatment_time = treatment_time
		
	def get_treatment_info(self):
		print(f"\n\n\n\n\n\n\n\nTreatment Information:\nTreatment ID: {self.treatment_id}\nPatient ID: {self.patient_id}\nDoctor ID: {self.doctor_id}\nTreatment Date: {self.treatment_date}\nTreatment Time: {self.treatment_time}")
		
treatment = TreatmentPlan("T1", "P1", "D1", "2023-01-01", "10:00 AM")
treatment.get_treatment_info()
