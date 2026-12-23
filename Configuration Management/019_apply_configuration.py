# Script: 019_apply_configuration.py

import json

# Placeholder update functions: replace with your service's own logic
def update_database_connection(database_url):
    print(f"Database connection updated: {database_url}")

def update_feature_flags(feature_flags):
    print(f"Feature flags updated: {feature_flags}")

# Function to apply configuration updates dynamically from a JSON string
def apply_configuration(config_json):
    config = json.loads(config_json)  # Parse the JSON configuration into a Python dictionary
    if 'database_url' in config:
        update_database_connection(config['database_url'])  # Update database connection
    if 'feature_flags' in config:
        update_feature_flags(config['feature_flags'])  # Update feature flags

if __name__ == "__main__":
    # Example configuration; 017_fetch_config_from_consul.py shows how to fetch a real one
    service_config = '{"database_url": "postgres://db:5432/app", "feature_flags": {"new_ui": true}}'
    apply_configuration(service_config)
