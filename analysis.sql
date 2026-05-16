SELECT 
    s.student_id,
    s.first_name,
    s.last_name,
    ROUND(AVG(e.marks), 2) AS avg_marks
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id
ORDER BY avg_marks DESC
LIMIT 10;

SELECT 
    c.course_name,
    ROUND(AVG(e.marks), 2) AS avg_marks
FROM courses c
JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id
ORDER BY avg_marks DESC;

SELECT 
    grade,
    COUNT(*) AS total_students,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM enrollments), 2) AS percentage
FROM enrollments
GROUP BY grade
ORDER BY grade;

SELECT 
    d.department_name,
    ROUND(AVG(e.marks), 2) AS avg_department_marks
FROM departments d
JOIN students s ON d.department_id = s.department_id
JOIN enrollments e ON s.student_id = e.student_id
GROUP BY d.department_id
ORDER BY avg_department_marks DESC;

SELECT 
    s.gender,
    ROUND(AVG(e.marks), 2) AS avg_marks
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.gender;

SELECT 
    c.course_name,
    ROUND(AVG(e.marks), 2) AS avg_marks
FROM courses c
JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id
ORDER BY avg_marks ASC
LIMIT 1;









