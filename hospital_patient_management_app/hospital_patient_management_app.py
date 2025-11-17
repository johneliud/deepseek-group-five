import abc

class Patient:
    def __init__(self, patient_name, patient_age, patient_gender):
        self._patient_name = patient_name  # Private-like attribute
        self._patient_age = patient_age    # Private-like attribute
        self._patient_gender = patient_gender # Private-like attribute
        self._medical_records = []         # Encapsulated medical records

    def add_medical_record(self, record):
        """Adds a new medical record to the patient's history."""
        self._medical_records.append(record)
        print(f"Medical Record Added for {self._patient_name}: {record}")

    def get_medical_history(self):
        """Displays the patient's medical history."""
        print(f"\nMedical History for {self._patient_name}:")
        print(f"  Name: {self._patient_name}")
        print(f"  Age: {self._patient_age}")
        print(f"  Gender: {self._patient_gender}")
        if self._medical_records:
            print("  Medical Records:")
            for record in self._medical_records:
                print(f"    - {record}")
        else:
            print("  No medical records available.")

    # Getter methods for controlled access to patient data
    def get_patient_name(self):
        return self._patient_name

    def get_patient_age(self):
        return self._patient_age

    def get_patient_gender(self):
        return self._patient_gender

class Doctor:
    def __init__(self, doctor_id, doctor_name, doctor_specialty):
        self._doctor_id = doctor_id
        self._doctor_name = doctor_name
        self._doctor_specialty = doctor_specialty

    def get_doctor_info(self):
        """Displays the doctor's information."""
        print(f"\nDoctor's Information:")
        print(f"  Doctor ID: {self._doctor_id}")
        print(f"  Doctor Name: {self._doctor_name}")
        print(f"  Specialty: {self._doctor_specialty}")

    # Getter methods for controlled access to doctor data
    def get_doctor_id(self):
        return self._doctor_id

    def get_doctor_name(self):
        return self._doctor_name

    def get_doctor_specialty(self):
        return self._doctor_specialty

class BillingStrategy(abc.ABC):
    """Abstract Base Class for billing strategies."""
    @abc.abstractmethod
    def calculate_bill(self, appointment_cost):
        pass

class StandardBilling(BillingStrategy):
    """Concrete billing strategy for standard billing."""
    def calculate_bill(self, appointment_cost):
        return appointment_cost

class InsuranceBilling(BillingStrategy):
    """Concrete billing strategy for insurance-based billing."""
    def __init__(self, insurance_coverage_percentage):
        if not (0 <= insurance_coverage_percentage <= 1):
            raise ValueError("Insurance coverage percentage must be between 0 and 1.")
        self._insurance_coverage_percentage = insurance_coverage_percentage

    def calculate_bill(self, appointment_cost):
        return appointment_cost * (1 - self._insurance_coverage_percentage)

class DiscountBilling(BillingStrategy):
    """Concrete billing strategy for discounted billing."""
    def __init__(self, discount_percentage):
        if not (0 <= discount_percentage <= 1):
            raise ValueError("Discount percentage must be between 0 and 1.")
        self._discount_percentage = discount_percentage

    def calculate_bill(self, appointment_cost):
        return appointment_cost * (1 - self._discount_percentage)

class Appointment:
    def __init__(self, appointment_id, patient: Patient, doctor: Doctor, appointment_date, appointment_time, cost, billing_strategy: BillingStrategy):
        self._appointment_id = appointment_id
        self._patient = patient  # Composition: Appointment has a Patient
        self._doctor = doctor    # Composition: Appointment has a Doctor
        self._appointment_date = appointment_date
        self._appointment_time = appointment_time
        self._cost = cost
        self._billing_strategy = billing_strategy # Composition: Appointment has a BillingStrategy

    def get_appointment_info(self):
        """Displays appointment information and calculated bill."""
        print(f"\nAppointment Information (ID: {self._appointment_id}):")
        print(f"  Date: {self._appointment_date}")
        print(f"  Time: {self._appointment_time}")
        print(f"  Patient: {self._patient.get_patient_name()} (Age: {self._patient.get_patient_age()}, Gender: {self._patient.get_patient_gender()})")
        print(f"  Doctor: {self._doctor.get_doctor_name()} (Specialty: {self._doctor.get_doctor_specialty()})")

        calculated_bill = self._billing_strategy.calculate_bill(self._cost)
        print(f"  Original Cost: ${self._cost:.2f}")
        print(f"  Calculated Bill (after {type(self._billing_strategy).__name__}): ${calculated_bill:.2f}")

class TreatmentPlan:
    def __init__(self, treatment_id, patient: Patient, doctor: Doctor, treatment_date, treatment_time, description):
        self._treatment_id = treatment_id
        self._patient = patient  # Composition: TreatmentPlan has a Patient
        self._doctor = doctor    # Composition: TreatmentPlan has a Doctor
        self._treatment_date = treatment_date
        self._treatment_time = treatment_time
        self._description = description

    def get_treatment_info(self):
        """Displays treatment plan information."""
        print(f"\nTreatment Plan Information (ID: {self._treatment_id}):")
        print(f"  Date: {self._treatment_date}")
        print(f"  Time: {self._treatment_time}")
        print(f"  Patient: {self._patient.get_patient_name()}")
        print(f"  Doctor: {self._doctor.get_doctor_name()}")
        print(f"  Description: {self._description}")


# --- Demonstration of Encapsulation, Polymorphism, and Composition ---

# Encapsulation for Patient medical data
patient1 = Patient("Alice Smith", 25, "Female")
patient1.add_medical_record("Diagnosis: Common Cold")
patient1.add_medical_record("Medication: Ibuprofen")
patient1.get_medical_history()

patient2 = Patient("Bob Johnson", 45, "Male")
patient2.get_medical_history() # No medical records yet

# Doctor information
# doctor1 = Doctor("D001", "Dr. Emily White", "Pediatrics")
# doctor1.get_doctor_info()

# # Polymorphism for Appointment Billing and Composition
# # Create billing strategies
# standard_billing = StandardBilling()
# insurance_billing = InsuranceBilling(0.8) # 80% insurance coverage
# discount_billing = DiscountBilling(0.15) # 15% discount

# # Create appointments with different billing strategies and composed objects
# appointment1 = Appointment("A001", patient1, doctor1, "2023-11-15", "10:00 AM", 100.00, standard_billing)
# appointment1.get_appointment_info()

# appointment2 = Appointment("A002", patient2, doctor1, "2023-11-15", "11:00 AM", 150.00, insurance_billing)
# appointment2.get_appointment_info()

# appointment3 = Appointment("A003", patient1, doctor1, "2023-11-16", "02:00 PM", 80.00, discount_billing)
# appointment3.get_appointment_info()

# # Treatment Plan with Composition
# treatment_plan1 = TreatmentPlan("T001", patient1, doctor1, "2023-11-17", "09:00 AM", "Rest and plenty of fluids.")
# treatment_plan1.get_treatment_info()

# treatment_plan2 = TreatmentPlan("T002", patient2, doctor1, "2023-11-17", "10:30 AM", "Follow-up in 2 weeks.")
# treatment_plan2.get_treatment_info()
