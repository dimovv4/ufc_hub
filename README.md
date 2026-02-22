# 🥊 UFC Hub – Django Web Application

UFC Hub is a Django-based web application that allows users to browse UFC fighters, events, and fights.  
It includes full CRUD functionality, PostgreSQL integration, Bootstrap UI, custom template tags, and a clean project structure suitable for academic or portfolio use.

---

## 🚀 Features

### 🥋 Fighters
- Create, edit, and delete fighters  
- Track stance, height, reach, country, and record  
- Assign fighters to weight classes  
- Custom template filter for displaying fighter records  

### 🎟️ Events
- Create and manage UFC events  
- Track date, location, venue, and PPV status  
- Automatically display fights associated with each event  

### ⚔️ Fights
- Create fights linked to events and fighters  
- Assign red/blue corner fighters  
- Track method, round, time, and summary  
- Many-to-many relationship via `FightParticipation`  

### 🛠️ Admin Panel
- Fully configured Django admin  
- Manage fighters, weight classes, events, fights, and participations  

### 🗄️ Database
- PostgreSQL
- `.env` support using `python-dotenv`  

### 🎨 UI
- Bootstrap 5 styling  
- Custom navbar, footer, and layout  
- Custom 404 page  
- Optional dark theme styling  

---

## 📂 Project Structure
ufc_hub/ 
  ├─ core/ 
  ├─ fighters/ 
  ├─ events/ 
  ├─ fights/ 
  ├─ templates/ 
  ├─ static/ 
  ├─ ufc_hub/ 
  └─ manage.py
  
Each app contains:
- models.py  
- views.py  
- forms.py  
- urls.py  
- templates/<app_name>/  
- admin.py  

---

## 🧰 Technologies Used

- Python 3.12  
- Django 6  
- PostgreSQL  
- Bootstrap 5  
- psycopg2-binary  
- python-dotenv  

---
