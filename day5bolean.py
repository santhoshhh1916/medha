# Average and percentage
# total_distance_covered
racer1 = 457
racer2 = 577
racer3 = 676

avg_dis_coverd = (racer1+racer2+racer3)/3
print(avg_dis_coverd)


total_students = 120
passed_students = 82
failed_students = (total_students-passed_students)
print(failed_students)
p_percentage = (passed_students/total_students) * 100
f_percentage = (failed_students/total_students) * 100
print(p_percentage)
print(f_percentage)


#Example 2
total_movies_realeased_in_a_year = 347
hit_movies = 288
flop_movies = (total_movies_realeased_in_a_year-hit_movies)

hit_percentage = (hit_movies/total_movies_realeased_in_a_year) * 100
flop_percentage = (flop_movies/total_movies_realeased_in_a_year) * 100
print(hit_percentage)
print(flop_percentage)


#Example of average
english_m = 88
telugu_m  = 74
maths_m   = 67
science_m = 94
sankrit_m = 91
social_m  = 86
total_m = 600
pass_marks = 250
total_marks_scored = (english_m+telugu_m+maths_m+science_m+social_m+sankrit_m)
total_subjects = 6
avg_marks = (total_marks_scored/total_subjects)
is_student_selected = (pass_marks < total_marks_scored)

print(avg_marks)
print(is_student_selected)



