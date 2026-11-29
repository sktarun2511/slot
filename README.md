# Ex04 Time Table

Developing a website to display your Semester timetable

## Date: 29 November 2026

## AIM
To develop a website to display the semester timetable using HTML and Django.

## ALGORITHM
1. Create a Django project named `Tarun` and an app named `slotapp`.
2. Add the app to `INSTALLED_APPS`.
3. Create a view that renders the timetable HTML template.
4. Add the timetable and subject list using HTML table elements.
5. Run the Django development server and view the page in a browser.

## PROGRAM

### View: `Tarun/slotapp/views.py`
```python
from django.shortcuts import render


def timetable(request):
    return render(request, 'slotapp/timetable.html')
```

### URL: `Tarun/Tarun/urls.py`
```python
from django.contrib import admin
from django.urls import path
from slotapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.timetable, name='timetable'),
]
```

### Template: `Tarun/slotapp/templates/slotapp/timetable.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Semester Time Table</title>
    <style>
        :root {
            color-scheme: light;
            font-family: Georgia, "Times New Roman", serif;
            color: #17212b;
            background: #f2f4f6;
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 28px 18px;
        }

        main {
            width: min(100%, 1050px);
            margin: 0 auto;
            padding: 24px;
            background: #fff;
            border: 1px solid #c8cdd2;
            box-shadow: 0 4px 16px #17212b1a;
        }

        .logo-space {
            height: 112px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .college-logo {
            max-width: 100%;
            max-height: 100px;
            object-fit: contain;
        }

        h1 {
            margin: 0 0 18px;
            text-align: center;
            font-size: clamp(1.25rem, 3vw, 1.8rem);
            letter-spacing: 0.04em;
        }

        .table-scroll {
            overflow-x: auto;
            margin-bottom: 30px;
            border: 4px solid #70777d;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        .schedule {
            min-width: 720px;
            table-layout: fixed;
        }

        th,
        td {
            border: 2px solid #168ea0;
            padding: 13px 10px;
            text-align: center;
            font-size: clamp(0.9rem, 1.8vw, 1.15rem);
        }

        .schedule thead th,
        .time {
            background: #ffdf00;
            font-weight: 700;
        }

        .schedule tbody td:not(.time),
        .lunch {
            background: #04c9dc;
        }

        .lunch {
            font-weight: 700;
            letter-spacing: 0.3em;
        }

        .subjects {
            border: 3px solid #858b90;
        }

        .subjects th,
        .subjects td {
            border: 1px solid #aeb3b7;
            text-align: left;
            background: #fff;
        }

        .subjects thead th {
            text-align: center;
            background: #f0f1f2;
        }

        .subjects .number {
            width: 90px;
            text-align: center;
        }

        .subjects .code {
            width: 220px;
        }

        @media (max-width: 600px) {
            body {
                padding: 12px 8px;
            }

            main {
                padding: 14px 10px;
            }

            .logo-space {
                height: 84px;
            }

            .subjects {
                min-width: 500px;
            }
        }
    </style>
</head>
<body>
    <main>
        <div class="logo-space">
            <!-- Replace the path and uncomment to add your logo:
            <img src="your-saveetha-logo.png" alt="Saveetha Engineering College logo" class="college-logo">
            -->
        </div>
        <h1>SEMESTER TIME TABLE</h1>

        <div class="table-scroll">
            <table class="schedule">
                <thead>
                    <tr>
                        <th scope="col">Day/Time</th>
                        <th scope="col">Monday</th>
                        <th scope="col">Tuesday</th>
                        <th scope="col">Wednesday</th>
                        <th scope="col">Thursday</th>
                        <th scope="col">Friday</th>
                        <th scope="col">Saturday</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <th class="time" scope="row">8-10</th>
                        <td>PYTHON</td>
                        <td>PYTHON</td>
                        <td>PYTHON</td>
                        <td>COMP ARCH</td>
                        <td>STATISTICS</td>
                        <td></td>
                    </tr>
                    <tr>
                        <th class="time" scope="row">10-12</th>
                        <td>WEB DEV</td>
                        <td>COMP ARCH</td>
                        <td></td>
                        <td>STATISTICS</td>
                        <td></td>
                        <td>CALCULUS</td>
                    </tr>
                    <tr>
                        <th class="time" scope="row">12-1</th>
                        <td class="lunch" colspan="6">LUNCH</td>
                    </tr>
                    <tr>
                        <th class="time" scope="row">1-3</th>
                        <td></td>
                        <td>CALCULUS</td>
                        <td></td>
                        <td>EDM</td>
                        <td></td>
                        <td>CAREER DEV</td>
                    </tr>
                    <tr>
                        <th class="time" scope="row">3-5</th>
                        <td></td>
                        <td></td>
                        <td>EDM</td>
                        <td>WEB DEV</td>
                        <td></td>
                        <td>WEB DEV</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="table-scroll">
            <table class="subjects">
                <thead>
                    <tr>
                        <th class="number" scope="col">S. No.</th>
                        <th class="code" scope="col">Subject</th>
                        <th scope="col">Subject Name</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td class="number">1.</td><td>PYTHON</td><td>Python</td></tr>
                    <tr><td class="number">2.</td><td>WEB DEV</td><td>Web Development</td></tr>
                    <tr><td class="number">3.</td><td>COMP ARCH</td><td>Computer Architecture</td></tr>
                    <tr><td class="number">4.</td><td>STATISTICS</td><td>Statistics</td></tr>
                    <tr><td class="number">5.</td><td>CALCULUS</td><td>Calculus</td></tr>
                    <tr><td class="number">6.</td><td>EDM</td><td>EDM</td></tr>
                    <tr><td class="number">7.</td><td>CAREER DEV</td><td>Career Development</td></tr>
                </tbody>
            </table>
        </div>
    </main>
</body>
</html>
```

## OUTPUT
![Semester timetable output](output.png)

## RESULT
The semester timetable website was created and tested successfully.

## RUN
From the `Tarun` folder, run:
```powershell
python -m pip install -r ..\requirements.txt
python manage.py runserver
```
Then open `http://127.0.0.1:8000/` in a browser.
