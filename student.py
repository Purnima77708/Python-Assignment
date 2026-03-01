class Student:
    def __init__(self, student_id, student_name):

        self._student_id = student_id
        self._student_name = student_name

    def get_details(self):
        return (self._student_id, self._student_name)


class Marks(Student):
    def __init__(self, student_id, student_name, marks):
        super().__init__(student_id, student_name)
        self._marks = marks

    def get_total(self):
        total = 0
        for subject in self._marks:
            total = total + self._marks[subject]
        return total
