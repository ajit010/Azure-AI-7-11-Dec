## Custom Application Health Check Tool


APPLICATIONS = {
    "inventory-api": {
        "status": "UNHEALTHY",
        "ready_replicas": 0,
        "desired_replicas": 2,
        "http_status": 503,
        "message": "Backend database unavailable"
    },

    "payment-api": {
        "status": "HEALTHY",
        "ready_replicas": 3,
        "desired_replicas": 3,
        "http_status": 200,
        "message": "Application operational"
    }
}


def get_application_health(application):

    application = application.strip().lower()

    if application not in APPLICATIONS:
        return {
            "application": application,
            "status": "UNKNOWN",
            "message": "Application not found"
        }

    return {
        "application": application,
        **APPLICATIONS[application]
    }