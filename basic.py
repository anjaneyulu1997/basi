from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

def print_hello():
    print("Hello from Airflow!")

# Default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'my_first_dag',
    default_args=default_args,
    description='A simple tutorial DAG',
    schedule=timedelta(days=1),  # CHANGED: schedule_interval -> schedule
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['example'],
) as dag:

    # Task 1: Bash command
    task1 = BashOperator(
        task_id='print_date',
        bash_command='date',
    )

    # Task 2: Python function
    task2 = PythonOperator(
        task_id='print_hello',
        python_callable=print_hello,
    )

    # Task 3: Another bash command
    task3 = BashOperator(
        task_id='echo_message',
        bash_command='echo "Airflow is working!"',
    )

    # Set task dependencies
    task1 >> task2 >> task3