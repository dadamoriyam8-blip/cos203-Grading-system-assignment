import input_module 
import logic_module
import output_module
name,score=input_module.get_student_data()
result=logic_module.calculate_grade(score)
output_module.display_result(name,score,grade)
