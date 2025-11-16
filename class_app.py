class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.aver = 0
        self.aprovate = ""

    def average(self, quant_area, note_sum):
        aver = note_sum / quant_area
        return aver

    def aprove(self, average):
        APROVE = 3
        if average >= APROVE:
            self.aprovate = "Aprobo"
        else:
            self.aprovate = "NO aprobo"


class Area:
    def __init__(self, name_area, note_area):
        self.name_area = name_area
        self.note_area = note_area
