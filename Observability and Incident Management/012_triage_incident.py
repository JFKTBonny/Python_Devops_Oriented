# Script: 012_triage_incident.py

from importlib import import_module

# import_module is needed because the file name starts with a digit
incident_priorities = import_module("010_incident_priorities").incident_priorities

def triage_incident(incident):
    """
    Triage an incident by determining its priority based on its type.
    """
    incident_type = incident.get("type")  # Get the type of the incident
    priority = incident_priorities.get(incident_type, "medium")  # Determine the priority (default to "medium")
    return {"priority": priority, **incident}  # Return the incident with its priority

if __name__ == "__main__":
    print(triage_incident({"type": "service_outage", "description": "Service XYZ is down"}))
