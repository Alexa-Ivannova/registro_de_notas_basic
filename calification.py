from class_app import (
    Student,
    Area
)


def calification():
    quantity_areas = 4
    areas = []

    # CREAR MATERIAS A CALIFICAR
    for i in range(quantity_areas):
        area = input("Ingrese las máterias a calificar: ")
        areas.append(area)

        area_ins = Area(area, 0)

    quantity_students = 2
    students_list = []


    # CREAR ESTUDIANTES 
    for i in range(quantity_students):

        name_student = input("Ingrese el nombre del estudiante: ")
        age_student = int (input("Ingrese la edad del estudiante: "))

        student_inst = Student(name_student,age_student)

        students_list.append(
            {
                "name": student_inst.name,
                "age": student_inst.age,
                "notes": {}
            }
        )

        for area in areas:
            note_student = float(input(f"Ingrese la nota de {area} del estudiante {name_student}: "))

            area_ins = Area(area, note_student)
            students_list[i]["notes"][area_ins.name_area]=area_ins.note_area

    result = []

    for i, student in enumerate(students_list):
        sum_notes = 0   
        average = 0

        for key, value in student.items():
            if key == "notes":
                for materia, note in value.items():
                    sum_notes += note

        students_list[i]["sum_notes"]=sum_notes
        students_list[i]["average"]=average

        aprove_student = student_inst.average(quantity_areas, sum_notes)
        student_inst.aprove(aprove_student)

        result.append((f"El estudiante {student["name"]} {student_inst.aprovate} el año escolar"))
    
    return result