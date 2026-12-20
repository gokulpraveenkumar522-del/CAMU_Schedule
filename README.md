# Ex08 CAMU Schedule using Bootstrap

**Date:** 20-12-2026  
**Name:** Gokul S.P  
**Register Number:** 26019369

---

## AIM

To design a responsive and visually appealing CAMU Weekly Academic Schedule web application using Bootstrap 5, custom CSS styling, and interactive day filtering.

## DESIGN STEPS

### Step 1:
Fork and clone the starter repository from GitHub (`selvasachein/CAMU_Schedule`).

### Step 2:
Create the Django project (`camu`) and configure `ALLOWED_HOSTS` in `settings.py`.

### Step 3:
Create a new Django app (`timetable`), register it in `INSTALLED_APPS`, and map the root URL to `views.schedule_page`.

### Step 4:
Include Bootstrap 5.3.3 CDN and Google Fonts (`Space Grotesk`, `Inter`, and `JetBrains Mono`) inside the `<head>` section of `schedule.html`.

### Step 5:
Build a responsive timetable grid with Bootstrap table utilities, color-coded course badges, a lunch break column, quick summary cards, and interactive day-filter buttons.

### Step 6:
Add a Course Directory table mapping course codes, titles, short tags, and weekly session counts.

### Step 7:
Include a gradient hero header and footer displaying student details (`Gokul S.P`, `26019369`) and Saveetha Engineering College attribution.

### Step 8:
Run the Django development server (`python manage.py runserver`) and verify the rendered schedule in the browser.

## PROGRAM

Full source code is located in [`camu/timetable/static/schedule.html`](camu/timetable/static/schedule.html) along with the Django project files in [`camu/`](camu/).

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Weekly Academic Schedule | Gokul S.P (26019369)</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
</head>
<body>
  <!-- Hero header: Saveetha Engineering College | Gokul S.P (26019369) -->
  <!-- Quick stat cards: 6 Enrolled Courses, 14 Weekly Sessions, 10 Open Study Blocks, Mon-Sat -->
  <!-- Interactive Timetable Overview table with Mon-Sat filter buttons and pastel course badges -->
  <!-- Course Directory table with code, title, short tag, and weekly session counts -->
  <!-- Footer: © 2026 Gokul S.P (Ref No: 26019369) · Saveetha Engineering College -->
</body>
</html>
```

## OUTPUT

![CAMU Weekly Academic Schedule Output](output_camu.png)

## RESULT

A responsive, modern CAMU Weekly Academic Schedule web application using Bootstrap 5, custom typography, color-coded course badges, and interactive day filtering was designed and verified successfully.
