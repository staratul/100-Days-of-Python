student_dict = {
    "student": ["Atul", "Aman", "Amit", "Ankit"],
    "score": [54, 53, 65, 76]
}

for (key, value) in student_dict.items():
    print(key, value)

import pandas

student_data_frame = pandas.DataFrame(student_dict)
# print(student_data_frame)

for (index, row) in student_data_frame.iterrows():
    print(row.student)