# Ex08 CAMU Schedule using Bootstrap

**Date:** 20-12-2026  
**Name:** Gokul S.P  
**Register Number:** 26019369

---

## AIM

To design a simple responsive CAMU timetable web application using Bootstrap 3.4.1 and HTML tables inside a Django project.

## DESIGN STEPS

### Step 1:
Fork and clone the repository and set up the Django project (`camu`) with app `timetable`.

### Step 2:
Configure `settings.py` with `ALLOWED_HOSTS = ['*']`, register `timetable` in `INSTALLED_APPS`, and set template and static directories.

### Step 3:
Add Bootstrap 3.4.1 CDN links inside the `<head>` section of `camu/timetable/static/schedule.html`.

### Step 4:
Create a header banner and a Bootstrap panel displaying student details (`Gokul S.P`, `26019369`).

### Step 5:
Build the Monday-to-Saturday timetable table using Bootstrap table classes (`table-bordered`, `table-hover`) and contextual row colors.

### Step 6:
Add a Subject Details table listing all 6 course codes, subject titles, short forms, and weekly class counts.

### Step 7:
Add a footer with student and college information, configure Django URLs, and run the server in the browser.

## PROGRAM

Full source code is located in [`camu/timetable/static/schedule.html`](camu/timetable/static/schedule.html) along with the Django project files in [`camu/`](camu/).

```html
<!DOCTYPE html>
<html>
<head>
    <title>CAMU Timetable - Gokul S.P</title>
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
    <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js"></script>
</head>
<body>
    <div class="container">
        <div class="main-box">
            <div class="banner">
                <h1>Weekly Class Timetable</h1>
                <p>Saveetha Engineering College &ndash; CAMU Schedule</p>
            </div>
            <div class="panel panel-info">
                <div class="panel-heading"><strong>Student Information</strong></div>
                <div class="panel-body">
                    <div class="row text-center">
                        <div class="col-sm-4"><strong>Name:</strong> Gokul S.P</div>
                        <div class="col-sm-4"><strong>Register No:</strong> 26019369</div>
                        <div class="col-sm-4"><strong>Total Subjects:</strong> 6</div>
                    </div>
                </div>
            </div>
            <h3 class="section-title">Timetable (Monday to Saturday)</h3>
            <div class="table-responsive">
                <table class="table table-bordered table-hover text-center">
                    <tr class="timetable-head">
                        <th>DAY</th>
                        <th>8:00 AM - 9:30 AM</th>
                        <th>9:45 AM - 11:15 AM</th>
                        <th>12:00 - 1:00</th>
                        <th>1:15 PM - 3:00 PM</th>
                        <th>3:00 PM - 4:30 PM</th>
                    </tr>
                    <tr class="info">
                        <td class="day-name">Monday</td>
                        <td>PYT<br><small>19AI301</small></td>
                        <td>FCC<br><small>19CS547</small></td>
                        <td rowspan="6" class="lunch-cell">LUNCH</td>
                        <td>Open Study</td>
                        <td>CA<br><small>19CS305</small></td>
                    </tr>
                    <tr class="active">
                        <td class="day-name">Tuesday</td>
                        <td>PYT<br><small>19AI301</small></td>
                        <td>C&amp;M<br><small>19MA201</small></td>
                        <td>C&amp;M<br><small>19MA201</small></td>
                        <td>Open Study</td>
                    </tr>
                    <tr class="success">
                        <td class="day-name">Wednesday</td>
                        <td>FCC<br><small>19CS547</small></td>
                        <td>Open Study</td>
                        <td>PYT<br><small>19AI301</small></td>
                        <td>CA<br><small>19CS305</small></td>
                    </tr>
                    <tr class="warning">
                        <td class="day-name">Thursday</td>
                        <td>Open Study</td>
                        <td>Open Study</td>
                        <td>EDM<br><small>19EY701</small></td>
                        <td>Open Study</td>
                    </tr>
                    <tr class="info">
                        <td class="day-name">Friday</td>
                        <td>EDM<br><small>19EY701</small></td>
                        <td>Open Study</td>
                        <td>FWAD<br><small>19AI414</small></td>
                        <td>Open Study</td>
                    </tr>
                    <tr class="success">
                        <td class="day-name">Saturday</td>
                        <td>Open Study</td>
                        <td>FWAD<br><small>19AI414</small></td>
                        <td>FWAD<br><small>19AI414</small></td>
                        <td>Open Study</td>
                    </tr>
                </table>
            </div>
            <h3 class="section-title">Subject Details</h3>
            <div class="table-responsive">
                <table class="table table-bordered table-striped table-hover text-center">
                    <tr class="subject-head">
                        <th>S.NO</th>
                        <th>SUBJECT CODE</th>
                        <th>SUBJECT NAME</th>
                        <th>SHORT FORM</th>
                        <th>CLASSES / WEEK</th>
                    </tr>
                    <tr><td>1</td><td>19AI414</td><td>Fundamentals of Web Application Development</td><td>FWAD</td><td>3</td></tr>
                    <tr><td>2</td><td>19CS547</td><td>Fundamentals of CryptoCurrency</td><td>FCC</td><td>2</td></tr>
                    <tr><td>3</td><td>19MA201</td><td>Calculus And Matrix Algebra</td><td>C&amp;M</td><td>2</td></tr>
                    <tr><td>4</td><td>19AI301</td><td>Python Programming</td><td>PYT</td><td>3</td></tr>
                    <tr><td>5</td><td>19CS305</td><td>Computer Architecture</td><td>CA</td><td>2</td></tr>
                    <tr><td>6</td><td>19EY701</td><td>Engineering Design and Modelling</td><td>EDM</td><td>2</td></tr>
                </table>
            </div>
            <footer class="text-center">
                <hr>
                <p>&copy; 2026 Gokul S.P (26019369) &ndash; Saveetha Engineering College</p>
            </footer>
        </div>
    </div>
</body>
</html>
```

## OUTPUT

![CAMU Weekly Class Timetable Output](output_camu.png)

## RESULT

A simple CAMU weekly timetable web application using Bootstrap 3.4.1 and HTML tables inside Django was created successfully.
