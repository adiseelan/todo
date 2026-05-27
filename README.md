# 📝 My Todo App — Simple Django Project

## Project Structure (Folder Explain)

```
mytodo/
├── manage.py              ← Django control file
├── mytodo/
│   ├── settings.py        ← All settings (DB, Apps, etc.)
│   └── urls.py            ← Main URL router
└── todo/                  ← Our App
    ├── models.py          ← Database Table (Task)
    ├── views.py           ← Logic (add, delete, toggle)
    ├── urls.py            ← App URL routes
    ├── admin.py           ← Admin panel register
    └── templates/
        └── todo/
            └── index.html ← HTML page
```

---

## 🚀 Run Pandra Steps (Terminal-la)

### Step 1 — Django install pannunga
```
pip install django
```

### Step 2 — Project folder-ku po
```
cd mytodo
```

### Step 3 — Database create pannunga (first time only)
```
python manage.py makemigrations
python manage.py migrate
```

### Step 4 — Admin user create (optional)
```
python manage.py createsuperuser
```

### Step 5 — Server start
```
python manage.py runserver
```

### Step 6 — Browser-la open pannunga
```
http://127.0.0.1:8000/
```
Admin panel: http://127.0.0.1:8000/admin/

---

## Features
- ✅ Task add pannalam
- ✅ Task complete / incomplete toggle
- ✅ Task delete
- ✅ SQLite database (no setup needed)
- ✅ Admin panel ready
- ✅ Mobile responsive
