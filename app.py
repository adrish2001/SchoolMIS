from flask import Flask, render_template, request, redirect
import csv
from datetime import date, datetime, timedelta

app = Flask(__name__)

# =====================================================
# STUDENTS
# =====================================================

def load_students():
    students = []
    try:
        with open("data/students.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append(row)
    except FileNotFoundError:
        pass
    return students

def save_students(students):
    with open("data/students.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["student_id", "first_name", "last_name", "email", "class_id"]
        )
        writer.writeheader()
        writer.writerows(students)

# =====================================================
# CLASSES
# =====================================================

def load_classes():
    classes = []
    try:
        with open("data/classes.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                classes.append(row)
    except FileNotFoundError:
        pass
    return classes

def save_classes(classes):

    with open(
        "data/classes.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "class_id",
                "name",
                "subject",
                "grade",
                "class_type",
                "teacher_id",
                "room",
                "period",
                "semester",
                "school_year"
            ]
        )

        writer.writeheader()

        writer.writerows(classes)

# =====================================================
# TEACHERS
# =====================================================

def load_teachers():

    teachers = []

    try:

        with open(
            "data/teachers.csv",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                teachers.append(row)

    except FileNotFoundError:

        pass

    return teachers


def save_teachers(teachers):

    with open(
        "data/teachers.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "teacher_id",
                "first_name",
                "last_name",
                "email",
                "department",
                "role"
            ]
        )

        writer.writeheader()

        writer.writerows(teachers)



# =====================================================
# PASTORAL CARE
# =====================================================

def load_pastoral():

    records = []

    try:

        with open(
            "data/pastoral.csv",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                records.append(row)

    except FileNotFoundError:

        pass

    return records


def save_pastoral(records):

    with open(
        "data/pastoral.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "record_id",
                "student_id",
                "date",
                "teacher",
                "category",
                "priority",
                "status",
                "notes"
            ]
        )

        writer.writeheader()

        writer.writerows(records)


# =====================================================
# BEHAVIOR MANAGEMENT
# =====================================================

def load_behavior():

    records = []

    try:

        with open(
            "data/behavior.csv",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                records.append(row)

    except FileNotFoundError:

        pass

    return records


def save_behavior(records):

    with open(
        "data/behavior.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "record_id",
                "student_id",
                "date",
                "teacher",
                "incident_type",
                "severity",
                "action_taken",
                "status",
                "notes"
            ]
        )

        writer.writeheader()

        writer.writerows(records)


# =====================================================
# ENROLLMENT
# =====================================================

def load_enrollments():

    enrollments = []

    try:

        with open(
            "data/enrollments.csv",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                enrollments.append(row)

    except FileNotFoundError:
        pass

    return enrollments

def save_enrollments(enrollments):

    with open(
        "data/enrollments.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "enrollment_id",
                "student_id",
                "class_id"
            ]
        )

        writer.writeheader()

        writer.writerows(enrollments)

# =====================================================
# ATTENDANCE
# =====================================================

def load_attendance():
    records = []
    try:
        with open("data/attendance.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        pass
    return records

def save_attendance(records):
    with open("data/attendance.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "record_id",
                "student_id",
                "class_id",
                "date",
                "period",
                "status",
                "teacher",
                "notes"
            ]
        )
        writer.writeheader()
        writer.writerows(records)

# =====================================================
# GRADEBOOK
# =====================================================

def load_grades():
    grades = []
    try:
        with open("data/grades.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                grades.append(row)
    except FileNotFoundError:
        pass
    return grades

def save_grades(grades):

    with open(
        "data/grades.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "grade_id",
                "student_id",
                "class_id",
                "assignment",
                "category",
                "max_points",
                "score",
                "date",
                "teacher",
                "comments"
            ]
        )

        writer.writeheader()

        writer.writerows(grades)




def filter_by_period(records, date_field, period):

    today = date.today()

    filtered = []

    for record in records:

        try:

            record_date = datetime.strptime(
                record[date_field],
                "%Y-%m-%d"
            ).date()

        except:

            continue

        if period == "daily":

            if record_date == today:
                filtered.append(record)

        elif period == "weekly":

            start_week = today - timedelta(
                days=today.weekday()
            )

            if record_date >= start_week:
                filtered.append(record)

        elif period == "monthly":

            if (
                record_date.month == today.month
                and
                record_date.year == today.year
            ):
                filtered.append(record)

        elif period == "quarter1":

            if record_date.month in [1,2,3]:
                filtered.append(record)

        elif period == "quarter2":

            if record_date.month in [4,5,6]:
                filtered.append(record)

        elif period == "quarter3":

            if record_date.month in [7,8,9]:
                filtered.append(record)

        elif period == "quarter4":

            if record_date.month in [10,11,12]:
                filtered.append(record)

        elif period == "semester1":

            if record_date.month <= 6:
                filtered.append(record)

        elif period == "semester2":

            if record_date.month >= 7:
                filtered.append(record)

        elif period == "annual":

            filtered.append(record)

        else:

            filtered.append(record)

    return filtered

# =====================================================
# ASSIGNMENTS
# =====================================================

def load_assignments():

    assignments = []

    try:

        with open(
            "data/assignments.csv",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                assignments.append(row)

    except FileNotFoundError:

        pass

    return assignments


def save_assignments(assignments):

    with open(
        "data/assignments.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
        fieldnames=[
            "assignment_id",
            "class_id",
            "title",
            "category",
            "max_points",
            "due_date",
            "status",
            "description"
        ]
        )

        writer.writeheader()

        writer.writerows(assignments)

# =====================================================
# DASHBOARD
# =====================================================

@app.route("/")
def dashboard():
    students = load_students()
    classes = load_classes()
    attendance = load_attendance()
    grades = load_grades()
    assignments = load_assignments()
    assignment_count = len(assignments)

    attendance_percent = 0
    if len(attendance) > 0:
        present = len([a for a in attendance if a["status"] == "Present"])
        attendance_percent = round((present / len(attendance)) * 100, 2)

    average_grade = 0
    if len(grades) > 0:
        total = sum(float(g["score"]) for g in grades)
        average_grade = round(total / len(grades), 2)

    return render_template(
        "dashboard.html",
        student_count=len(students),
        class_count=len(classes),
        attendance_percent=attendance_percent,
        average_grade=average_grade,
        assignment_count=assignment_count
    )

# =====================================================
# STUDENTS ROUTES
# =====================================================

@app.route("/students")
def students():
    students = load_students()
    return render_template("students.html", students=students)

@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    classes = load_classes()

    if request.method == "POST":

        students = load_students()

        students.append({

            "student_id":
            request.form["student_id"],

            "first_name":
            request.form["first_name"],

            "last_name":
            request.form["last_name"],

            "email":
            request.form["email"],

            "class_id":
            request.form["class_id"]

        })

        save_students(students)

        return redirect("/students")

    return render_template(
        "add_student.html",
        classes=classes
    )

@app.route("/delete-student/<id>")
def delete_student(id):
    students = load_students()
    students = [s for s in students if s["student_id"] != id]
    save_students(students)
    return redirect("/students")

@app.route(
    "/edit-student/<id>",
    methods=["GET", "POST"]
)
def edit_student(id):

    students = load_students()
    classes = load_classes()

    student = next(
        (
            s for s in students
            if s["student_id"] == id
        ),
        None
    )

    if not student:
        return "Student not found"

    if request.method == "POST":

        student["first_name"] = request.form["first_name"]
        student["last_name"] = request.form["last_name"]
        student["email"] = request.form["email"]
        student["class_id"] = request.form["class_id"]

        save_students(students)

        return redirect("/students")

    return render_template(
        "edit_student.html",
        student=student,
        classes=classes
    )
# =====================================================
# STUDENT PROFILE ROUTES
# =====================================================

@app.route("/student-profile/<student_id>")
def student_profile(student_id):

    students = load_students()

    student = next(

        (
            s for s in students

            if s["student_id"]
            ==
            student_id
        ),

        None

    )

    attendance = [

        a for a in load_attendance()

        if a["student_id"]
        ==
        student_id

    ]

    grades = [

        g for g in load_grades()

        if g["student_id"]
        ==
        student_id

    ]

    pastoral = [

        p for p in load_pastoral()

        if p["student_id"]
        ==
        student_id

    ]

    behavior = [

        b for b in load_behavior()

        if b["student_id"]
        ==
        student_id

    ]

    return render_template(

        "student_profile.html",

        student=student,

        attendance=attendance,

        grades=grades,

        pastoral=pastoral,

        behavior=behavior

    )

# =====================================================
# TEACHERS ROUTES
# =====================================================


@app.route("/teachers")
def teachers():

    teachers = load_teachers()

    classes = load_classes()

    for teacher in teachers:

        teacher["class_count"] = len(

            [

                c for c in classes

                if c.get("teacher_id")
                ==
                teacher["teacher_id"]

            ]

        )

    return render_template(

        "teachers.html",

        teachers=teachers

    )


@app.route(
    "/add-teacher",
    methods=["GET","POST"]
)
def add_teacher():

    if request.method == "POST":

        teachers = load_teachers()

        teachers.append({

            "teacher_id":
            request.form["teacher_id"],

            "first_name":
            request.form["first_name"],

            "last_name":
            request.form["last_name"],

            "email":
            request.form["email"],

            "department":
            request.form["department"],

            "role":
            request.form["role"]

        })

        save_teachers(teachers)

        return redirect("/teachers")

    return render_template(
        "add_teacher.html"
    )

@app.route(
    "/edit-teacher/<id>",
    methods=["GET","POST"]
)
def edit_teacher(id):

    teachers = load_teachers()

    current_teacher = next(

        (
            t for t in teachers
            if t["teacher_id"] == id
        ),

        None

    )

    if not current_teacher:

        return "Teacher not found"

    if request.method == "POST":

        current_teacher["first_name"] = request.form["first_name"]

        current_teacher["last_name"] = request.form["last_name"]

        current_teacher["email"] = request.form["email"]

        current_teacher["department"] = request.form["department"]

        current_teacher["role"] = request.form["role"]

        save_teachers(teachers)

        return redirect("/teachers")

    return render_template(
        "edit_teacher.html",
        current_teacher=current_teacher
    )

# =====================================================
# PASTROL ROUTES
# =====================================================

@app.route("/delete-teacher/<id>")
def delete_teacher(id):

    teachers = load_teachers()

    teachers = [

        t for t in teachers

        if t["teacher_id"] != id

    ]

    save_teachers(teachers)

    return redirect("/teachers")

@app.route("/pastoral")
def pastoral():

    records = load_pastoral()

    return render_template(
        "pastoral.html",
        records=records
    )


@app.route(
    "/add-pastoral",
    methods=["GET","POST"]
)
def add_pastoral():

    if request.method == "POST":

        records = load_pastoral()

        records.append({

            "record_id":
            str(len(records)+1),

            "student_id":
            request.form["student_id"],

            "date":
            request.form["date"],

            "teacher":
            request.form["teacher"],

            "category":
            request.form["category"],

            "priority":
            request.form["priority"],

            "status":
            request.form["status"],

            "notes":
            request.form["notes"]

        })

        save_pastoral(records)

        return redirect("/pastoral")

    return render_template(
        "add_pastoral.html",
        students=load_students()
    )


@app.route("/delete-pastoral/<id>")
def delete_pastoral(id):

    records = load_pastoral()

    records = [

        r for r in records

        if r["record_id"] != id

    ]

    save_pastoral(records)

    return redirect("/pastoral")

# =====================================================
# BEHAVIOUR ROUTES
# =====================================================

@app.route("/behavior")
def behavior():

    records = load_behavior()

    return render_template(
        "behavior.html",
        records=records
    )


@app.route(
    "/add-behavior",
    methods=["GET","POST"]
)
def add_behavior():

    if request.method == "POST":

        records = load_behavior()

        records.append({

            "record_id":
            str(len(records)+1),

            "student_id":
            request.form["student_id"],

            "date":
            request.form["date"],

            "teacher":
            request.form["teacher"],

            "incident_type":
            request.form["incident_type"],

            "severity":
            request.form["severity"],

            "action_taken":
            request.form["action_taken"],

            "status":
            request.form["status"],

            "notes":
            request.form["notes"]

        })

        save_behavior(records)

        return redirect("/behavior")

    return render_template(
        "add_behavior.html",
        students=load_students()
    )


@app.route("/delete-behavior/<id>")
def delete_behavior(id):

    records = load_behavior()

    records = [

        r for r in records

        if r["record_id"] != id

    ]

    save_behavior(records)

    return redirect("/behavior")


# =====================================================
# CLASSES ROUTES
# =====================================================


@app.route("/classes")
def classes():

    classes = load_classes()

    students = load_students()

    teachers = load_teachers()

    teacher_lookup = {

        t["teacher_id"]:
        f'{t["first_name"]} {t["last_name"]}'

        for t in teachers

    }

    for c in classes:

        c["student_count"] = len(

            [

                s for s in students

                if s["class_id"]
                ==
                c["class_id"]

            ]

        )

        c["teacher_name"] = teacher_lookup.get(

            c.get("teacher_id",""),

            "Unassigned"

        )

    return render_template(

        "classes.html",

        classes=classes

    )

@app.route(
    "/add-class",
    methods=["GET","POST"]
)
def add_class():

    if request.method == "POST":

        classes = load_classes()

        classes.append({

            "class_id":
            str(len(classes)+1),

            "name":
            request.form["name"],

            "subject":
            request.form["subject"],

            "grade":
            request.form["grade"],

            "class_type":
            request.form["class_type"],

            "teacher_id":
            request.form["teacher_id"],

            "room":
            request.form["room"],

            "period":
            request.form["period"],

            "semester":
            request.form["semester"],

            "school_year":
            request.form["school_year"]

        })

        save_classes(classes)

        return redirect("/classes")

    return render_template(

        "add_class.html",

        teachers=load_teachers()

    )

@app.route(
    "/edit-class/<id>",
    methods=["GET","POST"]
)
def edit_class(id):

    classes = load_classes()

    current_class = next(

        (
            c for c in classes
            if c["class_id"] == id
        ),

        None

    )

    if not current_class:

        return "Class not found"

    if request.method == "POST":

        current_class["name"] = request.form["name"]

        current_class["subject"] = request.form["subject"]

        current_class["grade"] = request.form["grade"]

        current_class["class_type"] = request.form["class_type"]

        current_class["teacher_id"] = request.form["teacher_id"]

        current_class["room"] = request.form["room"]

        current_class["period"] = request.form["period"]

        current_class["semester"] = request.form["semester"]

        current_class["school_year"] = request.form["school_year"]

        save_classes(classes)

        return redirect("/classes")

    return render_template(

        "edit_class.html",

        current_class=current_class,

        teachers=load_teachers()

    )

@app.route("/delete-class/<id>")
def delete_class(id):

    classes = load_classes()

    classes = [

        c for c in classes

        if c["class_id"] != id

    ]

    save_classes(classes)

    return redirect("/classes")

# =====================================================
# Enrollment ROUTES
# =====================================================

@app.route("/enrollments")
def enrollments():

    enrollments = load_enrollments()
    students = load_students()
    classes = load_classes()

    return render_template(
        "enrollments.html",
        enrollments=enrollments,
        students=students,
        classes=classes
    )



# =====================================================
# ATTENDANCE ROUTES
# =====================================================

@app.route("/attendance")
def attendance():

    classes = load_classes()

    selected_class = request.args.get(
        "class_id"
    )

    students = []

    if selected_class:

        enrollments = load_enrollments()

        enrolled_ids = [

            e["student_id"]

            for e in enrollments

            if e["class_id"] == selected_class

        ]

        students = [

            s for s in load_students()

            if s["student_id"]
            in enrolled_ids

        ]

    return render_template(

        "attendance.html",

        classes=classes,

        students=students,

        selected_class=
        selected_class,

        today=date.today()

    )

@app.route(
    "/mark-attendance",
    methods=["POST"]
)
def mark_attendance():

    records = load_attendance()

    attendance_date = request.form[
        "attendance_date"
    ]

    class_id = request.form[
        "class_id"
    ]

    period = request.form[
        "period"
    ]

    teacher = "Abbas"

    enrollments = load_enrollments()

    enrolled_ids = [

        e["student_id"]

        for e in enrollments

        if e["class_id"] == class_id

    ]

    students = [

        s for s in load_students()

        if s["student_id"] in enrolled_ids

    ]

    for student in students:

        status = request.form.get(
            student["student_id"]
        )

        if status:

            records.append({

                "record_id":
                str(len(records)+1),

                "student_id":
                student["student_id"],

                "class_id":
                class_id,

                "date":
                attendance_date,

                "period":
                period,

                "status":
                status,

                "teacher":
                teacher,

                "notes":
                ""

            })

    save_attendance(records)

    return redirect(
        "/attendance-report"
    )


@app.route("/attendance-report")
def attendance_report():

    period = request.args.get(
        "period",
        "annual"
    )

    records = load_attendance()

    records = filter_by_period(
        records,
        "date",
        period
    )

    totals = {

        "Present":0,
        "Absent":0,
        "Late":0,
        "Excused":0,
        "Medical":0

    }

    for record in records:

        status = record["status"]

        if status in totals:

            totals[status] += 1

    return render_template(

        "attendance_report.html",

        totals=totals,

        selected_period=period,

        records=records

    )



# =====================================================
# GRADEBOOK ROUTES
# =====================================================

@app.route("/gradebook")
def gradebook():
    grades = load_grades()
    return render_template("gradebook.html", grades=grades)

@app.route(
    "/add-grade",
    methods=["GET", "POST"]
)
def add_grade():

    students = load_students()

    if request.method == "POST":

        assignments = load_assignments()

        assignment_name = request.form["assignment"]

        exists = any(

            a["title"] == assignment_name

            for a in assignments

        )

        if not exists:

            return "Assignment does not exist."

        grades = load_grades()

        grades.append({

            "grade_id":
            str(len(grades)+1),

            "student_id":
            request.form["student_id"],

            "class_id":
            request.form["class_id"],

            "assignment":
            assignment_name,

            "category":
            request.form["category"],

            "max_points":
            request.form["max_points"],

            "score":
            request.form["score"],

            "date":
            request.form["date"],

            "teacher":
            request.form["teacher"],

            "comments":
            request.form["comments"]

        })

        save_grades(grades)

        return redirect("/gradebook")

    return render_template(
        "add_grade.html",
        students=students
    )

@app.route(
    "/edit-grade/<id>",
    methods=["GET","POST"]
)
def edit_grade(id):

    grades = load_grades()

    grade = next(

        (
            g for g in grades
            if g["grade_id"] == id
        ),

        None

    )

    if not grade:
        return "Grade not found"

    if request.method == "POST":

        grade["score"] = request.form["score"]

        grade["comments"] = request.form["comments"]

        save_grades(grades)

        return redirect("/gradebook")

    return render_template(
        "edit_grade.html",
        grade=grade
    )

@app.route("/delete-grade/<id>")
def delete_grade(id):

    grades = load_grades()

    grades = [

        g for g in grades

        if g["grade_id"] != id

    ]

    save_grades(grades)

    return redirect("/gradebook")


# =====================================================
# ASSIGNMENTS ROUTE
# =====================================================

@app.route("/assignments")
def assignments():

    assignments = load_assignments()

    return render_template(
        "assignments.html",
        assignments=assignments
    )


@app.route(
    "/add-assignment",
    methods=["GET", "POST"]
)
def add_assignment():

    classes = load_classes()

    if request.method == "POST":

        assignments = load_assignments()

        assignments.append({

            "assignment_id":
            str(len(assignments)+1),

            "class_id":
            request.form["class_id"],

            "title":
            request.form["title"],

            "category":
            request.form["category"],

            "max_points":
            request.form["max_points"],

            "due_date":
            request.form["due_date"],

            "status":
            "Open",

            "description":
            request.form["description"]

        })
        save_assignments(assignments)

        return redirect("/assignments")

    return render_template(
    "add_assignment.html",
    classes=load_classes()
)

@app.route(
    "/edit-assignment/<id>",
    methods=["GET","POST"]
)
def edit_assignment(id):

    assignments = load_assignments()

    assignment = next(

        (
            a for a in assignments
            if a["assignment_id"] == id
        ),

        None

    )

    if not assignment:
        return "Assignment not found"

    if request.method == "POST":

        assignment["title"] = request.form["title"]

        assignment["category"] = request.form["category"]

        assignment["max_points"] = request.form["max_points"]

        assignment["due_date"] = request.form["due_date"]

        assignment["description"] = request.form["description"]

        save_assignments(assignments)

        return redirect("/assignments")

    return render_template(
        "edit_assignment.html",
        assignment=assignment
    )

@app.route("/delete-assignment/<id>")
def delete_assignment(id):

    assignments = load_assignments()

    assignments = [

        a for a in assignments

        if a["assignment_id"] != id

    ]

    save_assignments(assignments)

    return redirect("/assignments")

@app.route("/assignment-report")
def assignment_report():

    period = request.args.get(
        "period",
        "annual"
    )

    assignments = load_assignments()

    open_count = len(

        [

            a for a in assignments

            if a["status"] == "Open"

        ]

    )

    closed_count = len(

        [

            a for a in assignments

            if a["status"] == "Closed"

        ]

    )

    return render_template(

        "assignment_report.html",

        assignments=assignments,

        open_count=open_count,

        closed_count=closed_count,

        selected_period=period

    )
@app.route("/grade-report")
def grade_report():

    period = request.args.get(
        "period",
        "annual"
    )

    grades = load_grades()

    grades = filter_by_period(
        grades,
        "date",
        period
    )

    total_grades = len(grades)

    average_score = 0

    if grades:

        percentages = []

        for grade in grades:

            try:

                percentages.append(

                    (
                        float(
                            grade["score"]
                        )
                        /
                        float(
                            grade["max_points"]
                        )
                    ) * 100

                )

            except:

                pass

        if percentages:

            average_score = round(

                sum(percentages)
                /
                len(percentages),

                1

            )

    return render_template(

        "grade_report.html",

        grades=grades,

        total_grades=total_grades,

        average_score=average_score,

        selected_period=period

    )
# =====================================================
# RUN APP
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)