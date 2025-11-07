\# Students DB (PostgreSQL + Python)



\*\*Author:\*\* Hari Jeyaseelan  

\*\*Course:\*\* COMP 3005 – Database Management Systems  



This project connects a Python app to a PostgreSQL database and performs all four CRUD operations (Create, Read, Update, Delete) on a `students` table.  

A short demo video showing the setup and all operations can be viewed here:  

\*\*https://screenrec.com/share/9atxs5LM2P\*\*



---



\## Setup



1\. Create a database \*\*students\_db\*\* and user \*\*app\_user\*\* in pgAdmin.  

2\. Run the following SQL files:

&nbsp;  - `students\_schema.sql`

&nbsp;  - `students\_seed.sql`

3\. Make sure `app\_user` has privileges to SELECT, INSERT, UPDATE, and DELETE.



---



\## Run the App



```bash

python -m venv .venv

. .venv/Scripts/activate

pip install -r requirements.txt

python app.py



