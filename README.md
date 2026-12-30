\# PyFlow



A mini workflow engine like Apache Airflow, built in Python.



\## Features

\- DAG based task ordering (topological sort)

\- Automatic retry (3 attempts) on failure

\- Pipeline stops if a task fails

\- Status tracking for every task

\- Logging with date and time to log.txt

\- Real data pipeline: downloads Titanic CSV, cleans it, saves cleaned.csv, generates report.txt



\## How to Run

python dag.py



\## Pipeline

download -> clean -> save -> email

