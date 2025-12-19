from pydantic import BaseModel, EmailStr , Field , AnyUrl
from typing import List , Annotated , Optional

#By default base model mein sabhi fields required hoti hai means agar koi optional field hai to usko alag se handle karna pdta hai
class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50,title="Patient Name", description="Name of the patient")]
    email :EmailStr 
    linkedin_profile: AnyUrl
    age: int = Field(gt=0,lt=120,description="Age must be between 0 and 120",strict=True)
    weight:float
    married:bool
    Allergies:Annotated[List[str], Field(description="List of allergies",max_items=5, default=None)] # Two level validation First Check List Second Check str 



patient_data = {"name":"Ratan","email":"abc@gmail.com", "age":45, "weight":75.5, "linkedin_profile":"https://www.linkedin.com/in/ratan", "married":True,"Allergies":["Pollen","Dust"]} 
patient = Patient(**patient_data)


def insert_patient_data(patient: Patient):
    # Simulate inserting patient data into a database
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.Allergies)


insert_patient_data(patient)    