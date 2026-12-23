# Script: 025_create_rds_instance.py

import boto3

def create_rds_instance(db_instance_identifier, db_name, username):
    rds_client = boto3.client('rds')
    try:
        rds_client.create_db_instance(
            DBInstanceIdentifier=db_instance_identifier,
            DBName=db_name,
            MasterUsername=username,
            ManageMasterUserPassword=True,  # RDS generates it and stores it in Secrets Manager
            DBInstanceClass='db.t4g.micro',
            Engine='postgres',
            AllocatedStorage=20
        )
        print(f"RDS instance '{db_instance_identifier}' is being created.")
    except Exception as e:
        print(f"Error creating RDS instance: {e}")

if __name__ == "__main__":
    create_rds_instance(
        db_instance_identifier="my-postgres-db",
        db_name="mydb",
        username="dbadmin"  # "admin" is reserved by RDS for PostgreSQL
    )
