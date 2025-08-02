from SRMS import Students

import random


class StudentsManagement(Students):
    def Add_New_Student(self):
        self.name = input("Enter Your Full Name: ")
        self.dob = input("Enter Date of Birth (YYYY-MM-DD): ")
        self.gender = input("Enter Gender (Male/Female/Other): ")
        self.grade = input("Enter Class / Grade (e.g., Grade 6): ")
        self.admission_date = input("Enter Admission Date (YYYY-MM-DD): ")
        self.parent_name = input("Enter Parent/Guardian Name: ")
        self.parent_contact = input("Enter Parent Contact Number: ")
        self.email = input("Enter Email (optional): ")
        self.contact = input("Enter Mobile Number: ")
        self.address = input("Enter Address: ")
        self.photo = input("Enter Photo Filename or Path (optional): ")
        self.emergency_contact = input("Enter Emergency Contact Number: ")

        # Initially None; will be assigned automatically
        self.section = None
        self.roll_number = None

        self.new_admission_data = {
            "Name": self.name,
            "Date_of_Birth": self.dob,
            "Gender": self.gender,
            "Class_Grade": self.grade,
            "Section": self.section,
            "Roll_Number": self.roll_number,
            "Admission_Date": self.admission_date,
            "Parent_Name": self.parent_name,
            "Parent_Contact": self.parent_contact,
            "Email": self.email,
            "Mobile_Number": self.contact,
            "Address": self.address,
            "Photo": self.photo,
            "Emergency_Contact": self.emergency_contact
        }

    def generate_section_and_roll(self, filename):
        existing_students = self.read_data(filename)

        # Count how many students in each section
        section_capacity = 30
        section_counts = {}

        for student in existing_students:
            sec = student.get("Section")
            if sec:
                section_counts[sec] = section_counts.get(sec, 0) + 1

        # Assign to first section with available capacity: A1, A2, A3, ...
        section_number = 1
        while True:
            current_section = f"A{section_number}"
            count = section_counts.get(current_section, 0)
            if count < section_capacity:
                self.section = current_section
                break
            section_number += 1

        # Roll number: total students in that section +1
        self.roll_number = section_counts.get(self.section, 0) + 1

        # Update the admission data dictionary
        self.new_admission_data["Section"] = self.section
        self.new_admission_data["Roll_Number"] = self.roll_number

    def save_student(self, filename):
        self.append_data(filename, self.new_admission_data)

# === Usage Example ===
if __name__ == "__main__":
    sm = StudentsManagement()
    sm.Add_New_Student()
    sm.generate_section_and_roll("students.json")
    sm.save_student("students.json")

    print(f"Assigned Section: {sm.section}")
    print(f"Assigned Roll Number: {sm.roll_number}")
