# 🎓 Student Performance Analytics System

A SQL + Python integrated data analytics project focused on analyzing academic performance using relational database design, statistical evaluation, and data visualization.

This project demonstrates end-to-end analytical workflow including:
- Database schema design
- Synthetic data generation
- SQL-based analytical querying
- Python data analysis with Pandas
- Data visualization using Seaborn & Matplotlib
- Statistical interpretation and insight generation

---

# 📌 Project Objectives

The main objective of this project is to analyze student academic performance and extract meaningful insights related to:

- Department-level performance
- Course difficulty evaluation
- Gender-based academic comparison
- Grade distribution analysis
- Performance variability using standard deviation

---

# 🛠 Technologies Used

## Database
- MySQL

## Programming & Analysis
- Python
- Pandas
- NumPy

## Visualization
- Matplotlib
- Seaborn

## Environment
- Jupyter Notebook (Anaconda)

---

# 🗂 Project Structure

```bash
students_performance_analytics/
│
├── screenshots/
├── analysis.sql
├── generate_data.py
├── schema.sql
├── students_analytics.ipynb
└── README.md
```

---

# 🧩 Database Design

The relational database consists of the following tables:

- Departments
- Students
- Teachers
- Courses
- Semesters
- Enrollments

The database was normalized and designed using primary and foreign key relationships to ensure data integrity and scalability.

---

# 📊 Key Analyses Performed

## 1. Department-Level Performance Analysis
- Compared average marks across departments
- Identified highest-performing department

### Key Insight
Software Engineering demonstrated the highest average academic performance among all departments.

![Department Analysis](screenshots/department_analysis.png)

---

## 2. Course Difficulty Analysis
- Evaluated average performance across courses
- Identified academically challenging subjects

### Key Insight
Data Structures recorded the lowest average marks, indicating comparatively higher course difficulty.

![Course Difficulty](screenshots/course_difficulty.png)

---

## 3. Gender-Based Performance Comparison
- Compared average marks between male and female students

### Key Insight
Performance differences between genders were statistically minimal, indicating balanced academic outcomes.

![Gender Analysis](screenshots/gender_analysis.png)

---

## 4. Grade Distribution Analysis
- Analyzed grade frequency distribution
- Evaluated overall pass/fail trends

### Key Insight
The majority of students fall within A and B grade categories, while the overall pass rate remained approximately 84%.

![Grade Distribution](screenshots/grade_distribution.png)

---

## 5. Performance Variability Analysis
- Calculated standard deviation of marks
- Compared variability across departments

### Key Insight
Academic variability remained consistent across departments, with standard deviation values averaging around 17 marks.

![Standard Deviation Analysis](screenshots/std_variability.png)

---

# 📈 Statistical Metrics Used

- Mean
- Average Marks
- Pass Rate
- Grade Distribution
- Standard Deviation

---

# 🚀 Future Improvements

Potential future enhancements include:

- Interactive Power BI dashboard integration
- Student performance prediction using Machine Learning
- Automated reporting system
- Advanced statistical testing
- Real-world dataset integration

---

# ✅ Conclusion

This project demonstrates practical application of SQL, Python, statistical analysis, and data visualization techniques in an academic analytics environment.

It highlights the ability to:
- Design relational databases
- Perform analytical SQL querying
- Extract actionable insights
- Build professional visual reports
- Communicate findings effectively

---

# 👨‍💻 Author

Fayaz Khan

LinkedIn:
https://www.linkedin.com/in/fayaz-khan-87299324a