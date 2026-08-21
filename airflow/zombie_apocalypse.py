from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.utils.trigger_rule import TriggerRule
from datetime import datetime
import random
import logging

logger = logging.getLogger("ZOMBIES")


def check_perimeter(**context):
    value = random.randint(0, 3)
    logger.info(f"Perimeter check result: {value}")

    context["ti"].xcom_push(
        key="perimeter_status",
        value=value
    )
    return "route_zone"

def route_zone(**context):
    value = context["ti"].xcom_pull(
        task_ids="check_perimeter",
        key="perimeter_status"
    )

    logger.info(f"Routing perimeter result: {value}")

    if value == 0:
        return "all_secure"

    if value == 1:
        return "zone_1_defense"

    if value == 2:
        return "zone_2_response"

    if value == 3:
        return "zone_3_lockdown"

    raise ValueError(f"Invalid perimeter result: {value}")

def zone_1_defense(**context):
    status = random.choice(["ACTIVE", "DISARMED"])

    logger.info(f"Zone 1 defense status: {status}")

    if status == "ACTIVE":
        logger.info("Zone 1 defenses are already active.")
        return

    trap_count = random.randint(1, 10)

    logger.warning(f"Zone 1 defenses are disarmed.\n\t\tArming {trap_count} traps.")

    logger.info(f"Defenses {trap_count} armed.")

def zone_2_response(**context):
    zombies = random.randint(0, 1)

    logger.info(f"Zone 2 zombie detection result: {zombies}")

    if zombies == 1:
        logger.warning("Zombies detected in Zone 2.")

        gun_check = random.randint(0, 1)

        logger.info(f"Zone 1 gun perimeter result: {gun_check}")

        logger.info("Activating Zone 1 guns.")
        logger.info("Zombies eliminated.")

    else:
        logger.info("No zombies detected in Zone 2.")
        logger.info("Arming Zone 2 ammunition.")

def zone_3_lockdown(**context):
    trap_count = random.randint(1, 10)

    logger.critical("Zone 3 critical perimeter breached.")
    logger.critical("Safehouse lockdown initiated.")
    logger.info(f"Critical defenses armed: {trap_count}")

def all_secure(**context):
    logger.info("All perimeters are guarded.")
    logger.info("No defensive action required.")

def recheck_perimeter(**context):
    logger.info("Defense cycle completed.")
    logger.info("Ready for next perimeter check.")


with DAG(
    dag_id="zombie_survival_guide",
    start_date=datetime(2026, 8, 20),
    schedule="00 06 * * *",
    catchup=True,
) as dag:

    start = BashOperator(
        task_id="start",
        bash_command = "echo ---- BEGINNING ZOMBIE APOCALYPSE ROUTINE RUN ----"
    )

    check = PythonOperator(
        task_id="check_perimeter",
        python_callable=check_perimeter,
    )

    route = BranchPythonOperator(
        task_id="route_zone",
        python_callable=route_zone,
    )

    zone1 = PythonOperator(
        task_id="zone_1_defense",
        python_callable=zone_1_defense,
    )

    zone2 = PythonOperator(
        task_id="zone_2_response",
        python_callable=zone_2_response,
    )

    zone3 = PythonOperator(
        task_id="zone_3_lockdown",
        python_callable=zone_3_lockdown,
    )

    secure = PythonOperator(
        task_id="all_secure",
        python_callable=all_secure,
    )

    recheck = PythonOperator(
        task_id="recheck_perimeter",
        python_callable=recheck_perimeter,
        trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS,
    )

    start >> check >> route
    route >> [zone1, zone2, zone3, secure]
    [zone1, zone2, zone3, secure] >> recheck