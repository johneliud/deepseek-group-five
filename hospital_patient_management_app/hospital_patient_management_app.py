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